"""
Programming courses: Python, Rust, C++ from scratch.
Same lesson shape as content.py plus a `code` list with auto-checked tasks.
"""

PROG_DIRECTIONS = {
    "python": {
        "name": "Python",
        "icon": "🐍",
        "subject": "С нуля",
        "lang": "python",
        "lessons": [
            {
                "id": "py-1",
                "title": "print и переменные",
                "cards": [
                    {"title": "Первая программа", "text": "print() выводит текст на экран. Строки пишутся в кавычках: print(\"Привет\"). Кавычки могут быть одинарными или двойными."},
                    {"title": "Переменные", "text": "Переменная — это имя для значения. x = 5 создаёт переменную x со значением 5. Имя может содержать буквы, цифры и _, но не начинаться с цифры."},
                ],
                "quiz": [
                    {"q": "Что выведет print(\"Hi\")?", "options": ["Hi", "\"Hi\"", "print", "Ошибка"], "answer": 0, "explain": "print выводит содержимое строки без кавычек."},
                    {"q": "Как создать переменную со значением 10?", "options": ["x = 10", "x == 10", "let x = 10", "int x = 10"], "answer": 0, "explain": "В Python присваивание через =."},
                    {"q": "Какое имя переменной допустимо?", "options": ["2x", "my_var", "my-var", "class"], "answer": 1, "explain": "my_var: буквы и _, не начинается с цифры, не ключевое слово."},
                ],
                "code": [
                    {"prompt": "Напечатай ровно: Hello, World!", "starter": "print(\"____\")", "expected_output": "Hello, World!", "hint": "Внутри кавычек напиши Hello, World!", "checks": {"required": ["print"], "forbidden": []}},
                    {"prompt": "Создай переменную x = 42 и напечатай её.", "starter": "x = ____\nprint(x)", "expected_output": "42", "hint": "Присвой 42 и вызови print(x).", "checks": {"required": ["x", "print"], "forbidden": []}},
                ],
            },
            {
                "id": "py-2",
                "title": "Типы и ввод",
                "cards": [
                    {"title": "Числа и строки", "text": "int — целые (5), float — дробные (2.5), str — строки (\"abc\"), bool — True/False. type(x) показывает тип."},
                    {"title": "input", "text": "input() читает строку с клавиатуры. Чтобы получить число, нужно int(input()) или float(input())."},
                ],
                "quiz": [
                    {"q": "Какой тип у значения 3.14?", "options": ["int", "float", "str", "bool"], "answer": 1, "explain": "Дробное число — float."},
                    {"q": "Что вернёт int(\"7\")?", "options": ["\"7\"", "7", "Ошибка", "7.0"], "answer": 1, "explain": "Строка преобразуется в целое число."},
                    {"q": "Что делает input()?", "options": ["Печатает текст", "Читает строку", "Создаёт файл", "Останавливает программу"], "answer": 1, "explain": "input читает введённую строку."},
                ],
                "code": [
                    {"prompt": "Напечатай сумму 2 и 3.", "starter": "print(2 + ____)", "expected_output": "5", "hint": "Сложи 2 и 3.", "checks": {"required": ["print"], "forbidden": []}},
                    {"prompt": "Напечатай тип числа 5 через type().", "starter": "print(type(____))", "expected_output": "<class 'int'>", "hint": "Подставь 5.", "checks": {"required": ["type", "print"], "forbidden": []}},
                ],
            },
            {
                "id": "py-3",
                "title": "Условия if/else",
                "cards": [
                    {"title": "Ветвление", "text": "if условие: выполняет блок, если условие истинно. elif — иначе если. else — иначе. Отступы обязательны (4 пробела)."},
                    {"title": "Сравнения", "text": "== равно, != не равно, > < >= <=. Логика: and, or, not."},
                ],
                "quiz": [
                    {"q": "Что выведет: x=5; if x > 3: print(\"да\")?", "options": ["да", "нет", "Ошибка", "Ничего"], "answer": 0, "explain": "5 > 3 истинно, печатается да."},
                    {"q": "Как проверить равенство?", "options": ["=", "==", "===", "!="], "answer": 1, "explain": "Сравнение — это ==."},
                    {"q": "Что означает elif?", "options": ["Иначе если", "Цикл", "Функция", "Комментарий"], "answer": 0, "explain": "elif — сокращение else if."},
                ],
                "code": [
                    {"prompt": "Если x больше 0, напечатай positive, иначе zero. x = 1.", "starter": "x = 1\nif x > ____:\n    print(\"positive\")\nelse:\n    print(\"zero\")", "expected_output": "positive", "hint": "Сравни с 0.", "checks": {"required": ["if", "print"], "forbidden": []}},
                    {"prompt": "Напечатай максимальное из a=3 и b=7.", "starter": "a = 3\nb = 7\nprint(____)", "expected_output": "7", "hint": "Используй max(a, b).", "checks": {"required": ["print"], "forbidden": []}},
                ],
            },
            {
                "id": "py-4",
                "title": "Цикл for и range",
                "cards": [
                    {"title": "for", "text": "for i in range(5): выполняет тело 5 раз, i = 0,1,2,3,4. range(n) — от 0 до n-1."},
                    {"title": "Перебор списка", "text": "for x in [10, 20, 30]: печатает элементы по очереди."},
                ],
                "quiz": [
                    {"q": "Сколько раз выполнится range(3)?", "options": ["2", "3", "4", "1"], "answer": 1, "explain": "range(3) даёт 0,1,2 — три итерации."},
                    {"q": "Что выведет: for i in range(2): print(i)?", "options": ["1 2", "0 1", "0 1 2", "2"], "answer": 1, "explain": "range(2) — это 0 и 1."},
                    {"q": "Что делает range(1, 4)?", "options": ["1,2,3", "1,2,3,4", "0,1,2,3", "4"], "answer": 0, "explain": "Конец не включается: 1,2,3."},
                ],
                "code": [
                    {"prompt": "Напечатай числа от 1 до 3 каждое с новой строки.", "starter": "for i in range(1, ____):\n    print(i)", "expected_output": "1\n2\n3", "hint": "range(1, 4).", "checks": {"required": ["for", "range", "print"], "forbidden": []}},
                    {"prompt": "Напечатай сумму чисел от 1 до 5.", "starter": "s = 0\nfor i in range(1, 6):\n    s = s + ____\nprint(s)", "expected_output": "15", "hint": "Прибавляй i.", "checks": {"required": ["for", "print"], "forbidden": []}},
                ],
            },
            {
                "id": "py-5",
                "title": "Цикл while",
                "cards": [
                    {"title": "while", "text": "while условие: повторяет тело, пока условие истинно. Не забудь менять переменную, иначе бесконечный цикл."},
                    {"title": "break и continue", "text": "break выходит из цикла, continue переходит к следующей итерации."},
                ],
                "quiz": [
                    {"q": "Когда остановится while i < 3?", "options": ["сразу", "когда i станет 3", "никогда", "после 1 раза"], "answer": 1, "explain": "Условие i < 3 станет ложным при i = 3."},
                    {"q": "Что делает break?", "options": ["Пауза", "Выход из цикла", "Следующая итерация", "Ошибка"], "answer": 1, "explain": "break прерывает цикл."},
                    {"q": "Что делает continue?", "options": ["Выход", "Следующая итерация", "Пауза", "Конец программы"], "answer": 1, "explain": "continue пропускает остаток тела."},
                ],
                "code": [
                    {"prompt": "Напечатай 0,1,2 через while.", "starter": "i = 0\nwhile i < ____:\n    print(i)\n    i = i + 1", "expected_output": "0\n1\n2", "hint": "Условие i < 3.", "checks": {"required": ["while", "print"], "forbidden": []}},
                    {"prompt": "Суммируй, пока s меньше 10: s = 0, добавляй 3.", "starter": "s = 0\nwhile s < 10:\n    s = s + ____\nprint(s)", "expected_output": "12", "hint": "Добавляй 3.", "checks": {"required": ["while", "print"], "forbidden": []}},
                ],
            },
            {
                "id": "py-6",
                "title": "Списки",
                "cards": [
                    {"title": "Создание", "text": "nums = [1, 2, 3]. Доступ по индексу: nums[0] == 1. len(nums) — длина. append добавляет в конец."},
                    {"title": "Срезы", "text": "nums[1:3] — элементы с 1 по 2 (конец не включается). nums[-1] — последний."},
                ],
                "quiz": [
                    {"q": "Чему равен [10,20,30][1]?", "options": ["10", "20", "30", "Ошибка"], "answer": 1, "explain": "Индексы с нуля: [1] — второй элемент, 20."},
                    {"q": "Что делает append?", "options": ["Удаляет", "Добавляет в конец", "Сортирует", "Копирует"], "answer": 1, "explain": "append добавляет элемент в конец списка."},
                    {"q": "Что вернёт [1,2,3,4][1:3]?", "options": ["[1,2]", "[2,3]", "[2,3,4]", "[1,2,3]"], "answer": 1, "explain": "С 1 по 2 включительно: [2,3]."},
                ],
                "code": [
                    {"prompt": "Создай список [1,2,3] и напечатай его длину.", "starter": "nums = [1, 2, 3]\nprint(____(nums))", "expected_output": "3", "hint": "len(nums).", "checks": {"required": ["len", "print"], "forbidden": []}},
                    {"prompt": "Добавь 4 в список [1,2,3] и напечатай список.", "starter": "nums = [1, 2, 3]\nnums.____(4)\nprint(nums)", "expected_output": "[1, 2, 3, 4]", "hint": "append(4).", "checks": {"required": ["append", "print"], "forbidden": []}},
                ],
            },
            {
                "id": "py-7",
                "title": "Функции",
                "cards": [
                    {"title": "def", "text": "def имя(параметры): тело. return возвращает результат. Без return функция вернёт None."},
                    {"title": "Вызов", "text": "Функцию вызывают по имени: add(2, 3). Аргументы передаются в скобках."},
                ],
                "quiz": [
                    {"q": "Что вернёт функция без return?", "options": ["0", "None", "Ошибку", "Пустую строку"], "answer": 1, "explain": "По умолчанию функция возвращает None."},
                    {"q": "Как объявить функцию?", "options": ["function f():", "def f():", "fn f():", "func f():"], "answer": 1, "explain": "В Python — def."},
                    {"q": "Что делает return?", "options": ["Печатает", "Возвращает значение", "Создаёт цикл", "Комментирует"], "answer": 1, "explain": "return возвращает результат и завершает функцию."},
                ],
                "code": [
                    {"prompt": "Создай функцию add(a, b), возвращающую сумму, и напечатай add(2, 3).", "starter": "def add(a, b):\n    return a + ____\nprint(add(2, 3))", "expected_output": "5", "hint": "return a + b.", "checks": {"required": ["def", "return", "print"], "forbidden": []}},
                    {"prompt": "Функция square(x) возвращает x*x. Напечатай square(4).", "starter": "def square(x):\n    return x * ____\nprint(square(4))", "expected_output": "16", "hint": "return x * x.", "checks": {"required": ["def", "return"], "forbidden": []}},
                ],
            },
            {
                "id": "py-8",
                "title": "Словари",
                "cards": [
                    {"title": "Ключ → значение", "text": "d = {\"a\": 1, \"b\": 2}. Доступ: d[\"a\"] == 1. d.get(\"c\", 0) вернёт 0, если ключа нет."},
                    {"title": "Перебор", "text": "for k in d: перебирает ключи. d.items() даёт пары (ключ, значение)."},
                ],
                "quiz": [
                    {"q": "Чему равно {\"a\": 1}[\"a\"]?", "options": ["\"a\"", "1", "0", "Ошибка"], "answer": 1, "explain": "По ключу \"a\" лежит 1."},
                    {"q": "Что вернёт get(\"x\", 0), если ключа нет?", "options": ["None", "0", "Ошибку", "\"x\""], "answer": 1, "explain": "get возвращает значение по умолчанию."},
                    {"q": "Что даёт d.items()?", "options": ["Ключи", "Значения", "Пары ключ-значение", "Длину"], "answer": 2, "explain": "items() даёт пары."},
                ],
                "code": [
                    {"prompt": "Создай словарь {\"a\": 1} и напечатай значение по ключу a.", "starter": "d = {\"a\": 1}\nprint(d[____])", "expected_output": "1", "hint": "d[\"a\"].", "checks": {"required": ["print"], "forbidden": []}},
                    {"prompt": "Напечатай длину словаря {\"a\":1,\"b\":2}.", "starter": "d = {\"a\": 1, \"b\": 2}\nprint(____(d))", "expected_output": "2", "hint": "len(d).", "checks": {"required": ["len"], "forbidden": []}},
                ],
            },
            {
                "id": "py-9",
                "title": "Строки и срезы",
                "cards": [
                    {"title": "Строки", "text": "s = \"Python\". len(s) == 6. s[0] == \"P\". Строки неизменяемы: s[0] = \"p\" вызовет ошибку."},
                    {"title": "Методы", "text": "upper(), lower(), strip(), replace(), split(). \"a,b\".split(\",\") → [\"a\", \"b\"]."},
                ],
                "quiz": [
                    {"q": "Чему равен \"abc\"[1]?", "options": ["a", "b", "c", "Ошибка"], "answer": 1, "explain": "Индекс 1 — второй символ, b."},
                    {"q": "Что делает upper()?", "options": ["В нижний регистр", "В верхний регистр", "Удаляет пробелы", "Делит строку"], "answer": 1, "explain": "upper переводит в верхний регистр."},
                    {"q": "Что вернёт \"a,b\".split(\",\")?", "options": ["\"a b\"", "[\"a\", \"b\"]", "[\"a,b\"]", "Ошибку"], "answer": 1, "explain": "split делит по разделителю."},
                ],
                "code": [
                    {"prompt": "Напечатай длину строки \"Python\".", "starter": "s = \"Python\"\nprint(____(s))", "expected_output": "6", "hint": "len(s).", "checks": {"required": ["len"], "forbidden": []}},
                    {"prompt": "Напечатай \"PYTHON\" в верхнем регистре.", "starter": "s = \"python\"\nprint(s.____())", "expected_output": "PYTHON", "hint": "upper().", "checks": {"required": ["upper"], "forbidden": []}},
                ],
            },
            {
                "id": "py-10",
                "title": "Ошибки try/except",
                "cards": [
                    {"title": "Перехват ошибок", "text": "try: опасный код. except ValueError: что делать при ошибке. Это не даёт программе упасть."},
                    {"title": "Деление на ноль", "text": "1/0 вызывает ZeroDivisionError. Ловится через except ZeroDivisionError."},
                ],
                "quiz": [
                    {"q": "Что перехватывает except?", "options": ["Любой текст", "Исключение", "Цикл", "Функцию"], "answer": 1, "explain": "except ловит исключения."},
                    {"q": "Какое исключение при 1/0?", "options": ["ValueError", "ZeroDivisionError", "TypeError", "NameError"], "answer": 1, "explain": "Деление на ноль — ZeroDivisionError."},
                    {"q": "Зачем нужен try?", "options": ["Ускорить код", "Перехватить возможную ошибку", "Создать цикл", "Объявить функцию"], "answer": 1, "explain": "try позволяет обработать ошибку."},
                ],
                "code": [
                    {"prompt": "Напечатай error при делении 1 на 0 через try/except.", "starter": "try:\n    print(1 / 0)\nexcept Exception:\n    print(\"____\")", "expected_output": "error", "hint": "Внутри кавычек error.", "checks": {"required": ["try", "except", "print"], "forbidden": []}},
                    {"prompt": "Поймай ValueError при int(\"abc\"): напечатай bad.", "starter": "try:\n    int(\"abc\")\nexcept ValueError:\n    print(\"____\")", "expected_output": "bad", "hint": "Напечатай bad.", "checks": {"required": ["except", "print"], "forbidden": []}},
                ],
            },
        ],
    },
    "rust": {
        "name": "Rust",
        "icon": "🦀",
        "subject": "С нуля",
        "lang": "rust",
        "lessons": [
            {
                "id": "rs-1",
                "title": "Hello, Rust",
                "cards": [
                    {"title": "fn main", "text": "Точка входа — fn main() { ... }. Код внутри фигурных скобок выполняется при запуске."},
                    {"title": "println!", "text": "println!(\"Привет\") печатает строку и переносит строку. Восклицательный знак означает макрос."},
                ],
                "quiz": [
                    {"q": "С какой функции начинается программа?", "options": ["start()", "main()", "print()", "run()"], "answer": 1, "explain": "Точка входа — main."},
                    {"q": "Как напечатать строку?", "options": ["print(\"x\")", "println!(\"x\")", "echo \"x\"", "console.log(\"x\")"], "answer": 1, "explain": "В Rust — макрос println!."},
                    {"q": "Что означает ! после println?", "options": ["Ошибку", "Макрос", "Комментарий", "Цикл"], "answer": 1, "explain": "println! — макрос."},
                ],
                "code": [
                    {"prompt": "Напечатай Hello, Rust!", "starter": "fn main() {\n    ____(\"Hello, Rust!\");\n}", "expected_output": "Hello, Rust!", "hint": "println!", "checks": {"required": ["println!", "fn main"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-2",
                "title": "Переменные и mut",
                "cards": [
                    {"title": "let", "text": "let x = 5; создаёт неизменяемую переменную. let mut y = 5; — изменяемую."},
                    {"title": "Типы", "text": "i32 — целые, f64 — дробные, bool — true/false, &str — строки."},
                ],
                "quiz": [
                    {"q": "Как сделать переменную изменяемой?", "options": ["let x = 5", "let mut x = 5", "var x = 5", "mutable x = 5"], "answer": 1, "explain": "mut делает переменную изменяемой."},
                    {"q": "Что означает i32?", "options": ["Дробное", "Целое 32 бита", "Строка", "Булево"], "answer": 1, "explain": "32-битное целое."},
                    {"q": "Какой тип у true?", "options": ["i32", "bool", "f64", "str"], "answer": 1, "explain": "Логический тип bool."},
                ],
                "code": [
                    {"prompt": "Создай mut x = 10 и напечатай x.", "starter": "fn main() {\n    let ____ x = 10;\n    println!(\"{}\", x);\n}", "expected_output": "10", "hint": "mut", "checks": {"required": ["mut", "println!"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-3",
                "title": "Условия",
                "cards": [
                    {"title": "if/else", "text": "if x > 0 { ... } else { ... }. Условие без скобок, скобки фигурные."},
                    {"title": "Сравнения", "text": "== != > < >= <=. Логика: && || !."},
                ],
                "quiz": [
                    {"q": "Как записать «если x больше 5»?", "options": ["if x > 5", "if (x > 5)", "if x > 5 then", "when x > 5"], "answer": 0, "explain": "Скобки не нужны."},
                    {"q": "Логическое И в Rust?", "options": ["and", "&&", "&", "||"], "answer": 1, "explain": "И — &&."},
                    {"q": "Что делает else?", "options": ["Повторяет", "Ветка иначе", "Выход", "Комментарий"], "answer": 1, "explain": "else — иначе."},
                ],
                "code": [
                    {"prompt": "Если x = 5 больше 0, напечатай positive.", "starter": "fn main() {\n    let x = 5;\n    if x > ____ {\n        println!(\"positive\");\n    }\n}", "expected_output": "positive", "hint": "Сравни с 0.", "checks": {"required": ["if", "println!"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-4",
                "title": "Циклы",
                "cards": [
                    {"title": "for и range", "text": "for i in 0..3 { ... } — i = 0,1,2. 0..=3 включает 3."},
                    {"title": "while и loop", "text": "while условие { ... }. loop { ... } — бесконечный цикл с break."},
                ],
                "quiz": [
                    {"q": "Что даёт 0..3?", "options": ["0,1,2", "0,1,2,3", "1,2,3", "3"], "answer": 0, "explain": "Конец не включается."},
                    {"q": "Как выйти из loop?", "options": ["exit", "break", "return", "stop"], "answer": 1, "explain": "break."},
                    {"q": "Что такое while?", "options": ["Цикл с условием", "Функция", "Макрос", "Тип"], "answer": 0, "explain": "Цикл, пока условие истинно."},
                ],
                "code": [
                    {"prompt": "Напечатай 0, 1, 2 в столбик.", "starter": "fn main() {\n    for i in 0..____ {\n        println!(\"{}\", i);\n    }\n}", "expected_output": "0\n1\n2", "hint": "0..3", "checks": {"required": ["for", "println!"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-5",
                "title": "Функции",
                "cards": [
                    {"title": "fn", "text": "fn add(a: i32, b: i32) -> i32 { a + b } — типы параметров и возврата обязательны."},
                    {"title": "Возврат", "text": "Последнее выражение без ; возвращается. Либо return."},
                ],
                "quiz": [
                    {"q": "Как указать возвращаемый тип?", "options": ["-> i32", ": i32", "returns i32", "ret i32"], "answer": 0, "explain": "Стрелка ->."},
                    {"q": "Что вернёт { a + b } без ;?", "options": ["Ничего", "Сумму", "Ошибку", "a"], "answer": 1, "explain": "Последнее выражение — результат."},
                    {"q": "Как объявить функцию?", "options": ["def f()", "fn f()", "function f()", "func f()"], "answer": 1, "explain": "fn."},
                ],
                "code": [
                    {"prompt": "Функция add(a: i32, b: i32) -> i32 возвращает сумму. Напечатай add(2, 3).", "starter": "fn add(a: i32, b: i32) -> i32 {\n    a + ____\n}\nfn main() {\n    println!(\"{}\", add(2, 3));\n}", "expected_output": "5", "hint": "a + b", "checks": {"required": ["fn add", "println!"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-6",
                "title": "Кортежи и массивы",
                "cards": [
                    {"title": "Кортеж", "text": "let t = (1, \"a\"); доступ: t.0, t.1."},
                    {"title": "Массив", "text": "let a = [1, 2, 3]; a.len() == 3. Индекс: a[0]."},
                ],
                "quiz": [
                    {"q": "Как получить первый элемент кортежа t?", "options": ["t[0]", "t.0", "t.first", "t(0)"], "answer": 1, "explain": "Кортеж — через точку."},
                    {"q": "Что вернёт [1,2,3].len()?", "options": ["2", "3", "1", "0"], "answer": 1, "explain": "Длина массива — 3."},
                    {"q": "Как создать массив?", "options": ["[1, 2, 3]", "(1, 2, 3)", "{1, 2, 3}", "list(1,2,3)"], "answer": 0, "explain": "Квадратные скобки."},
                ],
                "code": [
                    {"prompt": "Напечатай длину массива [1,2,3].", "starter": "fn main() {\n    let a = [1, 2, 3];\n    println!(\"{}\", a.____());\n}", "expected_output": "3", "hint": "len()", "checks": {"required": ["len", "println!"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-7",
                "title": "Строки",
                "cards": [
                    {"title": "&str и String", "text": "&str — строковый срез, String — владеющая строка. String::from(\"x\") создаёт String."},
                    {"title": "Методы", "text": ".len(), .to_uppercase(), .push_str()."},
                ],
                "quiz": [
                    {"q": "Как создать String из \"abc\"?", "options": ["String::from(\"abc\")", "str(\"abc\")", "new String(\"abc\")", "string(\"abc\")"], "answer": 0, "explain": "String::from."},
                    {"q": "Что делает to_uppercase()?", "options": ["В нижний регистр", "В верхний регистр", "Удаляет", "Делит"], "answer": 1, "explain": "Верхний регистр."},
                    {"q": "Что такое &str?", "options": ["Срез строки", "Число", "Массив", "Функция"], "answer": 0, "explain": "Строковый срез."},
                ],
                "code": [
                    {"prompt": "Напечатай \"HELLO\" через to_uppercase().", "starter": "fn main() {\n    let s = String::from(\"hello\");\n    println!(\"{}\", s.____());\n}", "expected_output": "HELLO", "hint": "to_uppercase()", "checks": {"required": ["to_uppercase", "println!"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-8",
                "title": "Структуры",
                "cards": [
                    {"title": "struct", "text": "struct Point { x: i32, y: i32 } создаёт свой тип. Экземпляр: Point { x: 1, y: 2 }."},
                    {"title": "Доступ", "text": "p.x, p.y."},
                ],
                "quiz": [
                    {"q": "Как объявить структуру?", "options": ["class Point {}", "struct Point {}", "type Point {}", "object Point {}"], "answer": 1, "explain": "struct."},
                    {"q": "Как создать экземпляр?", "options": ["Point(1, 2)", "Point { x: 1, y: 2 }", "new Point(1, 2)", "Point[1, 2]"], "answer": 1, "explain": "С фигурными скобками и полями."},
                    {"q": "Как получить поле x?", "options": ["p[x]", "p.x", "p->x", "x(p)"], "answer": 1, "explain": "Через точку."},
                ],
                "code": [
                    {"prompt": "Создай Point { x: 1, y: 2 } и напечатай p.x.", "starter": "struct Point {\n    x: i32,\n    y: i32,\n}\nfn main() {\n    let p = Point { x: 1, y: 2 };\n    println!(\"{}\", p.____);\n}", "expected_output": "1", "hint": "p.x", "checks": {"required": ["struct", "println!"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-9",
                "title": "Перечисления и match",
                "cards": [
                    {"title": "enum", "text": "enum Color { Red, Green } — набор вариантов."},
                    {"title": "match", "text": "match value { Color::Red => ..., Color::Green => ... } — разбор вариантов."},
                ],
                "quiz": [
                    {"q": "Как объявить enum?", "options": ["enum Color { Red }", "class Color {}", "struct Color {}", "type Color {}"], "answer": 0, "explain": "enum."},
                    {"q": "Что делает match?", "options": ["Сравнивает строки", "Разбирает варианты", "Создаёт цикл", "Печатает"], "answer": 1, "explain": "match — сопоставление с образцом."},
                    {"q": "Как записать вариант?", "options": ["Color.Red", "Color::Red", "Red(Color)", "Color->Red"], "answer": 1, "explain": "Через ::."},
                ],
                "code": [
                    {"prompt": "match по true: напечатай yes.", "starter": "fn main() {\n    let b = true;\n    match b {\n        true => println!(\"____\"),\n        false => println!(\"no\"),\n    }\n}", "expected_output": "yes", "hint": "yes", "checks": {"required": ["match", "println!"], "forbidden": []}},
                ],
            },
            {
                "id": "rs-10",
                "title": "Итоговый проект",
                "cards": [
                    {"title": "Собираем всё", "text": "Переменные, циклы, функции и печать вместе. Например, сумма чисел от 1 до 5."},
                    {"title": "Отладка", "text": "Компилятор указывает строку и причину ошибки. Читай сообщение с конца."},
                ],
                "quiz": [
                    {"q": "Что выведет сумма 1..=5?", "options": ["10", "15", "5", "20"], "answer": 1, "explain": "1+2+3+4+5 = 15."},
                    {"q": "Как объявить изменяемую сумму?", "options": ["let s = 0", "let mut s = 0", "var s = 0", "const s = 0"], "answer": 1, "explain": "mut."},
                    {"q": "Что печатает println!(\"{}\", 5)?", "options": ["{}", "5", "Ошибку", "println"], "answer": 1, "explain": "Подставляет 5."},
                ],
                "code": [
                    {"prompt": "Напечатай сумму 1+2+3+4+5 = 15 через цикл.", "starter": "fn main() {\n    let mut s = 0;\n    for i in 1..=5 {\n        s = s + ____;\n    }\n    println!(\"{}\", s);\n}", "expected_output": "15", "hint": "s = s + i", "checks": {"required": ["for", "println!"], "forbidden": []}},
                ],
            },
        ],
    },
    "cpp": {
        "name": "C++",
        "icon": "➕",
        "subject": "С нуля",
        "lang": "cpp",
        "lessons": [
            {
                "id": "cpp-1",
                "title": "Hello, C++",
                "cards": [
                    {"title": "int main", "text": "Точка входа — int main() { ... return 0; }. return 0 означает успешное завершение."},
                    {"title": "std::cout", "text": "#include <iostream> подключает ввод-вывод. std::cout << \"Привет\"; печатает строку."},
                ],
                "quiz": [
                    {"q": "Какая точка входа в C++?", "options": ["start()", "main()", "print()", "run()"], "answer": 1, "explain": "main."},
                    {"q": "Как вывести строку?", "options": ["print(\"x\")", "std::cout << \"x\";", "echo \"x\"", "println!(\"x\")"], "answer": 1, "explain": "std::cout."},
                    {"q": "Что означает return 0?", "options": ["Ошибка", "Успешное завершение", "Пауза", "Цикл"], "answer": 1, "explain": "0 — успех."},
                ],
                "code": [
                    {"prompt": "Напечатай Hello, C++!", "starter": "#include <iostream>\nint main() {\n    std::cout << \"____\";\n    return 0;\n}", "expected_output": "Hello, C++!", "hint": "Hello, C++!", "checks": {"required": ["std::cout", "#include"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-2",
                "title": "Переменные и типы",
                "cards": [
                    {"title": "Типы", "text": "int — целые, double — дробные, bool — true/false, std::string — строки."},
                    {"title": "Объявление", "text": "int x = 5; double y = 2.5; bool b = true;"},
                ],
                "quiz": [
                    {"q": "Какой тип для 3.14?", "options": ["int", "double", "bool", "char"], "answer": 1, "explain": "double."},
                    {"q": "Как объявить целое?", "options": ["int x = 5;", "x = 5;", "var x = 5;", "let x = 5;"], "answer": 0, "explain": "int x = 5;"},
                    {"q": "Что хранит bool?", "options": ["Число", "true/false", "Строку", "Символ"], "answer": 1, "explain": "Логическое значение."},
                ],
                "code": [
                    {"prompt": "Объяви int x = 7 и напечатай x.", "starter": "#include <iostream>\nint main() {\n    ____ x = 7;\n    std::cout << x;\n    return 0;\n}", "expected_output": "7", "hint": "int", "checks": {"required": ["int", "std::cout"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-3",
                "title": "Ввод std::cin",
                "cards": [
                    {"title": "cin", "text": "int x; std::cin >> x; читает число с клавиатуры."},
                    {"title": "cout и endl", "text": "std::endl переводит строку и сбрасывает буфер."},
                ],
                "quiz": [
                    {"q": "Что читает std::cin?", "options": ["Выводит", "Вводит", "Компилирует", "Удаляет"], "answer": 1, "explain": "cin — ввод."},
                    {"q": "Что делает std::endl?", "options": ["Пробел", "Перевод строки", "Табуляция", "Конец"], "answer": 1, "explain": "Перевод строки."},
                    {"q": "Как прочитать число в x?", "options": ["cin << x;", "std::cin >> x;", "std::cout >> x;", "input(x);"], "answer": 1, "explain": "std::cin >> x;"},
                ],
                "code": [
                    {"prompt": "Напечатай 5 и перевод строки.", "starter": "#include <iostream>\nint main() {\n    std::cout << 5 << ____;\n    return 0;\n}", "expected_output": "5\n", "hint": "std::endl", "checks": {"required": ["std::cout"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-4",
                "title": "Условия",
                "cards": [
                    {"title": "if/else", "text": "if (x > 0) { ... } else { ... }. Условие в круглых скобках."},
                    {"title": "Логика", "text": "&& — и, || — или, ! — не."},
                ],
                "quiz": [
                    {"q": "Как записать условие?", "options": ["if x > 0", "if (x > 0)", "if x > 0 then", "when (x > 0)"], "answer": 1, "explain": "Скобки обязательны."},
                    {"q": "Логическое И?", "options": ["and", "&&", "&", "||"], "answer": 1, "explain": "&&."},
                    {"q": "Что делает else?", "options": ["Повторяет", "Ветка иначе", "Выход", "Комментарий"], "answer": 1, "explain": "Иначе."},
                ],
                "code": [
                    {"prompt": "Если x = 5 больше 0, напечатай positive.", "starter": "#include <iostream>\nint main() {\n    int x = 5;\n    if (x > ____) {\n        std::cout << \"positive\";\n    }\n    return 0;\n}", "expected_output": "positive", "hint": "0", "checks": {"required": ["if", "std::cout"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-5",
                "title": "Циклы",
                "cards": [
                    {"title": "for", "text": "for (int i = 0; i < 3; i++) { ... } — i = 0,1,2."},
                    {"title": "while", "text": "while (условие) { ... }."},
                ],
                "quiz": [
                    {"q": "Сколько раз выполнится for (i=0; i<3; i++)?", "options": ["2", "3", "4", "1"], "answer": 1, "explain": "i = 0,1,2 — три раза."},
                    {"q": "Что делает i++?", "options": ["Умножает", "Увеличивает на 1", "Уменьшает", "Сбрасывает"], "answer": 1, "explain": "Инкремент."},
                    {"q": "Что такое while?", "options": ["Цикл с условием", "Функция", "Тип", "Макрос"], "answer": 0, "explain": "Цикл."},
                ],
                "code": [
                    {"prompt": "Напечатай 0,1,2 через for.", "starter": "#include <iostream>\nint main() {\n    for (int i = 0; i < ____; i++) {\n        std::cout << i << std::endl;\n    }\n    return 0;\n}", "expected_output": "0\n1\n2\n", "hint": "3", "checks": {"required": ["for", "std::cout"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-6",
                "title": "Функции",
                "cards": [
                    {"title": "Объявление", "text": "int add(int a, int b) { return a + b; } — тип возврата указывается до имени."},
                    {"title": "Вызов", "text": "add(2, 3) вернёт 5."},
                ],
                "quiz": [
                    {"q": "Как указать тип возврата?", "options": ["до имени", "после имени", "не указывается", "через ->"], "answer": 0, "explain": "int add(...)."},
                    {"q": "Что делает return?", "options": ["Печатает", "Возвращает значение", "Создаёт цикл", "Комментирует"], "answer": 1, "explain": "Возврат."},
                    {"q": "Как вызвать add(2,3)?", "options": ["add[2,3]", "add(2, 3)", "add 2 3", "call add"], "answer": 1, "explain": "Скобки."},
                ],
                "code": [
                    {"prompt": "Функция add возвращает сумму. Напечатай add(2,3).", "starter": "#include <iostream>\nint add(int a, int b) {\n    return a + ____;\n}\nint main() {\n    std::cout << add(2, 3);\n    return 0;\n}", "expected_output": "5", "hint": "b", "checks": {"required": ["return", "std::cout"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-7",
                "title": "Массивы и vector",
                "cards": [
                    {"title": "Массив", "text": "int a[3] = {1, 2, 3}; a[0] == 1."},
                    {"title": "std::vector", "text": "#include <vector>; std::vector<int> v = {1,2,3}; v.size() — длина, v.push_back(x) добавляет."},
                ],
                "quiz": [
                    {"q": "Как получить длину vector?", "options": ["v.len()", "v.size()", "v.length", "v.count"], "answer": 1, "explain": "size()."},
                    {"q": "Как добавить элемент?", "options": ["v.add(x)", "v.push_back(x)", "v.append(x)", "v += x"], "answer": 1, "explain": "push_back."},
                    {"q": "Индекс первого элемента?", "options": ["1", "0", "v.first", "v[1]"], "answer": 1, "explain": "С нуля."},
                ],
                "code": [
                    {"prompt": "Напечатай размер vector {1,2,3}.", "starter": "#include <iostream>\n#include <vector>\nint main() {\n    std::vector<int> v = {1, 2, 3};\n    std::cout << v.____();\n    return 0;\n}", "expected_output": "3", "hint": "size()", "checks": {"required": ["vector", "std::cout"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-8",
                "title": "Строки",
                "cards": [
                    {"title": "std::string", "text": "#include <string>; std::string s = \"abc\"; s.size() == 3."},
                    {"title": "Методы", "text": "s + \"d\" — конкатенация. s[0] — первый символ."},
                ],
                "quiz": [
                    {"q": "Какой заголовок для строк?", "options": ["<string>", "<iostream>", "<vector>", "<text>"], "answer": 0, "explain": "<string>."},
                    {"q": "Что вернёт \"abc\".size()?", "options": ["2", "3", "4", "0"], "answer": 1, "explain": "3."},
                    {"q": "Как соединить строки?", "options": ["a & b", "a + b", "a.concat(b)", "a.b"], "answer": 1, "explain": "Через +."},
                ],
                "code": [
                    {"prompt": "Напечатай размер строки \"abc\".", "starter": "#include <iostream>\n#include <string>\nint main() {\n    std::string s = \"abc\";\n    std::cout << s.____();\n    return 0;\n}", "expected_output": "3", "hint": "size()", "checks": {"required": ["string", "std::cout"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-9",
                "title": "Структуры",
                "cards": [
                    {"title": "struct", "text": "struct Point { int x; int y; }; создаёт тип. Point p; p.x = 1;"},
                    {"title": "Использование", "text": "Поля доступны через точку."},
                ],
                "quiz": [
                    {"q": "Как объявить структуру?", "options": ["class Point {}", "struct Point { int x; };", "type Point {}", "object Point {}"], "answer": 1, "explain": "struct."},
                    {"q": "Как получить поле x?", "options": ["p[x]", "p.x", "p->x", "x(p)"], "answer": 1, "explain": "p.x."},
                    {"q": "Что создаёт struct?", "options": ["Переменную", "Новый тип", "Функцию", "Цикл"], "answer": 1, "explain": "Новый тип."},
                ],
                "code": [
                    {"prompt": "Создай Point p, задай p.x = 1 и напечатай p.x.", "starter": "#include <iostream>\nstruct Point { int x; int y; };\nint main() {\n    Point p;\n    p.____ = 1;\n    std::cout << p.x;\n    return 0;\n}", "expected_output": "1", "hint": "p.x", "checks": {"required": ["struct", "std::cout"], "forbidden": []}},
                ],
            },
            {
                "id": "cpp-10",
                "title": "Итоговый проект",
                "cards": [
                    {"title": "Сумма", "text": "Сумма чисел от 1 до 5 через цикл."},
                    {"title": "Отладка", "text": "Компилятор указывает строку и ошибку. Читай сообщение."},
                ],
                "quiz": [
                    {"q": "Сумма 1..5?", "options": ["10", "15", "5", "20"], "answer": 1, "explain": "15."},
                    {"q": "Как объявить сумму?", "options": ["int s = 0;", "s = 0;", "var s = 0;", "sum s;"], "answer": 0, "explain": "int s = 0;"},
                    {"q": "Что печатает std::cout << 5;", "options": ["5", "x", "Ошибку", "ничего"], "answer": 0, "explain": "5."},
                ],
                "code": [
                    {"prompt": "Напечатай сумму 1+2+3+4+5 = 15.", "starter": "#include <iostream>\nint main() {\n    int s = 0;\n    for (int i = 1; i <= 5; i++) {\n        s = s + ____;\n    }\n    std::cout << s;\n    return 0;\n}", "expected_output": "15", "hint": "i", "checks": {"required": ["for", "std::cout"], "forbidden": []}},
                ],
            },
        ],
    },
}
