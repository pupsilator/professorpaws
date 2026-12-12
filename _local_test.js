
// ---- stubs ----
const store = {};
globalThis.localStorage = {
  getItem: k => (k in store ? store[k] : null),
  setItem: (k, v) => { store[k] = String(v); },
  removeItem: k => { delete store[k]; }
};
globalThis.window = { location: { search: "" } };
const tg = undefined;
let state = { content: null, localMode: true };
function toast(m) { console.log('[toast]', m); }

// ---- logic under test ----
function lsGet(k, def){ try{ const v=localStorage.getItem(k); return v?JSON.parse(v):def; }catch(e){ return def; } }
function lsSet(k, v){ try{ localStorage.setItem(k, JSON.stringify(v)); }catch(e){} }

function localSubscription(){
  const p = new URLSearchParams(window.location.search);
  if(p.get("subscribed") === "1") return {plan:"month", days_left:30, expires_at:""};
  const stored = lsGet("pp_local_sub", null);
  if(stored && stored.days_left > 0) return stored;
  return null;
}

function localProfile(){
  const c = state.content;
  const dirs = {};
  const profs = lsGet("pp_local_progress", {});
  for(const k in c.DIRECTIONS){
    const d = c.DIRECTIONS[k];
    const p = profs[k] || {xp:0, streak:0, completed_ids:[]};
    dirs[k] = {
      name:d.name, icon:d.icon, subject:d.subject,
      total:d.lessons.length, completed:p.completed_ids.length,
      completed_ids:p.completed_ids, xp:p.xp, streak:p.streak
    };
  }
  const sub = localSubscription();
  return {
    user:{ id:0, name:(tg?.initDataUnsafe?.user?.first_name)||"", username:(tg?.initDataUnsafe?.user?.username)||"" },
    subscribed: !!sub, subscription: sub, test_mode:true,
    plans: c.PLANS,
    directions: dirs,
    channel:"https://t.me/professorkitten",
    bot_username:"profpaws_bot"
  };
}

function localApi(path, body){
  const c = state.content;
  if(path === "profile") return {status:200, data: localProfile()};

  if(path === "lesson"){
    const d = c.DIRECTIONS[body.direction];
    const index = body.index|0;
    if(!d || !d.lessons[index]) return {status:404, data:{error:"not_found"}};
    const lesson = d.lessons[index];
    const sub = localSubscription();
    const locked = !sub && index >= c.FREE_LESSONS;
    // fresh attempt
    lsSet("pp_ans_"+lesson.id, []);
    return {status:200, data:{
      lesson:{id:lesson.id, index, title:lesson.title, cards:lesson.cards,
              quiz:lesson.quiz.map(q=>({q:q.q, options:q.options}))},
      locked
    }};
  }

  if(path === "answer"){
    const d = c.DIRECTIONS[body.direction];
    const lesson = d.lessons[body.index|0];
    const q = lesson.quiz[body.q_index|0];
    const correct = (body.picked|0) === q.answer;
    const arr = lsGet("pp_ans_"+lesson.id, []);
    arr[body.q_index|0] = correct ? 1 : 0;
    lsSet("pp_ans_"+lesson.id, arr);
    return {status:200, data:{correct, answer:q.answer, explain:q.explain}};
  }

  if(path === "complete"){
    const d = c.DIRECTIONS[body.direction];
    const lesson = d.lessons[body.index|0];
    const arr = lsGet("pp_ans_"+lesson.id, []);
    const score = arr.reduce((a,b)=>a+(b?1:0),0);
    const total = lesson.quiz.length;
    const profs = lsGet("pp_local_progress", {});
    const p = profs[body.direction] || {xp:0, streak:0, completed_ids:[]};
    const xpGain = score*10;
    p.xp += xpGain;
    if(!p.completed_ids.includes(lesson.id)) p.completed_ids.push(lesson.id);
    const today = new Date().toISOString().slice(0,10);
    if(p.last_day !== today){
      const y = new Date(Date.now()-86400000).toISOString().slice(0,10);
      p.streak = (p.last_day === y) ? (p.streak||0)+1 : 1;
      p.last_day = today;
    }
    profs[body.direction] = p;
    lsSet("pp_local_progress", profs);
    return {status:200, data:{ok:true, score, total, xp_gain:xpGain, xp:p.xp,
      streak:p.streak, lessons_done:p.completed_ids.length}};
  }

  if(path === "create-invoice"){
    const plan = c.PLANS[body.plan] || c.PLANS.month;
    lsSet("pp_local_sub", {plan:body.plan, days_left:plan.days, expires_at:""});
    return {status:200, data:{test:true, ok:true, days:plan.days}};
  }

  return {status:404, data:{}};
}



// ---- load content ----
require('./webapp/content.local.js');
state.content = window.PP_CONTENT;

function assert(cond, msg) { if (!cond) { console.error('FAIL:', msg); process.exit(1); } console.log('ok:', msg); }

// 1. profile, not subscribed
let p = localProfile();
assert(p.subscribed === false, 'fresh profile not subscribed');
assert(p.directions.oge.total === 5, 'oge has 5 lessons');
assert(p.directions.oge.completed === 0, 'nothing completed yet');

// 2. free lesson 0 unlocked, lesson 1 locked
let l0 = localApi('lesson', { direction: 'oge', index: 0 });
assert(l0.status === 200 && l0.data.locked === false, 'lesson 0 unlocked');
assert(l0.data.lesson.quiz[0].answer === undefined, 'answers hidden in local mode too');

let l1 = localApi('lesson', { direction: 'oge', index: 1 });
assert(l1.data.locked === true, 'lesson 1 locked for free user');

// 3. answer questions
const quiz = l0.data.lesson.quiz;
let correctCount = 0;
for (let i = 0; i < quiz.length; i++) {
  const a = localApi('answer', { direction: 'oge', index: 0, q_index: i, picked: 0 });
  assert(a.status === 200, 'answer ' + i + ' accepted');
  if (a.data.correct) correctCount++;
}

// 4. complete
const done = localApi('complete', { direction: 'oge', index: 0 });
assert(done.status === 200, 'complete ok');
assert(done.data.score === correctCount, 'score matches answers');
assert(done.data.xp_gain === correctCount * 10, 'xp awarded');

p = localProfile();
assert(p.directions.oge.completed === 1, 'completed count = 1');
assert(p.directions.oge.xp === correctCount * 10, 'xp stored');
assert(p.directions.oge.streak === 1, 'streak = 1');

// 5. test payment grants access
const inv = localApi('create-invoice', { plan: 'month', direction: 'oge' });
assert(inv.status === 200 && inv.data.test === true, 'test invoice ok');
p = localProfile();
assert(p.subscribed === true, 'subscribed after test payment');
assert(p.subscription.days_left === 30, 'test sub 30 days');

// 6. lesson 1 unlocked after pay
l1 = localApi('lesson', { direction: 'oge', index: 1 });
assert(l1.data.locked === false, 'lesson 1 unlocked after pay');

console.log('\nLOCAL MODE TESTS PASSED');
