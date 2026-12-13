RUST_LESSONS = [
  {
    "id": "rs-1",
    "title": "Hello world и println!",
    "cards": [
      {
        "title": "Первая программа",
        "text": "Программа на Rust начинается с функции fn main(), которая выполняется первой. Вызов println!(\"Привет, мир!\"); печатает строку и добавляет перевод строки. Точка с запятой завершает инструкцию. Пример: fn main() { println!(\"Привет, мир!\"); }"
      },
      {
        "title": "Макрос println!",
        "text": "println! — это макрос, поэтому после имени стоит восклицательный знак. Он подставляет значения в фигурные скобки: println!(\"{}\", 42); выведет 42. Каждый вызов добавляет перевод строки."
      }
    ],
    "quiz": [
      {
        "q": "С какой функции начинается выполнение программы?",
        "options": [
          "main",
          "start",
          "run",
          "init"
        ],
        "answer": 0,
        "explain": "Выполнение начинается с fn main()."
      },
      {
        "q": "Что делает println!(\"Hi\");?",
        "options": [
          "печатает Hi и перевод строки",
          "только возвращает строку",
          "печатает без перевода строки",
          "создаёт файл"
        ],
        "answer": 0,
        "explain": "println! печатает текст и добавляет символ перевода строки."
      },
      {
        "q": "Как в записи отличить макрос println! от функции?",
        "options": [
          "после имени стоит !",
          "имя пишется заглавными",
          "не нужны скобки",
          "не нужна точка с запятой"
        ],
        "answer": 0,
        "explain": "Восклицательный знак после имени означает макрос."
      }
    ],
    "code": [
      {
        "prompt": "Напечатайте строку Привет, мир!",
        "starter": "fn main() {\n    ____\n}",
        "expected_output": "Привет, мир!\n",
        "hint": "Используйте println!(\"Привет, мир!\");",
        "checks": {
          "required": [
            "println!",
            "Привет"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Напечатайте две строки: Hello и число 42.",
        "starter": "fn main() {\n    ____\n    println!(\"{}\", ____);\n}",
        "expected_output": "Hello\n42\n",
        "hint": "Первая строка: println!(\"Hello\"); во вторую подставьте 42.",
        "checks": {
          "required": [
            "println!",
            "Hello",
            "42"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-2",
    "title": "Переменные: let и mut",
    "cards": [
      {
        "title": "let и mut",
        "text": "Переменная объявляется словом let. По умолчанию она неизменяемая: let x = 5;. Чтобы разрешить изменение, добавьте mut: let mut x = 5; x = 6;."
      },
      {
        "title": "Вывод типа",
        "text": "Rust выводит тип из значения: let count = 3; даёт i32. Тип можно указать явно: let pi: f64 = 3.14;. Присваивать новое значение можно только mut-переменной."
      }
    ],
    "quiz": [
      {
        "q": "Какое слово делает переменную изменяемой?",
        "options": [
          "mut",
          "var",
          "const",
          "let"
        ],
        "answer": 0,
        "explain": "mut разрешает повторное присваивание."
      },
      {
        "q": "Что произойдёт при x = 6; если x объявлена как let x = 5;?",
        "options": [
          "ошибка компиляции",
          "x станет 6",
          "x останется 5",
          "программа напечатает 6"
        ],
        "answer": 0,
        "explain": "Без mut переменная неизменяема, компилятор выдаст ошибку."
      },
      {
        "q": "Как объявить переменную?",
        "options": [
          "let x = 5;",
          "var x = 5;",
          "x := 5;",
          "mut x = 5;"
        ],
        "answer": 0,
        "explain": "Объявление начинается с let."
      }
    ],
    "code": [
      {
        "prompt": "Создайте изменяемую переменную x = 10, измените её на 20 и выведите.",
        "starter": "fn main() {\n    let ____ x = 10;\n    x = 20;\n    println!(\"{}\", x);\n}",
        "expected_output": "20\n",
        "hint": "Добавьте mut после let.",
        "checks": {
          "required": [
            "mut",
            "let",
            "println!"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Сложите две переменные и напечатайте сумму.",
        "starter": "fn main() {\n    let a = 3;\n    let b = 4;\n    println!(\"{}\", ____);\n}",
        "expected_output": "7\n",
        "hint": "Вставьте a + b.",
        "checks": {
          "required": [
            "let",
            "println!",
            "+"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-3",
    "title": "Типы: i32, f64, bool, &str",
    "cards": [
      {
        "title": "Целые и дробные числа",
        "text": "i32 — 32-битное целое, f64 — 64-битное дробное. Пример: let age: i32 = 25; let pi: f64 = 3.14;. Тип указывается после двоеточия."
      },
      {
        "title": "bool и &str",
        "text": "bool принимает true или false. &str — строковый литерал: let lang: &str = \"Rust\";. Эти типы часто встречаются в условиях и сообщениях."
      }
    ],
    "quiz": [
      {
        "q": "Какой тип у литерала 3.14 по умолчанию?",
        "options": [
          "i32",
          "f64",
          "bool",
          "&str"
        ],
        "answer": 1,
        "explain": "Дробные литералы по умолчанию имеют тип f64."
      },
      {
        "q": "Что хранит bool?",
        "options": [
          "число",
          "строку",
          "true или false",
          "символ"
        ],
        "answer": 2,
        "explain": "bool имеет два значения: true и false."
      },
      {
        "q": "Какой тип подходит для строкового литерала?",
        "options": [
          "&str",
          "i32",
          "f64",
          "bool"
        ],
        "answer": 0,
        "explain": "Строковый литерал имеет тип &str."
      }
    ],
    "code": [
      {
        "prompt": "Укажите типы i32 и f64 и напечатайте значения.",
        "starter": "fn main() {\n    let age: ____ = 25;\n    let pi: ____ = 3.14;\n    println!(\"{}\", age);\n    println!(\"{}\", pi);\n}",
        "expected_output": "25\n3.14\n",
        "hint": "После двоеточия укажите i32 и f64.",
        "checks": {
          "required": [
            "i32",
            "f64",
            "println!"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Объявите bool и &str и выведите их через пробел.",
        "starter": "fn main() {\n    let ok: ____ = true;\n    let lang: ____ = \"Rust\";\n    println!(\"{} {}\", ____, ____);\n}",
        "expected_output": "Rust true\n",
        "hint": "Сначала выводится lang, затем ok; типы bool и &str.",
        "checks": {
          "required": [
            "bool",
            "&str",
            "println!"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-4",
    "title": "Условия if/else",
    "cards": [
      {
        "title": "if и else",
        "text": "Условие в if должно иметь тип bool. Пример: if n > 0 { println!(\"плюс\"); } else { println!(\"минус\"); }."
      },
      {
        "title": "else if",
        "text": "Цепочка else if проверяет условия по порядку. Равенство проверяется через ==, а = выполняет присваивание. else срабатывает, если ни одно условие не истинно."
      }
    ],
    "quiz": [
      {
        "q": "Какого типа должно быть условие if?",
        "options": [
          "bool",
          "i32",
          "&str",
          "любого"
        ],
        "answer": 0,
        "explain": "Условие должно быть bool."
      },
      {
        "q": "Как проверить равенство?",
        "options": [
          "=",
          "==",
          "===",
          "eq"
        ],
        "answer": 1,
        "explain": "Сравнение — ==, присваивание — =."
      },
      {
        "q": "Когда выполняется else?",
        "options": [
          "когда условие if ложно",
          "всегда",
          "когда условие истинно",
          "после каждого if"
        ],
        "answer": 0,
        "explain": "else выполняется, если условие if ложно."
      }
    ],
    "code": [
      {
        "prompt": "Для n = 7 напечатайте нечётное в ветке else.",
        "starter": "fn main() {\n    let n = 7;\n    if n % 2 == 0 {\n        ____\n    } else {\n        println!(\"нечётное\");\n    }\n}",
        "expected_output": "нечётное\n",
        "hint": "В ветке if напечатайте чётное.",
        "checks": {
          "required": [
            "if",
            "else",
            "println!"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Для score = 75 напечатайте B.",
        "starter": "fn main() {\n    let score = 75;\n    if score >= 90 {\n        println!(\"A\");\n    } else if score >= ____ {\n        println!(\"B\");\n    } else {\n        println!(\"C\");\n    }\n}",
        "expected_output": "B\n",
        "hint": "Порог для B — 70.",
        "checks": {
          "required": [
            "else if",
            "println!",
            "70"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-5",
    "title": "Циклы loop, while, for",
    "cards": [
      {
        "title": "loop и while",
        "text": "loop повторяет блок бесконечно, выход — break. while выполняет тело, пока условие истинно: let mut i = 0; while i < 3 { i += 1; }."
      },
      {
        "title": "for и диапазоны",
        "text": "for перебирает коллекцию или диапазон. Диапазон 1..=3 включает 3, а 1..3 — нет. Пример: for i in 1..=3 { println!(\"{}\", i); }."
      }
    ],
    "quiz": [
      {
        "q": "Как выйти из loop?",
        "options": [
          "break",
          "stop",
          "exit",
          "return"
        ],
        "answer": 0,
        "explain": "break прерывает цикл."
      },
      {
        "q": "Сколько чисел выведет for i in 1..4?",
        "options": [
          "4",
          "3",
          "2",
          "бесконечно"
        ],
        "answer": 1,
        "explain": "Диапазон 1..4 не включает 4: будет 1, 2, 3."
      },
      {
        "q": "Когда while завершается?",
        "options": [
          "когда условие станет ложным",
          "после одного шага",
          "только по break",
          "никогда"
        ],
        "answer": 0,
        "explain": "while проверяет условие перед каждым шагом."
      }
    ],
    "code": [
      {
        "prompt": "Выведите числа от 1 до 3, каждое с новой строки.",
        "starter": "fn main() {\n    for i in ____ {\n        println!(\"{}\", i);\n    }\n}",
        "expected_output": "1\n2\n3\n",
        "hint": "Используйте диапазон 1..=3.",
        "checks": {
          "required": [
            "for",
            "println!",
            "1..=3"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Увеличивайте n, пока оно меньше 5, затем напечатайте n.",
        "starter": "fn main() {\n    let mut n = 0;\n    ____ n < 5 {\n        n += 1;\n    }\n    println!(\"{}\", n);\n}",
        "expected_output": "5\n",
        "hint": "Используйте while.",
        "checks": {
          "required": [
            "while",
            "mut",
            "println!"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-6",
    "title": "Функции и return",
    "cards": [
      {
        "title": "Объявление функции",
        "text": "Функция объявляется через fn, параметры указываются с типами. Тип результата пишется после ->: fn add(a: i32, b: i32) -> i32 { a + b }. Вызов: add(2, 3)."
      },
      {
        "title": "return и последнее выражение",
        "text": "Последнее выражение без точки с запятой возвращается неявно. Ключевое слово return завершает функцию досрочно. Например: fn square(x: i32) -> i32 { return x * x; }."
      }
    ],
    "quiz": [
      {
        "q": "Как указать тип возвращаемого значения?",
        "options": [
          ":",
          "->",
          "=>",
          "as"
        ],
        "answer": 1,
        "explain": "Тип результата пишется после ->."
      },
      {
        "q": "Что вернёт fn f() -> i32 { 7 }?",
        "options": [
          "7",
          "ошибку компиляции",
          "()",
          "0"
        ],
        "answer": 0,
        "explain": "Последнее выражение возвращается неявно."
      },
      {
        "q": "Как вызвать функцию add с аргументами 2 и 3?",
        "options": [
          "add(2, 3)",
          "add[2, 3]",
          "call add(2,3)",
          "fn add(2,3)"
        ],
        "answer": 0,
        "explain": "Вызов функции: имя и аргументы в круглых скобках."
      }
    ],
    "code": [
      {
        "prompt": "Допишите функцию add и напечатайте add(2, 3).",
        "starter": "fn add(a: i32, b: i32) -> i32 {\n    ____\n}\n\nfn main() {\n    println!(\"{}\", add(2, 3));\n}",
        "expected_output": "5\n",
        "hint": "Верните a + b без точки с запятой.",
        "checks": {
          "required": [
            "fn",
            "->",
            "println!"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Функция square должна вернуть квадрат числа через return.",
        "starter": "fn square(x: i32) -> i32 {\n    ____ x * x;\n}\n\nfn main() {\n    println!(\"{}\", square(4));\n}",
        "expected_output": "16\n",
        "hint": "Используйте return.",
        "checks": {
          "required": [
            "fn",
            "return",
            "println!"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-7",
    "title": "Кортежи и массивы",
    "cards": [
      {
        "title": "Кортежи",
        "text": "Кортеж объединяет значения разных типов: let t = (1, \"two\");. Элементы доступны по индексам t.0 и t.1. Кортеж можно распаковать: let (a, b) = t;."
      },
      {
        "title": "Массивы",
        "text": "Массив хранит фиксированное число элементов одного типа: let a = [10, 20, 30];. Элемент берётся по индексу: a[0]. Длина массива — a.len()."
      }
    ],
    "quiz": [
      {
        "q": "Как обратиться к первому элементу кортежа t?",
        "options": [
          "t.0",
          "t[0]",
          "t{0}",
          "t(0)"
        ],
        "answer": 0,
        "explain": "Элементы кортежа доступны через точку и индекс."
      },
      {
        "q": "Что верно про массив?",
        "options": [
          "длина фиксирована",
          "хранит разные типы",
          "длина меняется",
          "нет индексов"
        ],
        "answer": 0,
        "explain": "Массив имеет фиксированную длину и один тип элементов."
      },
      {
        "q": "Что выведет let a = [1, 2, 3]; println!(\"{}\", a[2]);?",
        "options": [
          "2",
          "3",
          "1",
          "ошибка"
        ],
        "answer": 1,
        "explain": "Индексация начинается с нуля, a[2] — третий элемент."
      }
    ],
    "code": [
      {
        "prompt": "Создайте кортеж (1, \"two\") и напечатайте оба элемента.",
        "starter": "fn main() {\n    let t = (1, ____);\n    println!(\"{} {}\", ____, t.1);\n}",
        "expected_output": "1 two\n",
        "hint": "Строка \"two\" и обращение t.0.",
        "checks": {
          "required": [
            "let",
            "println!",
            "t.0"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Напечатайте сумму первого и третьего элементов массива.",
        "starter": "fn main() {\n    let a = [10, 20, 30];\n    println!(\"{}\", ____);\n}",
        "expected_output": "40\n",
        "hint": "Сложите a[0] и a[2].",
        "checks": {
          "required": [
            "let",
            "println!",
            "a[0]",
            "a[2]"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-8",
    "title": "Срезы и строки",
    "cards": [
      {
        "title": "String и &str",
        "text": "String — владеющая строка, её создают через String::from(\"Rust\"). &str — строковый срез, например &s[0..2]. String можно изменять, &str обычно заимствуется."
      },
      {
        "title": "Срезы и длина",
        "text": "Срез &s[a..b] берёт байты с a до b, не включая b. Длина строки — s.len(). Границы среза должны попадать на границы символов UTF-8."
      }
    ],
    "quiz": [
      {
        "q": "Чем String отличается от &str?",
        "options": [
          "владеет данными",
          "неизменяема",
          "хранит только числа",
          "не имеет длины"
        ],
        "answer": 0,
        "explain": "String владеет своей строкой, &str — заимствованный срез."
      },
      {
        "q": "Что вернёт \"hello\".len()?",
        "options": [
          "4",
          "6",
          "5",
          "ошибка"
        ],
        "answer": 2,
        "explain": "В строке hello пять байт."
      },
      {
        "q": "Что делает &s[0..2]?",
        "options": [
          "берёт срез с 0 по 2 не включая 2",
          "включает индекс 2",
          "удаляет символы",
          "создаёт String"
        ],
        "answer": 0,
        "explain": "Верхняя граница диапазона не включается."
      }
    ],
    "code": [
      {
        "prompt": "Создайте String из \"Rust\" и напечатайте срез первых двух байт.",
        "starter": "fn main() {\n    let s = ____;\n    let part = &s[0..2];\n    println!(\"{}\", part);\n}",
        "expected_output": "Ru\n",
        "hint": "Используйте String::from(\"Rust\").",
        "checks": {
          "required": [
            "String::from",
            "println!"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Напечатайте длину строки hello.",
        "starter": "fn main() {\n    let s = \"hello\";\n    println!(\"{}\", ____);\n}",
        "expected_output": "5\n",
        "hint": "Вызовите s.len().",
        "checks": {
          "required": [
            "len()",
            "println!"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-9",
    "title": "Структуры struct",
    "cards": [
      {
        "title": "Определение структуры",
        "text": "struct Point { x: i32, y: i32 } описывает тип с именованными полями. Экземпляр создаётся так: let p = Point { x: 3, y: 4 };. Поле читается через p.x."
      },
      {
        "title": "Поля структуры",
        "text": "Поля могут иметь тип String: struct User { name: String, age: u8 }. При создании владеющую строку передают через String::from(\"Анна\"). Значения полей доступны через u.name и u.age."
      }
    ],
    "quiz": [
      {
        "q": "Как создать экземпляр struct Point?",
        "options": [
          "Point { x: 3, y: 4 }",
          "Point(3, 4)",
          "new Point(3, 4)",
          "Point[3, 4]"
        ],
        "answer": 0,
        "explain": "Поля указываются в фигурных скобках через двоеточие."
      },
      {
        "q": "Как прочитать поле x у p?",
        "options": [
          "p->x",
          "p.x",
          "p[x]",
          "p::x"
        ],
        "answer": 1,
        "explain": "Доступ к полю — через точку."
      },
      {
        "q": "Что задаёт struct?",
        "options": [
          "составной тип с именованными полями",
          "перечисление вариантов",
          "функцию",
          "массив"
        ],
        "answer": 0,
        "explain": "struct описывает набор именованных полей."
      }
    ],
    "code": [
      {
        "prompt": "Создайте Point { x: 3, y: 4 } и напечатайте его поля.",
        "starter": "struct Point {\n    x: i32,\n    y: i32,\n}\n\nfn main() {\n    let p = ____;\n    println!(\"{} {}\", p.x, p.y);\n}",
        "expected_output": "3 4\n",
        "hint": "Создайте Point { x: 3, y: 4 }.",
        "checks": {
          "required": [
            "struct",
            "Point",
            "println!"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Создайте User с именем Анна и возрастом 30 и напечатайте имя и возраст.",
        "starter": "struct User {\n    name: String,\n    age: u8,\n}\n\nfn main() {\n    let u = User { name: ____, age: 30 };\n    println!(\"{} {}\", u.name, u.age);\n}",
        "expected_output": "Анна 30\n",
        "hint": "Имя создайте через String::from(\"Анна\").",
        "checks": {
          "required": [
            "struct",
            "String::from",
            "println!"
          ],
          "forbidden": []
        }
      }
    ]
  },
  {
    "id": "rs-10",
    "title": "Перечисления enum и match",
    "cards": [
      {
        "title": "Перечисления",
        "text": "enum Direction { Up, Down } задаёт набор вариантов. Вариант создаётся через Direction::Up. Варианты могут нести данные: Circle(f64)."
      },
      {
        "title": "match",
        "text": "match сравнивает значение с шаблонами и должен покрывать все варианты. Пример: match d { Direction::Up => println!(\"вверх\"), Direction::Down => println!(\"вниз\") }. match может возвращать значение."
      }
    ],
    "quiz": [
      {
        "q": "Как создать вариант Up перечисления Direction?",
        "options": [
          "Direction.Up",
          "Up(Direction)",
          "Direction::Up",
          "new Direction"
        ],
        "answer": 2,
        "explain": "Вариант создаётся через путь с ::."
      },
      {
        "q": "Что требует match?",
        "options": [
          "покрыть все варианты",
          "ровно один вариант",
          "только числовые типы",
          "наличие else"
        ],
        "answer": 0,
        "explain": "match должен быть исчерпывающим."
      },
      {
        "q": "Что такое Some(5)?",
        "options": [
          "вариант Option",
          "число",
          "строка",
          "кортеж"
        ],
        "answer": 0,
        "explain": "Some — вариант перечисления Option."
      }
    ],
    "code": [
      {
        "prompt": "Создайте Direction::Up и напечатайте вверх через match.",
        "starter": "enum Direction {\n    Up,\n    Down,\n}\n\nfn main() {\n    let d = ____;\n    match d {\n        Direction::Up => println!(\"вверх\"),\n        Direction::Down => println!(\"вниз\"),\n    }\n}",
        "expected_output": "вверх\n",
        "hint": "Присвойте d значение Direction::Up.",
        "checks": {
          "required": [
            "enum",
            "match",
            "Direction::Up"
          ],
          "forbidden": []
        }
      },
      {
        "prompt": "Верните число для варианта Coin::Five через match и напечатайте его.",
        "starter": "enum Coin {\n    Two,\n    Five,\n}\n\nfn main() {\n    let c = Coin::Five;\n    let v = match c {\n        Coin::Two => 2,\n        Coin::Five => ____,\n    };\n    println!(\"{}\", v);\n}",
        "expected_output": "5\n",
        "hint": "Подставьте 5 в ветку Coin::Five.",
        "checks": {
          "required": [
            "enum",
            "match",
            "println!"
          ],
          "forbidden": []
        }
      }
    ]
  }
]
