"""Build a Node test for the Mini App local-mode logic and run it."""
import re
import subprocess
import sys

html = open("webapp/index.html", encoding="utf-8").read()

start = html.index("function lsGet")
end = html.index("async function enterLocalMode")
local_js = html[start:end]

test = """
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
""" + local_js + """

// ---- load content ----
require('./webapp/content.local.js');
state.content = window.PP_CONTENT;

function assert(cond, msg) { if (!cond) { console.error('FAIL:', msg); process.exit(1); } console.log('ok:', msg); }

// 1. profile, not subscribed
let p = localProfile();
assert(p.subscribed === false, 'fresh profile not subscribed');
assert(p.directions.oge.total === 30, 'oge has 30 lessons');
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
assert(p.free_trial_used === true, '1-lesson trial used across account');

// 4b. lesson 0 in another direction is now locked until pay
let py0 = localApi('lesson', { direction: 'python', index: 0 });
assert(py0.data.locked === true, 'other direction lesson 0 locked after trial');

// 5. test payment grants access
const inv = localApi('create-invoice', { plan: 'month', direction: 'oge' });
assert(inv.status === 200 && inv.data.test === true, 'test invoice ok');
p = localProfile();
assert(p.subscribed === true, 'subscribed after test payment');
assert(p.subscription.days_left === 30, 'test sub 30 days');

// 6. lesson 1 unlocked after pay
l1 = localApi('lesson', { direction: 'oge', index: 1 });
assert(l1.data.locked === false, 'lesson 1 unlocked after pay');

console.log('\\nLOCAL MODE TESTS PASSED');
"""

open("_local_test.js", "w", encoding="utf-8").write(test)
import os
import shutil
node = shutil.which("node") or os.path.join(os.path.expanduser("~"), ".dsh", "dsh-runtimes", "dsh-primary-runtime",
                    "dependencies", "node", "bin", "node.exe")
res = subprocess.run([node, "_local_test.js"], capture_output=True, text=True, encoding="utf-8", errors="replace")
print(res.stdout)
print(res.stderr)
sys.exit(res.returncode)

