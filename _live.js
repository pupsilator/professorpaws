
/* ============================ STATE ============================ */
const tg = window.Telegram?.WebApp;
let state = { profile: null, screen: "loading", direction: "oge", lesson: null,
              cardIndex: 0, quizIndex: 0, correct: 0, answers: [], paywallReason: "",
              localMode: false, content: null };

const DIR_ORDER = ["oge", "ege", "eng", "python", "rust", "cpp"];
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

function toast(msg){ const t=$("toast"); t.textContent=msg; t.classList.add("show"); clearTimeout(t._h); t._h=setTimeout(()=>t.classList.remove("show"),2200); }
function show(screen){
  state.screen = screen;
  document.querySelectorAll(".screen").forEach(e=>e.classList.remove("active"));
  const el = $("s-"+screen) || $("s-"+screen.replace("page-",""));
  if(el) el.classList.add("active");
  window.scrollTo({top:0,behavior:"instant"});
}
function haptic(type="light"){ try{ tg?.HapticFeedback?.impactOccurred(type); }catch(e){} }

/* ============================ API ============================ */
async function api(path, body={}){
  if(state.localMode) return localApi(path, body);
  let res;
  try{
    res = await fetch("/api/"+path, {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body: JSON.stringify({initData: tg?.initData || "", ...body})
    });
  }catch(e){
    return {status:0, data:{}};
  }
  let data={};
  try{ data=await res.json(); }catch(e){
    return {status:0, data:{}};
  }
  if(res.status===401){ toast("Сессия устарела. Перезапусти приложение."); }
  return {status:res.status, data};
}

/* ============================ LOCAL (offline / CDN) MODE ============================ */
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
              quiz:lesson.quiz.map(q=>({q:q.q, options:q.options})),
              code:(lesson.code||[]).map(t=>({prompt:t.prompt, starter:t.starter, hint:t.hint||""}))},
      lang:d.lang||"",
      locked
    }};
  }

  if(path === "run-code"){
    const d = c.DIRECTIONS[body.direction];
    const lesson = d.lessons[body.index|0];
    const task = (lesson.code||[])[body.task_index|0];
    if(!task) return {status:404, data:{error:"no_task"}};
    const code = String(body.code||"");
    const checks = task.checks || {};
    for(const token of (checks.required||[])){
      if(!code.includes(token)) return {status:200, data:{ok:false, error:"В коде нет обязательного элемента: "+token, runner:"static"}};
    }
    for(const token of (checks.forbidden||[])){
      if(code.includes(token)) return {status:200, data:{ok:false, error:"В коде не должно быть: "+token, runner:"static"}};
    }
    return {status:200, data:{ok:null, runner:"static",
      note:"Демо-режим проверяет структуру кода. Полная проверка с запуском — в боте.\nОжидаемый вывод:\n"+String(task.expected_output||"").replace(/\n/g,"\\n")}};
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

async function enterLocalMode(){
  // Load content bundle if not present.
  if(!window.PP_CONTENT){
    await new Promise((resolve, reject)=>{
      const s = document.createElement("script");
      s.src = "content.local.js";
      s.onload = resolve;
      s.onerror = reject;
      document.head.appendChild(s);
    });
  }
  state.content = window.PP_CONTENT;
  state.localMode = true;
  state.profile = localProfile();
  return true;
}

async function loadProfile(){
  const {status, data} = await api("profile");
  if(status===200){ state.profile = data; return true; }
  try{ return await enterLocalMode(); }catch(e){ return false; }
}

/* ============================ RENDER ============================ */
function subBadge(){
  const p = state.profile;
  if(!p) return "";
  if(p.subscribed){
    return `<span class="badge b-ok">✓ Подписка активна · ${p.subscription?.days_left ?? 0} дн.</span>`;
  }
  return `<span class="badge b-info">Первый урок бесплатно</span>`;
}

function renderOnboard(){
  const dirs = state.profile.directions;
  $("onboard-dirs").innerHTML = DIR_ORDER.map(k=>{
    const d = dirs[k];
    return `<div class="card tap" data-dir="${k}">
      <div class="row"><div class="ic">${d.icon}</div>
      <div><h3>${esc(d.name)}</h3><p>${esc(d.subject)} · ${d.total} уроков</p></div>
      <div class="chev">→</div></div></div>`;
  }).join("");
  document.querySelectorAll("#onboard-dirs .card").forEach(el=>{
    el.onclick = () => { state.direction = el.dataset.dir; localStorage.setItem("pp_dir", state.direction); haptic("medium"); openHome(); };
  });
}

function currentDir(){ return state.profile.directions[state.direction]; }

function renderHome(){
  const d = currentDir();
  const p = state.profile;
  $("greet").textContent = p.user?.name ? `Привет, ${p.user.name}!` : "Привет!";
  $("home-badge").innerHTML = subBadge();
  $("st-streak").textContent = d.streak || 0;
  $("st-xp").textContent = d.xp || 0;
  $("st-done").textContent = `${d.completed || 0}/${d.total}`;
  $("dir-ic").textContent = d.icon;
  $("dir-name").textContent = d.name;
  $("dir-sub").textContent = d.subject;
  $("dir-progress").textContent = `${d.completed || 0}/${d.total}`;
  const pct = d.total ? Math.round((d.completed||0)/d.total*100) : 0;
  $("dir-xpbar").style.width = pct + "%";

  // next lesson = first one not completed by index
  const done = new Set(d.completed_ids || []);
  let next = 0;
  while(next < d.total && done.has(`${state.direction}-${next+1}`)) next++;
  if(next >= d.total) next = 0; // all done -> restart
  state.nextLesson = next;

  const locked = !p.subscribed && next >= 1;

  $("home-lessons").innerHTML = `
    <div class="card tap" id="next-lesson">
      <div class="row"><div class="ic">${locked ? "🔒" : "▶️"}</div>
        <div><h3>${locked ? "Следующий урок" : "Продолжить обучение"}</h3>
        <p>${locked ? "Доступно по подписке" : `Урок ${next+1} из ${d.total}`}</p></div>
        <div class="chev">→</div></div>
    </div>
    <div class="card tap" id="open-profile">
      <div class="row"><div class="ic">📊</div><div><h3>Мой прогресс</h3>
        <p>Серия, XP и пройденные уроки</p></div><div class="chev">→</div></div>
    </div>`;

  $("home-lessons").querySelector("#next-lesson").onclick = () => {
    haptic("medium");
    if(locked){ state.paywallReason = "lesson"; openPaywall(); }
    else openLesson(next);
  };
  $("home-lessons").querySelector("#open-profile").onclick = () => { haptic("light"); openProfile(); };

  if(p.subscribed){
    $("home-sub").innerHTML = `<div class="card"><div class="row"><div class="ic">✅</div>
      <div><h3>Подписка активна</h3><p>Осталось ${p.subscription?.days_left ?? 0} дн.</p></div></div></div>`;
  } else {
    $("home-sub").innerHTML = `<button class="btn btn-p" id="go-paywall">Открыть полный доступ</button>`;
    $("go-paywall").onclick = () => { haptic("medium"); state.paywallReason="all"; openPaywall(); };
  }
  $("lnk-channel").onclick = (e)=>{ e.preventDefault(); openChannel(); };
  $("dir-switch").onclick = () => { haptic("light"); renderOnboard(); show("onboard"); };
}

function openHome(){ show("home"); renderHome(); }

async function openLesson(index){
  show("lesson");
  $("lesson-badge").innerHTML = `<span class="badge b-info">${esc(currentDir().name)} · урок ${index+1}/${currentDir().total}</span>`;
  $("lesson-back").onclick = () => { openHome(); };

  const {status, data} = await api("lesson", {direction: state.direction, index});
  if(status!==200){ toast("Урок не загрузился"); openHome(); return; }
  if(data.locked){ state.paywallReason = "lesson"; openPaywall(); return; }

  state.lesson = data.lesson;
  state.lessonIndex = index;
  state.lang = data.lang || "";
  state.cardIndex = 0;
  state.quizIndex = 0;
  state.correct = 0;
  renderCard();
}

function renderDots(total, active){
  $("lesson-dots").innerHTML = Array.from({length: total}, (_, i)=>
    `<div class="dot ${i===active?'on':''}"></div>`).join("");
}

function renderCard(){
  const l = state.lesson;
  const cards = l.cards;
  renderDots(cards.length, state.cardIndex);
  const c = cards[state.cardIndex];
  const last = state.cardIndex === cards.length-1;
  $("lesson-body").innerHTML = `
    <div class="cardtext">
      <div class="tag">Теория · ${state.cardIndex+1}/${cards.length}</div>
      <h3>${esc(c.title)}</h3>
      <p>${esc(c.text)}</p>
    </div>
    <button class="btn btn-p" id="card-next">${last ? "К практике →" : "Дальше →"}</button>`;
  $("card-next").onclick = () => {
    haptic("light");
    if(state.cardIndex < cards.length-1){ state.cardIndex++; renderCard(); }
    else { state.quizIndex = 0;
      state.quiz = l.quiz;
      state.answers = [];
      renderQuiz(); }
  };
}

function renderQuiz(){
  const q = state.quiz[state.quizIndex];
  renderDots(state.quiz.length, state.quizIndex);
  const keys = ["A","B","C","D"];
  $("lesson-body").innerHTML = `
    <div class="qnum">Вопрос ${state.quizIndex+1} из ${state.quiz.length}</div>
    <div class="qtext">${esc(q.q)}</div>
    ${q.options.map((o,i)=>`<button class="opt" data-i="${i}"><span class="k">${keys[i]||i+1}</span><span>${esc(o)}</span></button>`).join("")}
    <div id="q-explain"></div>
    <button class="btn btn-p hidden" id="q-next">${state.quizIndex===state.quiz.length-1 ? "Завершить" : "Дальше →"}</button>`;
  state._answered = false;
  $("lesson-body").querySelectorAll(".opt").forEach(btn=>{
    btn.onclick = async () => {
      if(state._answered) return;
      state._answered = true;
      const picked = +btn.dataset.i;
      btn.style.opacity = ".7";
      const {status, data} = await api("answer", {
        direction: state.direction, index: state.lessonIndex,
        q_index: state.quizIndex, picked
      });
      if(status !== 200){
        toast("Не удалось проверить ответ");
        state._answered = false;
        btn.style.opacity = "";
        return;
      }
      const isCorrect = !!data.correct;
      if(isCorrect) state.correct++;
      btn.classList.add(isCorrect ? "correct" : "wrong");
      btn.style.opacity = "";
      $("lesson-body").querySelectorAll(".opt").forEach(b=>{
        const i = +b.dataset.i;
        if(i !== picked && i !== data.answer) b.classList.add("dim");
        if(i === data.answer) b.classList.add("correct");
      });
      $("q-explain").innerHTML = `<div class="explain">${isCorrect ? "✅ " : "❌ "}${esc(data.explain)}</div>`;
      $("q-next").classList.remove("hidden");
      haptic(isCorrect ? "light" : "rigid");
      $("q-next").onclick = () => {
        if(state.quizIndex < state.quiz.length-1){ state.quizIndex++; renderQuiz(); }
        else afterQuiz();
      };
    };
  });
}

function afterQuiz(){
  const tasks = state.lesson && state.lesson.code;
  if(tasks && tasks.length){ state.codeIndex = 0; renderCodeTask(0); }
  else finishLesson();
}

function renderCodeTask(i){
  const tasks = state.lesson.code;
  const t = tasks[i];
  const langLabel = (state.lang || "").toUpperCase();
  renderDots(tasks.length, i);
  $("lesson-body").innerHTML = `
    <div class="qnum">Практика ${i+1} из ${tasks.length}${langLabel ? " · " + langLabel : ""}</div>
    <div class="qtext" style="font-size:15px;margin-bottom:10px">${esc(t.prompt)}</div>
    <textarea id="code-area" class="code-area" spellcheck="false" autocapitalize="off" autocomplete="off">${esc(t.starter)}</textarea>
    ${t.hint ? `<div class="hintline">💡 ${esc(t.hint)}</div>` : ""}
    <button class="btn btn-p" id="code-check">Проверить код</button>
    <div id="code-result"></div>
    <button class="btn btn-s hidden" id="code-next">${i === tasks.length-1 ? "Завершить" : "Следующая задача"}</button>
    <button class="btn btn-g" id="code-skip">Пропустить задачу</button>`;
  $("code-check").onclick = async () => {
    const code = $("code-area").value;
    $("code-result").innerHTML = `<div class="code-out">Проверяем…</div>`;
    const {status, data} = await api("run-code", {
      direction: state.direction, index: state.lessonIndex, task_index: i, code
    });
    if(status !== 200){
      $("code-result").innerHTML = `<div class="code-out err">Не удалось проверить код (${status}).</div>`;
      return;
    }
    let cls = "err", title = "Есть ошибка", body = "";
    if(data.ok === true){ cls = "ok"; title = "Верно!"; haptic("light"); $("code-next").classList.remove("hidden"); }
    if(data.ok === null || data.runner === "static"){ cls = ""; title = "Проверено (демо)"; $("code-next").classList.remove("hidden"); }
    if(data.error) body += esc(data.error) + "\\n";
    if(data.note) body += esc(data.note) + "\\n";
    if(data.output && data.ok === true) body += "Вывод:\\n" + esc(data.output);
    $("code-result").innerHTML = `<div class="code-out ${cls}"><b>${title}</b>${body ? "\\n" + body : ""}</div>`;
    if(data.ok === false && data.error) haptic("rigid");
  };
  $("code-next").onclick = () => {
    if(i < tasks.length-1){ renderCodeTask(i+1); }
    else finishLesson();
  };
  $("code-skip").onclick = () => {
    if(i < tasks.length-1){ renderCodeTask(i+1); }
    else finishLesson();
  };
}

async function finishLesson(){
  const total = state.quiz.length;
  const {status, data} = await api("complete", {
    direction: state.direction, index: state.lessonIndex
  });
  const score = (data && typeof data.score === "number") ? data.score : state.correct;
  const pct = total ? Math.round(score/total*100) : 0;
  const em = pct === 100 ? "🏆" : pct >= 60 ? "🎉" : "💪";
  const title = pct === 100 ? "Идеально!" : pct >= 60 ? "Отлично!" : "Хорошая работа!";
  const xpGain = (data && data.xp_gain) || score*10;
  $("lesson-body").innerHTML = `
    <div class="result">
      <div class="em">${em}</div>
      <h2>${title}</h2>
      <p>Правильных ответов: ${score} из ${total}</p>
      <div class="xp-gain">+${xpGain} XP</div>
      <button class="btn btn-p" id="res-home">На главную</button>
    </div>`;
  $("res-home").onclick = async () => {
    await loadProfile();
    openHome();
  };
}

function openPaywall(){
  show("paywall");
  $("pay-back").onclick = () => { openHome(); };
  const plans = state.profile.plans;
  const order = ["month","week"];
  $("plans").innerHTML = order.map(k=>{
    const p = plans[k];
    const best = k === "month";
    return `<div class="plan ${best?'best':''}" data-plan="${k}">
      ${best?'<div class="tag">ВЫГОДНО</div>':''}
      <div class="pl"><div class="nm">${esc(p.label)}</div>
        <div class="pr">${p.stars} <small>Stars</small></div></div>
      <div class="ds">${p.days} дней доступа · ${esc(p.note||"")}</div>
    </div>`;
  }).join("");
  $("lnk-support").onclick = (e)=>{ e.preventDefault(); openSupport(); };
  document.querySelectorAll("#plans .plan").forEach(el=>{
    el.onclick = async () => {
      const plan = el.dataset.plan;
      haptic("medium");
      await startPayment(plan);
    };
  });
}

async function startPayment(plan){
  toast("Создаём счёт…");
  const {status, data} = await api("create-invoice", {plan, direction: state.direction});
  if(status!==200){ toast("Не удалось создать счёт"); return; }
  if(data.test){
    toast("Тестовый режим: доступ выдан");
    await loadProfile();
    setTimeout(()=>{ openHome(); }, 700);
    return;
  }
  if(!data.url){ toast("Не удалось создать счёт"); return; }
  const url = data.url;
  if(tg && tg.openInvoice){
    tg.openInvoice(url, (result)=>{
      if(result === "paid"){
        toast("Оплата прошла! Обновляем…");
        setTimeout(async ()=>{ await loadProfile(); openHome(); }, 1200);
      } else if(result === "cancelled"){
        toast("Оплата отменена");
      } else {
        toast("Оплата не завершена");
      }
    });
  } else {
    window.open(url, "_blank");
  }
}

function openProfile(){
  show("profile");
  $("prof-back").onclick = () => openHome();
  $("prof-channel").onclick = () => openChannel();
  const p = state.profile;
  $("prof-name").textContent = p.user?.username ? "@"+p.user.username : (p.user?.name||"");
  $("prof-sub").innerHTML = p.subscribed
    ? `<div class="card"><div class="row"><div class="ic">✅</div><div><h3>Подписка активна</h3>
        <p>Осталось ${p.subscription?.days_left ?? 0} дн.</p></div></div></div>`
    : `<button class="btn btn-p" id="prof-pay">Открыть полный доступ</button>`;
  const payBtn = $("prof-pay"); if(payBtn) payBtn.onclick = ()=>{ state.paywallReason="all"; openPaywall(); };

  const items = DIR_ORDER.map(k=>{
    const d = p.directions[k];
    return `<div class="stat"><div class="v">${d.completed}/${d.total}</div><div class="l">${esc(d.name)}</div></div>`;
  }).join("");
  $("prof-stats").innerHTML = items;
  $("prof-dirs").innerHTML = DIR_ORDER.map(k=>{
    const d = p.directions[k];
    return `<div class="ck" style="justify-content:space-between"><span>${d.icon} ${esc(d.name)}</span>
      <span style="color:var(--muted)">${d.xp} XP · серия ${d.streak}</span></div>`;
  }).join("");
}

function openChannel(){
  const url = state.profile?.channel || "https://t.me/professorkitten";
  if(tg?.openTelegramLink) tg.openTelegramLink(url); else window.open(url,"_blank");
}
function openSupport(){
  const uname = state.profile?.bot_username || "profpaws_bot";
  const url = "https://t.me/" + uname;
  if(tg?.openTelegramLink) tg.openTelegramLink(url); else window.open(url,"_blank");
}

/* ============================ BOOT ============================ */
(async function boot(){
  try{
    tg?.ready();
    tg?.expand();
    tg?.setHeaderColor?.("#0F172A");
    tg?.setBackgroundColor?.("#0F172A");
  }catch(e){}

  const ok = await loadProfile();
  if(!ok){ show("onboard"); return; }

  // Returning user: if they already picked a direction before, land on home.
  const p = state.profile;
  const anyProgress = DIR_ORDER.some(k=> (p.directions[k].completed||0) > 0);
  const stored = localStorage.getItem("pp_dir");
  if(stored && p.directions[stored]) state.direction = stored;
  else state.direction = DIR_ORDER.find(k=>!p.directions[k].completed) || "oge";

  if(anyProgress || p.subscribed){
    openHome();
  } else {
    renderOnboard();
    show("onboard");
  }
})();
