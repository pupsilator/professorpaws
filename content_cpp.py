CPP_LESSONS = [
  {
    "id": "cpp-1",
    "title": "Hello, world и std::cout",
    "cards": [
      {"title": "Первая программа", "text": "Любая программа на C++ начинается с функции main: с неё стартует выполнение. Директива #include <iostream> подключает потоковый ввод-вывод. Пример: #include <iostream>\nint main() { std::cout << \"Hi\"; return 0; }"},
      {"title": "Вывод через std::cout", "text": "std::cout — стандартный поток вывода, оператор << отправляет в него данные. Несколько значений печатаются цепочкой: std::cout << \"A\" << \"B\". std::endl добавляет перевод строки и сбрасывает буфер."}
    ],
    "quiz": [
      {"q": "Какая функция является точкой входа программы на C++?", "options": ["start", "main", "init", "run"], "answer": 1, "explain": "Выполнение программы начинается с функции int main()."},
      {"q": "Что делает std::endl?", "options": ["Удаляет последний символ", "Очищает экран", "Добавляет перевод строки и сбрасывает буфер", "Завершает программу"], "answer": 2, "explain": "std::endl добавляет перевод строки и сбрасывает буфер потока."},
      {"q": "Что выведет код std::cout << 2 << 3;", "options": ["5", "2 3", "23", "Ошибка"], "answer": 2, "explain": "Оператор << печатает значения подряд, без пробелов, поэтому получится 23."}
    ],
    "code": [
      {
        "prompt": "Выведи одну строку: Hello, World!",
        "starter": "#include <iostream>\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "Hello, World!\n",
        "hint": "std::cout << \"Hello, World!\" << std::endl;",
        "checks": {"required": ["#include <iostream>", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Выведи две строки: сначала C++, затем start (каждая с новой строки).",
        "starter": "#include <iostream>\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "C++\nstart\n",
        "hint": "Сделай два вывода: std::cout << \"C++\" << std::endl; и std::cout << \"start\" << std::endl;",
        "checks": {"required": ["#include <iostream>", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-2",
    "title": "Переменные и типы int, double, bool",
    "cards": [
      {"title": "Объявление переменных", "text": "Переменная создаётся указанием типа и имени: int age = 20;. Тип задаёт, какие значения можно хранить и сколько памяти занимает переменная. Имя начинается с буквы или _, регистр символов важен."},
      {"title": "int, double, bool", "text": "int хранит целые числа, double — дробные, bool — только true или false. Пример: int n = 3; double p = 2.5; bool ok = true;. Дробная часть отделяется точкой, а не запятой."}
    ],
    "quiz": [
      {"q": "Какой тип подходит для числа 3.14?", "options": ["int", "double", "bool", "char"], "answer": 1, "explain": "double хранит дробные числа, int — только целые."},
      {"q": "Какие значения может хранить bool?", "options": ["любые целые числа", "только true и false", "любые дробные", "строки"], "answer": 1, "explain": "bool принимает только true или false."},
      {"q": "Что выведет: int a = 4; std::cout << a + 1;", "options": ["41", "5", "4", "Ошибка"], "answer": 1, "explain": "Сначала вычисляется 4 + 1 = 5, затем результат печатается."}
    ],
    "code": [
      {
        "prompt": "Объяви int a = 5 и int b = 7, выведи их сумму.",
        "starter": "#include <iostream>\nint main() {\n    int a = 5;\n    int b = 7;\n    ____;\n    return 0;\n}",
        "expected_output": "12\n",
        "hint": "std::cout << a + b << std::endl;",
        "checks": {"required": ["int", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Объяви double x = 3.5 и double y = 1.25, выведи их сумму.",
        "starter": "#include <iostream>\nint main() {\n    double x = 3.5;\n    double y = 1.25;\n    ____;\n    return 0;\n}",
        "expected_output": "4.75\n",
        "hint": "std::cout << x + y << std::endl;",
        "checks": {"required": ["double", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-3",
    "title": "Ввод данных через std::cin",
    "cards": [
      {"title": "Чтение с клавиатуры", "text": "std::cin — стандартный поток ввода, оператор >> записывает введённое значение в переменную. Пример: int n; std::cin >> n;. Переменную объявляют заранее, её тип должен совпадать с данными."},
      {"title": "Несколько значений", "text": "Оператор >> применяется цепочкой: std::cin >> a >> b; — значения разделяются пробелом или переводом строки. Перед вводом обычно печатают подсказку: std::cout << \"n: \";. После чтения полезно проверить корректность данных."}
    ],
    "quiz": [
      {"q": "Какой оператор читает данные из std::cin?", "options": ["<<", ">>", "=", "=="], "answer": 1, "explain": ">> читает из потока, << пишет в поток."},
      {"q": "Что произойдёт при std::cin >> a >> b;, если ввести 3 4?", "options": ["ошибка компиляции", "a=34, b=0", "a=3, b=4", "a=4, b=3"], "answer": 2, "explain": "Пробел разделяет значения: a = 3, b = 4."},
      {"q": "Где нужно объявить переменную для ввода?", "options": ["после ввода", "внутри std::cout", "до std::cin, с указанием типа", "объявление не нужно"], "answer": 2, "explain": "Переменную объявляют до ввода, иначе компилятор не знает её тип."}
    ],
    "code": [
      {
        "prompt": "Прочитай два целых числа через std::cin и выведи их сумму. Пример: при вводе 2 3 программа печатает 5.",
        "starter": "#include <iostream>\nint main() {\n    int a, b;\n    std::cin >> a >> b;\n    ____;\n    return 0;\n}",
        "expected_output": "5\n",
        "hint": "std::cout << a + b << std::endl;",
        "checks": {"required": ["std::cin", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Прочитай одно слово через std::cin и выведи \"Hi, \" и это слово. Пример: при вводе Vasya программа печатает Hi, Vasya.",
        "starter": "#include <iostream>\n#include <string>\nint main() {\n    std::string name;\n    std::cin >> name;\n    ____;\n    return 0;\n}",
        "expected_output": "Hi, Vasya\n",
        "hint": "std::cout << \"Hi, \" << name << std::endl;",
        "checks": {"required": ["std::cin", "std::string", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-4",
    "title": "Условия if и else",
    "cards": [
      {"title": "if и else", "text": "Условие проверяется оператором if, альтернатива задаётся через else. Сравнения: ==, !=, <, >, <=, >=; не путай = (присваивание) и == (сравнение). Пример: if (x > 0) { std::cout << \"plus\"; } else { std::cout << \"no\"; }"},
      {"title": "else if и логические операторы", "text": "Несколько вариантов проверяются цепочкой else if, а условия комбинируются через && (и), || (или), ! (не). Пример: if (n % 2 == 0 && n > 0) { std::cout << \"even+\"; }. Ложным считается только нулевое условие."}
    ],
    "quiz": [
      {"q": "Какой оператор сравнивает два значения на равенство?", "options": ["=", "==", "!=", "<>"], "answer": 1, "explain": "== сравнивает, = присваивает."},
      {"q": "Что выведет: int x = 3; if (x > 5) std::cout << \"A\"; else std::cout << \"B\";", "options": ["A", "B", "AB", "ничего"], "answer": 1, "explain": "3 > 5 ложно, поэтому выполняется ветка else."},
      {"q": "Что означает запись a && b?", "options": ["истина, если истинно хотя бы одно условие", "отрицание a", "сравнение a и b", "истина, если истинны оба условия"], "answer": 3, "explain": "&& требует истинности обоих условий."}
    ],
    "code": [
      {
        "prompt": "Если x больше 5, выведи big, иначе small. Переменная x уже объявлена.",
        "starter": "#include <iostream>\nint main() {\n    int x = 10;\n    ____;\n    return 0;\n}",
        "expected_output": "big\n",
        "hint": "if (x > 5) { std::cout << \"big\" << std::endl; } else { std::cout << \"small\" << std::endl; }",
        "checks": {"required": ["if", "else", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Если n чётное, выведи even, иначе odd. Переменная n уже объявлена.",
        "starter": "#include <iostream>\nint main() {\n    int n = 7;\n    ____;\n    return 0;\n}",
        "expected_output": "odd\n",
        "hint": "Проверь остаток: if (n % 2 == 0) ... else ...",
        "checks": {"required": ["%", "if", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-5",
    "title": "Циклы for и while",
    "cards": [
      {"title": "Цикл for", "text": "for собирает инициализацию, условие и шаг в одной строке: for (int i = 0; i < 3; ++i) { ... }. Тело выполняется, пока условие истинно. Пример: for (int i = 1; i <= 3; ++i) std::cout << i << std::endl;"},
      {"title": "Цикл while", "text": "while выполняет тело, пока условие истинно, а счётчик меняют вручную внутри тела. Пример: int i = 0; while (i < 3) { std::cout << i; ++i; }. Если условие не меняется, цикл станет бесконечным."}
    ],
    "quiz": [
      {"q": "Сколько раз выполнится тело цикла for (int i = 0; i < 4; ++i)?", "options": ["3", "4", "5", "бесконечно"], "answer": 1, "explain": "i принимает значения 0, 1, 2, 3 — всего 4 итерации."},
      {"q": "Что делает ++i в цикле?", "options": ["уменьшает i на 1", "увеличивает i на 1", "проверяет i", "обнуляет i"], "answer": 1, "explain": "++i увеличивает счётчик на единицу."},
      {"q": "Когда цикл while завершается?", "options": ["когда тело пустое", "после первого прохода", "всегда после 10 итераций", "когда условие становится ложным"], "answer": 3, "explain": "while проверяет условие перед каждой итерацией и завершается, когда оно ложно."}
    ],
    "code": [
      {
        "prompt": "С помощью цикла for выведи числа от 1 до 5, каждое на новой строке.",
        "starter": "#include <iostream>\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "1\n2\n3\n4\n5\n",
        "hint": "for (int i = 1; i <= 5; ++i) std::cout << i << std::endl;",
        "checks": {"required": ["for", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "С помощью цикла while посчитай сумму чисел от 1 до 4 и выведи её.",
        "starter": "#include <iostream>\nint main() {\n    int sum = 0;\n    int i = 1;\n    ____;\n    return 0;\n}",
        "expected_output": "10\n",
        "hint": "while (i <= 4) { sum += i; ++i; } затем std::cout << sum << std::endl;",
        "checks": {"required": ["while", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-6",
    "title": "Функции и return",
    "cards": [
      {"title": "Своя функция", "text": "Функция объявляется с типом результата, именем и списком параметров: int square(int x) { return x * x; }. return завершает функцию и отдаёт значение. Одну функцию можно вызывать много раз с разными аргументами."},
      {"title": "void и параметры", "text": "Если функция ничего не возвращает, её тип — void, а return; просто завершает её. Параметры передаются по значению, то есть функция получает копию. Пример: void show(int x) { std::cout << x << std::endl; }"}
    ],
    "quiz": [
      {"q": "Что делает return в функции?", "options": ["печатает значение", "возвращает значение и завершает функцию", "объявляет переменную", "создаёт цикл"], "answer": 1, "explain": "return отдаёт результат вызывающему коду и завершает функцию."},
      {"q": "Какой тип у функции, которая ничего не возвращает?", "options": ["int", "void", "bool", "auto"], "answer": 1, "explain": "void означает отсутствие возвращаемого значения."},
      {"q": "Что выведет: int f(int x) { return x + 2; } std::cout << f(3);", "options": ["3", "2", "5", "x+2"], "answer": 2, "explain": "f(3) вернёт 5, и это значение напечатает std::cout."}
    ],
    "code": [
      {
        "prompt": "Допиши функцию square, возвращающую x * x. Вызов уже есть в main.",
        "starter": "#include <iostream>\nint square(int x) {\n    ____;\n}\nint main() {\n    std::cout << square(6) << std::endl;\n    return 0;\n}",
        "expected_output": "36\n",
        "hint": "return x * x;",
        "checks": {"required": ["return", "square"], "forbidden": []}
      },
      {
        "prompt": "Допиши функцию max2, возвращающую большее из a и b. Вызов уже есть в main.",
        "starter": "#include <iostream>\nint max2(int a, int b) {\n    ____;\n}\nint main() {\n    std::cout << max2(3, 9) << std::endl;\n    return 0;\n}",
        "expected_output": "9\n",
        "hint": "if (a > b) return a; return b;",
        "checks": {"required": ["return", "max2"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-7",
    "title": "Массивы и std::vector",
    "cards": [
      {"title": "Массив фиксированного размера", "text": "Массив хранит несколько значений одного типа: int a[3] = {1, 2, 3};. Элементы нумеруются с нуля, a[0] — первый. Размер массива фиксируется при объявлении."},
      {"title": "std::vector", "text": "std::vector — динамический массив из <vector>: std::vector<int> v = {4, 5, 6};. У него есть v.size() и v.push_back(x), а элементы перебирают циклом. Пример: for (int x : v) std::cout << x;"}
    ],
    "quiz": [
      {"q": "С какого индекса начинается массив в C++?", "options": ["с 1", "с 0", "с -1", "с любого"], "answer": 1, "explain": "Первый элемент массива имеет индекс 0."},
      {"q": "Какой заголовочный файл нужен для std::vector?", "options": ["<iostream>", "<vector>", "<string>", "<array>"], "answer": 1, "explain": "std::vector объявлен в заголовочном файле <vector>."},
      {"q": "Что вернёт v.size() для std::vector<int> v = {4, 5, 6};?", "options": ["2", "3", "6", "ошибка"], "answer": 1, "explain": "В векторе три элемента, поэтому size() вернёт 3."}
    ],
    "code": [
      {
        "prompt": "Дан массив int a[3] = {1, 2, 3}. Выведи сумму a[0] + a[1] + a[2].",
        "starter": "#include <iostream>\nint main() {\n    int a[3] = {1, 2, 3};\n    ____;\n    return 0;\n}",
        "expected_output": "6\n",
        "hint": "std::cout << a[0] + a[1] + a[2] << std::endl;",
        "checks": {"required": ["std::cout", "a[0]", "a[2]"], "forbidden": []}
      },
      {
        "prompt": "Создай std::vector<int> v = {4, 5, 6}, посчитай сумму элементов циклом и выведи её.",
        "starter": "#include <iostream>\n#include <vector>\nint main() {\n    std::vector<int> v = {4, 5, 6};\n    int sum = 0;\n    ____;\n    return 0;\n}",
        "expected_output": "15\n",
        "hint": "for (int x : v) sum += x; затем std::cout << sum << std::endl;",
        "checks": {"required": ["std::vector", "for", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-8",
    "title": "Строки std::string",
    "cards": [
      {"title": "Создание строк", "text": "std::string хранит последовательность символов и подключается через <string>. Строки складываются оператором + и сравниваются через ==. Пример: std::string s = \"C++\"; std::cout << s + \"!\";"},
      {"title": "Полезные методы", "text": "У std::string есть s.size() (длина), s[0] (первый символ) и s.substr(начало, длина). Индексы начинаются с нуля. Пример: std::string s = \"code\"; std::cout << s.size();"}
    ],
    "quiz": [
      {"q": "Какой заголовочный файл нужен для std::string?", "options": ["<string>", "<iostream>", "<text>", "<vector>"], "answer": 0, "explain": "std::string объявлен в заголовочном файле <string>."},
      {"q": "Что вернёт (\"ab\" + \"c\").size()?", "options": ["2", "3", "abc", "ошибка"], "answer": 1, "explain": "Строка \"abc\" состоит из трёх символов."},
      {"q": "Что выведет: std::string s = \"hello\"; std::cout << s[0];", "options": ["h", "e", "hello", "0"], "answer": 0, "explain": "s[0] — первый символ строки, то есть h."}
    ],
    "code": [
      {
        "prompt": "Объяви std::string s = \"C++\" и выведи s + \"!\".",
        "starter": "#include <iostream>\n#include <string>\nint main() {\n    std::string s = \"C++\";\n    ____;\n    return 0;\n}",
        "expected_output": "C++!\n",
        "hint": "std::cout << s + \"!\" << std::endl;",
        "checks": {"required": ["std::string", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Объяви std::string name = \"code\" и выведи его длину через size().",
        "starter": "#include <iostream>\n#include <string>\nint main() {\n    std::string name = \"code\";\n    ____;\n    return 0;\n}",
        "expected_output": "4\n",
        "hint": "std::cout << name.size() << std::endl;",
        "checks": {"required": ["std::string", ".size()"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-9",
    "title": "Структуры struct",
    "cards": [
      {"title": "Объявление структуры", "text": "struct объединяет несколько полей в один тип: struct Point { int x; int y; };. После этого Point — полноценный тип, по нему создают переменные. Поля доступны через точку: p.x."},
      {"title": "Инициализация полей", "text": "Поля структуры заполняются списком: Point p = {2, 3}; или Point p{2, 3};. Внутри структуры могут быть другие типы, включая std::string. Пример: struct Student { std::string name; int grade; };"}
    ],
    "quiz": [
      {"q": "Как обратиться к полю x структуры Point p?", "options": ["p->x", "p.x", "Point.x", "x.p"], "answer": 1, "explain": "Поле структуры доступно через точку: p.x."},
      {"q": "Что делает struct?", "options": ["создаёт цикл", "подключает библиотеку", "объединяет поля в новый тип", "объявляет функцию"], "answer": 2, "explain": "struct создаёт новый составной тип из полей."},
      {"q": "Что выведет: Point p{2, 3}; std::cout << p.x + p.y;", "options": ["23", "5", "2", "3"], "answer": 1, "explain": "2 + 3 = 5."}
    ],
    "code": [
      {
        "prompt": "Объяви struct Point с полями int x и int y, создай p{2, 3} и выведи сумму координат.",
        "starter": "#include <iostream>\nstruct Point {\n    int x;\n    int y;\n};\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "5\n",
        "hint": "Point p{2, 3}; std::cout << p.x + p.y << std::endl;",
        "checks": {"required": ["struct", "Point", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Объяви struct Student с полями std::string name и int grade, создай {\"Anna\", 5} и выведи имя, пробел и оценку.",
        "starter": "#include <iostream>\n#include <string>\nstruct Student {\n    std::string name;\n    int grade;\n};\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "Anna 5\n",
        "hint": "Student s{\"Anna\", 5}; std::cout << s.name << \" \" << s.grade << std::endl;",
        "checks": {"required": ["struct", "std::string", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-10",
    "title": "Указатели и ссылки",
    "cards": [
      {"title": "Адрес и указатель", "text": "Указатель хранит адрес переменной: int a = 5; int* p = &a;. Оператор & берёт адрес, а * разыменовывает указатель и даёт значение. Пример: std::cout << *p; напечатает 5."},
      {"title": "Ссылки", "text": "Ссылка — второе имя для существующей переменной: int a = 5; int& r = a;. Через ссылку меняется исходная переменная, а параметр-ссылка позволяет функции изменить аргумент. Пример: void inc(int& x) { x += 1; }"}
    ],
    "quiz": [
      {"q": "Что хранит указатель?", "options": ["значение переменной", "имя переменной", "адрес переменной", "тип переменной"], "answer": 2, "explain": "Указатель хранит адрес, а не само значение."},
      {"q": "Что делает оператор * перед указателем p?", "options": ["берёт адрес", "даёт значение по адресу", "умножает на 2", "удаляет указатель"], "answer": 1, "explain": "* разыменовывает указатель и даёт значение по адресу."},
      {"q": "Что выведет: int a = 5; int& r = a; r = 7; std::cout << a;", "options": ["5", "7", "0", "ошибка"], "answer": 1, "explain": "Ссылка r связана с a, поэтому r = 7 меняет a."}
    ],
    "code": [
      {
        "prompt": "Объяви int a = 5 и указатель p на a, выведи значение по указателю.",
        "starter": "#include <iostream>\nint main() {\n    int a = 5;\n    ____;\n    return 0;\n}",
        "expected_output": "5\n",
        "hint": "int* p = &a; std::cout << *p << std::endl;",
        "checks": {"required": ["int*", "&a", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Допиши функцию addOne, увеличивающую x на 1. Вызов уже есть в main.",
        "starter": "#include <iostream>\nvoid addOne(int& x) {\n    ____;\n}\nint main() {\n    int a = 9;\n    addOne(a);\n    std::cout << a << std::endl;\n    return 0;\n}",
        "expected_output": "10\n",
        "hint": "x += 1;",
        "checks": {"required": ["int&", "addOne", "x += 1"], "forbidden": []}
      }
    ]
  }
]
