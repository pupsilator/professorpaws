import ast

for f in ["bot.py", "db.py", "content.py", "content_prog.py", "dashboard.py", "code_runner.py", "legal.py"]:
    ast.parse(open(f, encoding="utf-8").read())
print("Syntax OK")

import content
import code_runner

print("directions:", list(content.DIRECTIONS))
print("python ok:", code_runner.run("python", "print(2+3)", "5"))
print("python fail ok?", code_runner.run("python", "print(2+2)", "5")["ok"])
print("blocked:", code_runner.run("python", "import os; print(1)", "1"))
print("rust:", code_runner.run("rust", 'fn main(){ println!("hi"); }', "hi")["runner"])
print("cpp:", code_runner.run("cpp", '#include <iostream>\nint main(){ std::cout << "hi"; return 0; }', "hi")["runner"])
