CPP_LESSONS = [
  {
    "id": "cpp-1",
    "title": "Что такое программа и как напечатать текст",
    "cards": [
      {"title": "Программа — это список команд", "text": "Программа — это список команд. Компьютер выполняет их по порядку, одну за другой. Команды записывают в файле, чтобы компьютер понял и выполнил."},
      {"title": "Печать текста", "text": "#include <iostream> — строчка, которая подключает команду для печати текста; просто пиши её первой. Печать делает std::cout << \"Hello\";. Текст в кавычках выводится как есть."}
    ],
    "quiz": [
      {"q": "Что такое программа?", "options": ["список команд для компьютера", "рисунок на экране", "название файла", "ошибка в тексте"], "answer": 0, "explain": "Программа — это команды, которые компьютер выполняет по порядку."},
      {"q": "Что делает команда std::cout?", "options": ["печатает текст на экране", "выключает компьютер", "читает число с клавиатуры", "удаляет файл"], "answer": 0, "explain": "std::cout выводит то, что стоит после <<."},
      {"q": "В каком порядке компьютер выполняет команды?", "options": ["сверху вниз", "снизу вверх", "в случайном порядке", "только последнюю"], "answer": 0, "explain": "Команды идут одна за другой, сверху вниз."}
    ],
    "code": [
      {
        "prompt": "Напечатай текст Hello!",
        "starter": "#include <iostream>\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "Hello!\n",
        "hint": "std::cout << \"Hello!\" << std::endl;",
        "checks": {"required": ["#include <iostream>", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Напечатай текст I learn C++",
        "starter": "#include <iostream>\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "I learn C++\n",
        "hint": "std::cout << \"I learn C++\" << std::endl;",
        "checks": {"required": ["#include <iostream>", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-2",
    "title": "Числа и переменные: int, double, bool",
    "cards": [
      {"title": "Переменная — коробка с именем", "text": "Переменная — это коробка с именем, где лежит значение. Сначала пишут тип, потом имя: int age = 20;. Значение в коробке можно менять."},
      {"title": "Три простых типа", "text": "int — целые числа, double — числа с точкой, bool — только true или false (да или нет). Пример: int n = 3; double p = 2.5; bool ok = true;. Дробную часть пиши через точку."}
    ],
    "quiz": [
      {"q": "Что такое переменная?", "options": ["коробка с именем для значения", "команда печати", "ошибка в коде", "название программы"], "answer": 0, "explain": "В переменной хранится значение, у неё есть имя и тип."},
      {"q": "Каким типом записать число 3.14?", "options": ["int", "double", "bool", "char"], "answer": 1, "explain": "double — числа с точкой, int — только целые."},
      {"q": "Что напечатает std::cout << 4 + 1;", "options": ["41", "5", "4+1", "Ошибка"], "answer": 1, "explain": "Сначала компьютер сложит 4 + 1 и напечатает 5."}
    ],
    "code": [
      {
        "prompt": "Измени число в переменной x так, чтобы напечаталось 42.",
        "starter": "#include <iostream>\nint main() {\n    int x = ____;\n    std::cout << x << std::endl;\n    return 0;\n}",
        "expected_output": "42\n",
        "hint": "Впиши 42: int x = 42;",
        "checks": {"required": ["42", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Сложи два числа a = 8 и b = 9 и напечатай сумму.",
        "starter": "#include <iostream>\nint main() {\n    int a = 8;\n    int b = 9;\n    ____;\n    return 0;\n}",
        "expected_output": "17\n",
        "hint": "std::cout << a + b << std::endl;",
        "checks": {"required": ["a + b", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-3",
    "title": "Ввод с клавиатуры: std::cin",
    "cards": [
      {"title": "Читаем число", "text": "std::cin читает то, что человек вводит с клавиатуры. Пример: int n; std::cin >> n;. После этого в n лежит введённое число."},
      {"title": "Два числа сразу", "text": "Два числа читаются сразу: std::cin >> a >> b;. Числа разделяют пробелом. Тип переменной должен совпадать: для числа — int."}
    ],
    "quiz": [
      {"q": "Что делает std::cin?", "options": ["читает ввод с клавиатуры", "печатает текст", "считает сумму", "запускает программу"], "answer": 0, "explain": "std::cin берёт данные, которые ввёл человек."},
      {"q": "Какой знак читает из std::cin?", "options": ["<<", ">>", "=", "=="], "answer": 1, "explain": ">> читает, << печатает."},
      {"q": "Что окажется в n после std::cin >> n;, если ввести 7?", "options": ["7", "0", "ничего", "текст"], "answer": 0, "explain": "В переменную n попадёт введённое число 7."}
    ],
    "code": [
      {
        "prompt": "Прочитай число и напечатай его удвоенным. Пример: ввод 6 — вывод 12.",
        "starter": "#include <iostream>\nint main() {\n    int n;\n    std::cin >> n;\n    ____;\n    return 0;\n}",
        "expected_output": "12\n",
        "hint": "std::cout << n * 2 << std::endl;",
        "checks": {"required": ["std::cin", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Прочитай два числа и напечатай их сумму. Пример: ввод 4 5 — вывод 9.",
        "starter": "#include <iostream>\nint main() {\n    int a, b;\n    std::cin >> a >> b;\n    ____;\n    return 0;\n}",
        "expected_output": "9\n",
        "hint": "std::cout << a + b << std::endl;",
        "checks": {"required": ["std::cin", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-4",
    "title": "Условия: if и else",
    "cards": [
      {"title": "Если условие верное", "text": "if проверяет условие. Если оно верное, выполняется код в фигурных скобках. Пример: if (x > 5) { std::cout << \"big\"; }."},
      {"title": "Иначе — else", "text": "else выполняется, когда условие оказалось неверным. Сравнения: == равно, > больше, < меньше. Не путай = (положить) и == (сравнить)."}
    ],
    "quiz": [
      {"q": "Что делает if?", "options": ["проверяет условие", "печатает текст", "создаёт переменную", "повторяет код"], "answer": 0, "explain": "if смотрит на условие и решает, выполнять ли код."},
      {"q": "Что напечатает: int x = 3; if (x > 5) std::cout << \"A\"; else std::cout << \"B\";", "options": ["A", "B", "AB", "ничего"], "answer": 1, "explain": "3 > 5 неверно, поэтому срабатывает else."},
      {"q": "Какой знак значит «равно» при сравнении?", "options": ["=", "==", "+", "<>"], "answer": 1, "explain": "== сравнивает два значения."}
    ],
    "code": [
      {
        "prompt": "Если x больше 10, напечатай big, иначе small. Число x = 15 уже задано.",
        "starter": "#include <iostream>\nint main() {\n    int x = 15;\n    ____;\n    return 0;\n}",
        "expected_output": "big\n",
        "hint": "if (x > 10) { std::cout << \"big\"; } else { std::cout << \"small\"; }",
        "checks": {"required": ["if", "else", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Если n чётное, напечатай even, иначе odd. Число n = 7 уже задано.",
        "starter": "#include <iostream>\nint main() {\n    int n = 7;\n    ____;\n    return 0;\n}",
        "expected_output": "odd\n",
        "hint": "Чётное — когда остаток от деления на 2 равен 0: if (n % 2 == 0) ... else ...",
        "checks": {"required": ["%", "if", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-5",
    "title": "Повторяем команды: циклы for и while",
    "cards": [
      {"title": "Повтор много раз", "text": "Цикл повторяет команды много раз. Пример: for (int i = 1; i <= 5; ++i) { std::cout << i; }. i — счётчик: начинается с 1 и растёт до 5."},
      {"title": "Повтор, пока верно", "text": "while повторяет, пока условие верное. Внутри надо менять счётчик: int i = 0; while (i < 3) { std::cout << i; ++i; }. Иначе цикл не закончится."}
    ],
    "quiz": [
      {"q": "Сколько раз сработает for (int i = 1; i <= 3; ++i)?", "options": ["2", "3", "4", "бесконечно"], "answer": 1, "explain": "i будет 1, 2 и 3 — три раза."},
      {"q": "Что делает ++i?", "options": ["прибавляет 1 к i", "вычитает 1 из i", "печатает i", "проверяет i"], "answer": 0, "explain": "++i увеличивает счётчик на единицу."},
      {"q": "Когда while заканчивается?", "options": ["когда условие станет неверным", "сразу после первой строки", "через 10 повторов", "никогда"], "answer": 0, "explain": "while проверяет условие перед каждым повтором."}
    ],
    "code": [
      {
        "prompt": "С помощью for напечатай числа 1, 2 и 3 — каждое на новой строке.",
        "starter": "#include <iostream>\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "1\n2\n3\n",
        "hint": "for (int i = 1; i <= 3; ++i) std::cout << i << std::endl;",
        "checks": {"required": ["for", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "С помощью while посчитай сумму 1 + 2 + 3 и напечатай 6.",
        "starter": "#include <iostream>\nint main() {\n    int sum = 0;\n    int i = 1;\n    ____;\n    return 0;\n}",
        "expected_output": "6\n",
        "hint": "while (i <= 3) { sum += i; ++i; } затем std::cout << sum << std::endl;",
        "checks": {"required": ["while", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-6",
    "title": "Свои команды: функции и return",
    "cards": [
      {"title": "Функция — своя команда", "text": "Функция — своя команда с именем. Пример: int square(int x) { return x * x; }. Команда square берёт число и возвращает его квадрат."},
      {"title": "return отдаёт результат", "text": "return отдаёт результат и заканчивает работу функции. Если результата нет, пишут void. Пример: void hello() { std::cout << \"Hi\"; }."}
    ],
    "quiz": [
      {"q": "Зачем нужна функция?", "options": ["чтобы не писать одно и то же много раз", "чтобы включить компьютер", "чтобы удалить код", "чтобы напечатать файл"], "answer": 0, "explain": "Функцию пишут один раз и вызывают сколько нужно."},
      {"q": "Что делает return?", "options": ["возвращает результат", "печатает текст", "создаёт цикл", "запускает программу"], "answer": 0, "explain": "return отдаёт значение тому, кто вызвал функцию."},
      {"q": "Что вернёт square(4), если int square(int x) { return x * x; }?", "options": ["4", "8", "16", "x*x"], "answer": 2, "explain": "4 * 4 = 16."}
    ],
    "code": [
      {
        "prompt": "Допиши функцию square: она возвращает квадрат числа x. В main её уже вызывают для 5.",
        "starter": "#include <iostream>\nint square(int x) {\n    ____;\n}\nint main() {\n    std::cout << square(5) << std::endl;\n    return 0;\n}",
        "expected_output": "25\n",
        "hint": "return x * x;",
        "checks": {"required": ["return", "square"], "forbidden": []}
      },
      {
        "prompt": "Допиши функцию add: она возвращает сумму a + b. В main её уже вызывают для 2 и 3.",
        "starter": "#include <iostream>\nint add(int a, int b) {\n    ____;\n}\nint main() {\n    std::cout << add(2, 3) << std::endl;\n    return 0;\n}",
        "expected_output": "5\n",
        "hint": "return a + b;",
        "checks": {"required": ["return", "add"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-7",
    "title": "Много чисел: массив и std::vector",
    "cards": [
      {"title": "Массив — числа подряд", "text": "Массив хранит несколько чисел подряд: int a[3] = {1, 2, 3};. Номера начинаются с 0: a[0] — первое число, a[2] — третье."},
      {"title": "Список чисел — std::vector", "text": "std::vector — список чисел, который можно менять. Пиши #include <vector> второй строчкой. Пример: std::vector<int> v = {4, 5, 6};. v.size() — сколько чисел."}
    ],
    "quiz": [
      {"q": "Какой номер у первого элемента массива?", "options": ["0", "1", "2", "3"], "answer": 0, "explain": "Счёт начинается с нуля."},
      {"q": "Что нужно написать для std::vector?", "options": ["#include <vector>", "#include <string>", "ничего", "return"], "answer": 0, "explain": "Без этой строчки компьютер не знает, что такое std::vector."},
      {"q": "Сколько чисел в std::vector<int> v = {4, 5, 6};", "options": ["2", "3", "6", "0"], "answer": 1, "explain": "Чисел три: 4, 5 и 6, поэтому size() даст 3."}
    ],
    "code": [
      {
        "prompt": "В массиве {1, 2, 3} сложи a[0], a[1] и a[2] и напечатай сумму.",
        "starter": "#include <iostream>\nint main() {\n    int a[3] = {1, 2, 3};\n    ____;\n    return 0;\n}",
        "expected_output": "6\n",
        "hint": "std::cout << a[0] + a[1] + a[2] << std::endl;",
        "checks": {"required": ["a[0]", "a[2]", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Посчитай сумму чисел в std::vector<int> v = {2, 4, 6} с помощью for и напечатай её.",
        "starter": "#include <iostream>\n#include <vector>\nint main() {\n    std::vector<int> v = {2, 4, 6};\n    int sum = 0;\n    ____;\n    return 0;\n}",
        "expected_output": "12\n",
        "hint": "for (int x : v) sum += x; затем std::cout << sum << std::endl;",
        "checks": {"required": ["std::vector", "for", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-8",
    "title": "Текст: std::string",
    "cards": [
      {"title": "Строка — это текст", "text": "std::string — это текст. Пример: std::string name = \"Anna\";. Текст пишут в кавычках. Нужна строчка #include <string>."},
      {"title": "Склеивание и длина", "text": "Текст можно склеивать: std::string s = \"Hi, \" + name;. name.size() — сколько букв. Пример: std::string s = \"code\"; std::cout << s.size(); напечатает 4."}
    ],
    "quiz": [
      {"q": "Что хранит std::string?", "options": ["текст", "число", "цикл", "файл"], "answer": 0, "explain": "std::string хранит текст в кавычках."},
      {"q": "Сколько букв в слове \"code\"?", "options": ["3", "4", "5", "2"], "answer": 1, "explain": "c, o, d, e — четыре буквы."},
      {"q": "Что напечатает: std::string s = \"Hi\"; std::cout << s + \"!\";", "options": ["Hi", "Hi!", "!Hi", "ошибка"], "answer": 1, "explain": "Плюс склеивает текст: Hi + ! = Hi!."}
    ],
    "code": [
      {
        "prompt": "Склей \"Hello, \" и name = \"Anna\" и напечатай результат.",
        "starter": "#include <iostream>\n#include <string>\nint main() {\n    std::string name = \"Anna\";\n    ____;\n    return 0;\n}",
        "expected_output": "Hello, Anna\n",
        "hint": "std::cout << \"Hello, \" + name << std::endl;",
        "checks": {"required": ["std::string", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Напечатай, сколько букв в слове name = \"code\", через size().",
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
      {"title": "Несколько значений вместе", "text": "struct собирает несколько значений в один набор. Пример: struct Point { int x; int y; };. У точки Point есть два поля: x и y."},
      {"title": "Поля и имена", "text": "Поля заполняют так: Point p{2, 3};. Обращаться: p.x. Внутри struct могут быть и текст, и числа: struct Student { std::string name; int grade; };."}
    ],
    "quiz": [
      {"q": "Что делает struct?", "options": ["собирает несколько значений в один набор", "печатает текст", "повторяет код", "читает ввод"], "answer": 0, "explain": "struct — это набор полей под одним именем."},
      {"q": "Как получить x у точки p?", "options": ["p.x", "p->x", "x.p", "Point.x"], "answer": 0, "explain": "К полю обращаются через точку: p.x."},
      {"q": "Что напечатает Point p{2, 3}; std::cout << p.x + p.y;", "options": ["23", "5", "2", "3"], "answer": 1, "explain": "2 + 3 = 5."}
    ],
    "code": [
      {
        "prompt": "Создай точку p{2, 3} и напечатай сумму p.x + p.y.",
        "starter": "#include <iostream>\nstruct Point {\n    int x;\n    int y;\n};\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "5\n",
        "hint": "Point p{2, 3}; std::cout << p.x + p.y << std::endl;",
        "checks": {"required": ["struct", "Point", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Создай Student{\"Anna\", 5} и напечатай имя, пробел и оценку.",
        "starter": "#include <iostream>\n#include <string>\nstruct Student {\n    std::string name;\n    int grade;\n};\nint main() {\n    ____;\n    return 0;\n}",
        "expected_output": "Anna 5\n",
        "hint": "Student s{\"Anna\", 5}; std::cout << s.name << \" \" << s.grade << std::endl;",
        "checks": {"required": ["struct", "std::string", "std::cout"], "forbidden": []}
      }
    ]
  },
  {
    "id": "cpp-10",
    "title": "Указатели и ссылки простыми словами",
    "cards": [
      {"title": "Адрес в памяти", "text": "У каждого значения есть адрес — номер его ячейки в памяти. Указатель хранит такой адрес: int a = 5; int* p = &a;. Звёздочка *p даёт значение по адресу."},
      {"title": "Ссылка — второе имя", "text": "Ссылка — второе имя для переменной: int a = 5; int& r = a;. Меняешь r — меняется a. Пример: void inc(int& x) { x += 1; }."}
    ],
    "quiz": [
      {"q": "Что хранит указатель?", "options": ["адрес значения в памяти", "само число", "текст", "название функции"], "answer": 0, "explain": "Указатель — это переменная с адресом другой переменной."},
      {"q": "Что даёт *p, если p — адрес a?", "options": ["значение a", "адрес a", "новую переменную", "ничего"], "answer": 0, "explain": "Звёздочка берёт значение по адресу."},
      {"q": "Что напечатает: int a = 5; int& r = a; r = 7; std::cout << a;", "options": ["5", "7", "0", "ошибка"], "answer": 1, "explain": "r — второе имя a, поэтому меняется сама a."}
    ],
    "code": [
      {
        "prompt": "Заведи указатель p на a и напечатай значение по указателю.",
        "starter": "#include <iostream>\nint main() {\n    int a = 5;\n    ____;\n    return 0;\n}",
        "expected_output": "5\n",
        "hint": "int* p = &a; std::cout << *p << std::endl;",
        "checks": {"required": ["int*", "&a", "std::cout"], "forbidden": []}
      },
      {
        "prompt": "Допиши функцию addOne: она увеличивает x на 1. В main её уже вызывают для a = 9.",
        "starter": "#include <iostream>\nvoid addOne(int& x) {\n    ____;\n}\nint main() {\n    int a = 9;\n    addOne(a);\n    std::cout << a << std::endl;\n    return 0;\n}",
        "expected_output": "10\n",
        "hint": "x += 1;",
        "checks": {"required": ["int&", "addOne", "x += 1"], "forbidden": []}
      }
    ]
  }
]
