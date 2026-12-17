"""
Lesson content for Professor Paws.
Each direction has lessons; each lesson has theory cards and a quiz.
Quiz answers are 0-based indexes into the options list.
"""

DIRECTIONS = {
    "oge": {
        "name": "ОГЭ",
        "icon": "📐",
        "subject": "Математика",
        "lessons": [
            {
                "id": "oge-1",
                "title": "Дроби и проценты",
                "cards": [
                    {
                        "title": "Обыкновенные дроби",
                        "text": "Складываем дроби только с одинаковым знаменателем. Чтобы сложить 2/5 и 3/4, приводим к общему знаменателю 20: 2/5 = 8/20, 3/4 = 15/20. Сумма = 23/20.",
                    },
                    {
                        "title": "Проценты",
                        "text": "Процент — это сотая часть числа. Чтобы найти 15% от 200, умножаем 200 на 0,15. Получаем 30. Чтобы найти число по проценту, делим часть на долю: 30 = 15% от X → X = 30 / 0,15 = 200.",
                    },
                    {
                        "title": "Перевод дробей",
                        "text": "Дробь в десятичную: 3/4 = 0,75. Десятичную в процент: 0,75 = 75%. Процент в дробь: 75% = 0,75 = 3/4. Три формы одного числа.",
                    },
                ],
                "quiz": [
                    {
                        "q": "Вычислите: 2/5 + 3/4",
                        "options": ["5/9", "5/20", "23/20", "6/9"],
                        "answer": 2,
                        "explain": "Приводим к общему знаменателю 20: 8/20 + 15/20 = 23/20.",
                    },
                    {
                        "q": "Сколько процентов составляет 15 от 60?",
                        "options": ["15%", "25%", "40%", "60%"],
                        "answer": 1,
                        "explain": "15/60 = 0,25 = 25%.",
                    },
                    {
                        "q": "Найдите 20% от 350.",
                        "options": ["70", "60", "80", "35"],
                        "answer": 0,
                        "explain": "350 × 0,20 = 70.",
                    },
                    {
                        "q": "Дробь 5/8 в десятичном виде — это:",
                        "options": ["0,58", "0,625", "0,85", "1,6"],
                        "answer": 1,
                        "explain": "5 ÷ 8 = 0,625.",
                    },
                ],
            },
            {
                "id": "oge-2",
                "title": "Алгебраические выражения",
                "cards": [
                    {
                        "title": "Формулы сокращённого умножения",
                        "text": "(a + b)² = a² + 2ab + b². (a − b)² = a² − 2ab + b². a² − b² = (a − b)(a + b). Это три формулы, которые спасают на ОГЭ больше всего.",
                    },
                    {
                        "title": "Разложение на множители",
                        "text": "Вынести общий множитель: 6x² + 9x = 3x(2x + 3). Использовать формулу разности квадратов: x² − 16 = (x − 4)(x + 4).",
                    },
                    {
                        "title": "Степени",
                        "text": "aᵐ · aⁿ = aᵐ⁺ⁿ. aᵐ / aⁿ = aᵐ⁻ⁿ. (aᵐ)ⁿ = aᵐⁿ. a⁰ = 1 (при a ≠ 0). Например, 2³ · 2² = 2⁵ = 32.",
                    },
                ],
                "quiz": [
                    {
                        "q": "Разложите на множители: x² − 9",
                        "options": ["(x−3)²", "(x−3)(x+3)", "(x+3)²", "x(x−9)"],
                        "answer": 1,
                        "explain": "Разность квадратов: x² − 3² = (x − 3)(x + 3).",
                    },
                    {
                        "q": "Упростите: (a + b)² − a²",
                        "options": ["b²", "2ab + b²", "a² + 2ab", "2ab"],
                        "answer": 1,
                        "explain": "(a+b)² = a² + 2ab + b². Вычитаем a²: 2ab + b².",
                    },
                    {
                        "q": "Вычислите: 3⁴",
                        "options": ["12", "27", "64", "81"],
                        "answer": 3,
                        "explain": "3 · 3 · 3 · 3 = 81.",
                    },
                    {
                        "q": "Вынесите общий множитель: 12x² − 8x",
                        "options": ["4x(3x − 2)", "2x(6x − 4)", "4x(3x − 8)", "x(12x − 8)"],
                        "answer": 0,
                        "explain": "НОД коэффициентов 4, общий x: 4x(3x − 2).",
                    },
                ],
            },
            {
                "id": "oge-3",
                "title": "Уравнения",
                "cards": [
                    {
                        "title": "Линейные уравнения",
                        "text": "ax + b = 0 → x = −b/a. Главное правило: переносим слагаемые через знак равенства со сменой знака. Пример: 3x + 6 = 15 → 3x = 9 → x = 3.",
                    },
                    {
                        "title": "Квадратные уравнения",
                        "text": "ax² + bx + c = 0. Дискриминант D = b² − 4ac. Если D > 0 — два корня, D = 0 — один, D < 0 — нет корней. Корни: x = (−b ± √D) / (2a).",
                    },
                    {
                        "title": "Теорема Виета",
                        "text": "Для x² + px + q = 0: сумма корней = −p, произведение = q. Удобно для устного решения: x² − 5x + 6 = 0 → корни 2 и 3 (2 + 3 = 5, 2 · 3 = 6).",
                    },
                ],
                "quiz": [
                    {
                        "q": "Решите: 4x − 8 = 0",
                        "options": ["x = 2", "x = −2", "x = 4", "x = 0,5"],
                        "answer": 0,
                        "explain": "4x = 8 → x = 2.",
                    },
                    {
                        "q": "Сколько корней имеет уравнение x² + 4x + 4 = 0?",
                        "options": ["Нет корней", "Один корень", "Два корня", "Три корня"],
                        "answer": 1,
                        "explain": "D = 16 − 16 = 0, значит один корень x = −2.",
                    },
                    {
                        "q": "Корни уравнения x² − 5x + 6 = 0:",
                        "options": ["1 и 6", "2 и 3", "−2 и −3", "−1 и −6"],
                        "answer": 1,
                        "explain": "Сумма 5, произведение 6: корни 2 и 3.",
                    },
                    {
                        "q": "Найдите D для 2x² + 3x − 5 = 0",
                        "options": ["−31", "9", "49", "31"],
                        "answer": 2,
                        "explain": "D = 3² − 4·2·(−5) = 9 + 40 = 49.",
                    },
                ],
            },
            {
                "id": "oge-4",
                "title": "Геометрия: треугольники",
                "cards": [
                    {
                        "title": "Сумма углов",
                        "text": "Сумма углов любого треугольника = 180°. Внешний угол равен сумме двух внутренних, не смежных с ним.",
                    },
                    {
                        "title": "Теорема Пифагора",
                        "text": "В прямоугольном треугольнике c² = a² + b², где c — гипотенуза. Классика: 3-4-5, 5-12-13, 8-15-17.",
                    },
                    {
                        "title": "Площадь треугольника",
                        "text": "S = ½ · a · h (основание на высоту). Для прямоугольного: S = ½ · катет1 · катет2.",
                    },
                ],
                "quiz": [
                    {
                        "q": "Два угла треугольника равны 45° и 60°. Чему равен третий?",
                        "options": ["65°", "75°", "85°", "105°"],
                        "answer": 1,
                        "explain": "180° − 45° − 60° = 75°.",
                    },
                    {
                        "q": "Катеты прямоугольного треугольника 6 и 8. Найдите гипотенузу.",
                        "options": ["10", "12", "14", "9"],
                        "answer": 0,
                        "explain": "√(36 + 64) = √100 = 10.",
                    },
                    {
                        "q": "Площадь прямоугольного треугольника с катетами 5 и 12:",
                        "options": ["60", "30", "17", "34"],
                        "answer": 1,
                        "explain": "S = ½ · 5 · 12 = 30.",
                    },
                    {
                        "q": "Внешний угол треугольника равен 120°, один внутренний — 50°. Чему равен второй внутренний?",
                        "options": ["70°", "60°", "50°", "40°"],
                        "answer": 0,
                        "explain": "Внешний угол = сумма двух несмежных: 120° − 50° = 70°.",
                    },
                ],
            },
            {
                "id": "oge-5",
                "title": "Вероятность",
                "cards": [
                    {
                        "title": "Классическая вероятность",
                        "text": "P = m / n, где m — число благоприятных исходов, n — общее число исходов. Бросаем кубик: P(выпадет 4) = 1/6.",
                    },
                    {
                        "title": "События",
                        "text": "Вероятность достоверного события = 1, невозможного = 0. Сумма вероятностей всех исходов = 1.",
                    },
                    {
                        "title": "Среднее и медиана",
                        "text": "Среднее — сумма всех чисел, делённая на их количество. Медиана — число в середине упорядоченного ряда (или среднее двух центральных).",
                    },
                ],
                "quiz": [
                    {
                        "q": "Какова вероятность выпадения чётного числа на кубике?",
                        "options": ["1/6", "1/3", "1/2", "2/3"],
                        "answer": 2,
                        "explain": "Чётных исходов 3 (2, 4, 6) из 6: 3/6 = 1/2.",
                    },
                    {
                        "q": "В коробке 3 красных и 5 синих шара. Вероятность вытащить красный:",
                        "options": ["3/8", "3/5", "5/8", "1/2"],
                        "answer": 0,
                        "explain": "Красных 3 из 8: P = 3/8.",
                    },
                    {
                        "q": "Среднее чисел 2, 4, 6, 8:",
                        "options": ["4", "5", "6", "7"],
                        "answer": 1,
                        "explain": "(2 + 4 + 6 + 8) / 4 = 20 / 4 = 5.",
                    },
                    {
                        "q": "Медиана ряда 1, 3, 5, 7, 9:",
                        "options": ["3", "5", "7", "9"],
                        "answer": 1,
                        "explain": "В середине упорядоченного ряда — 5.",
                    },
                ],
            },
        ],
    },
    "ege": {
        "name": "ЕГЭ",
        "icon": "🎓",
        "subject": "Математика (профиль)",
        "lessons": [
            {
                "id": "ege-1",
                "title": "Производная",
                "cards": [
                    {
                        "title": "Что такое производная",
                        "text": "Производная показывает скорость изменения функции. Геометрический смысл — тангенс угла наклона касательной. Если производная положительна — функция возрастает, отрицательна — убывает.",
                    },
                    {
                        "title": "Таблица производных",
                        "text": "(xⁿ)′ = n·xⁿ⁻¹. (sin x)′ = cos x. (cos x)′ = −sin x. (eˣ)′ = eˣ. (ln x)′ = 1/x. (C)′ = 0.",
                    },
                    {
                        "title": "Правила дифференцирования",
                        "text": "(u + v)′ = u′ + v′. (u·v)′ = u′v + uv′. (u/v)′ = (u′v − uv′)/v².",
                    },
                ],
                "quiz": [
                    {
                        "q": "Чему равна производная x³?",
                        "options": ["3x²", "x²", "3x", "x⁴/4"],
                        "answer": 0,
                        "explain": "(xⁿ)′ = n·xⁿ⁻¹, значит (x³)′ = 3x².",
                    },
                    {
                        "q": "Производная cos x:",
                        "options": ["sin x", "−sin x", "cos x", "−cos x"],
                        "answer": 1,
                        "explain": "По таблице (cos x)′ = −sin x.",
                    },
                    {
                        "q": "Если f′(x) > 0 на промежутке, то функция:",
                        "options": ["Убывает", "Возрастает", "Постоянна", "Не определена"],
                        "answer": 1,
                        "explain": "Положительная производная = функция возрастает.",
                    },
                    {
                        "q": "Найдите производную eˣ · x",
                        "options": ["eˣ", "eˣ(x + 1)", "x·eˣ", "eˣ − x"],
                        "answer": 1,
                        "explain": "По произведению: (eˣ)′x + eˣ(x)′ = eˣx + eˣ = eˣ(x + 1).",
                    },
                ],
            },
            {
                "id": "ege-2",
                "title": "Логарифмы",
                "cards": [
                    {
                        "title": "Определение",
                        "text": "logₐ b = c означает aᶜ = b. Например, log₂ 8 = 3, потому что 2³ = 8. Логарифм определён только для b > 0, a > 0, a ≠ 1.",
                    },
                    {
                        "title": "Свойства",
                        "text": "logₐ(bc) = logₐ b + logₐ c. logₐ(b/c) = logₐ b − logₐ c. logₐ(bⁿ) = n·logₐ b. logₐ b = log_c b / log_c a.",
                    },
                    {
                        "title": "Особые значения",
                        "text": "logₐ 1 = 0. logₐ a = 1. Полезно: log₂ 8 = 3, log₃ 9 = 2, lg 100 = 2.",
                    },
                ],
                "quiz": [
                    {
                        "q": "Чему равен log₂ 16?",
                        "options": ["2", "4", "8", "16"],
                        "answer": 1,
                        "explain": "2⁴ = 16, значит log₂ 16 = 4.",
                    },
                    {
                        "q": "log₃ 27 = ?",
                        "options": ["3", "9", "27", "1/3"],
                        "answer": 0,
                        "explain": "3³ = 27, поэтому log₃ 27 = 3.",
                    },
                    {
                        "q": "Упростите: log₂ 4 + log₂ 8",
                        "options": ["log₂ 12", "5", "6", "32"],
                        "answer": 1,
                        "explain": "log₂(4·8) = log₂ 32 = 5.",
                    },
                    {
                        "q": "logₐ 1 равен:",
                        "options": ["0", "1", "a", "Не определён"],
                        "answer": 0,
                        "explain": "a⁰ = 1, поэтому logₐ 1 = 0.",
                    },
                ],
            },
            {
                "id": "ege-3",
                "title": "Тригонометрия",
                "cards": [
                    {
                        "title": "Основное тождество",
                        "text": "sin²x + cos²x = 1. Отсюда можно найти sin x через cos x и наоборот. Ещё: tg x = sin x / cos x.",
                    },
                    {
                        "title": "Формулы двойного угла",
                        "text": "sin 2x = 2·sin x·cos x. cos 2x = cos²x − sin²x = 1 − 2sin²x = 2cos²x − 1.",
                    },
                    {
                        "title": "Табличные значения",
                        "text": "sin 30° = 0,5. cos 30° = √3/2. sin 45° = cos 45° = √2/2. sin 60° = √3/2. sin 90° = 1, cos 90° = 0.",
                    },
                ],
                "quiz": [
                    {
                        "q": "Чему равно sin²x + cos²x?",
                        "options": ["0", "1", "2", "Зависит от x"],
                        "answer": 1,
                        "explain": "Основное тригонометрическое тождество: сумма равна 1.",
                    },
                    {
                        "q": "sin 30° равен:",
                        "options": ["0", "0,5", "√3/2", "1"],
                        "answer": 1,
                        "explain": "Табличное значение: sin 30° = 1/2 = 0,5.",
                    },
                    {
                        "q": "cos 2x можно записать как:",
                        "options": ["2 sin x cos x", "1 − 2sin²x", "sin²x + cos²x", "2cos x"],
                        "answer": 1,
                        "explain": "cos 2x = 1 − 2sin²x (одна из форм).",
                    },
                    {
                        "q": "Если sin x = 0,6, то cos²x равен:",
                        "options": ["0,36", "0,64", "0,8", "1,36"],
                        "answer": 1,
                        "explain": "cos²x = 1 − sin²x = 1 − 0,36 = 0,64.",
                    },
                ],
            },
            {
                "id": "ege-4",
                "title": "Стереометрия",
                "cards": [
                    {
                        "title": "Объёмы",
                        "text": "V(куб) = a³. V(прямоугольный параллелепипед) = abc. V(цилиндр) = πR²h. V(шар) = 4/3·πR³. V(конус) = 1/3·πR²h.",
                    },
                    {
                        "title": "Площади поверхностей",
                        "text": "S(сфера) = 4πR². S(боковая цилиндра) = 2πRh. S(полная куба) = 6a².",
                    },
                    {
                        "title": "Подобие тел",
                        "text": "Если все линейные размеры увеличить в k раз, площади увеличатся в k² раз, а объёмы — в k³ раз.",
                    },
                ],
                "quiz": [
                    {
                        "q": "Объём куба с ребром 3:",
                        "options": ["9", "18", "27", "81"],
                        "answer": 2,
                        "explain": "V = a³ = 3³ = 27.",
                    },
                    {
                        "q": "Объём шара радиуса 3:",
                        "options": ["9π", "36π", "12π", "27π"],
                        "answer": 1,
                        "explain": "V = 4/3·π·3³ = 4/3·π·27 = 36π.",
                    },
                    {
                        "q": "Если ребро куба увеличить в 2 раза, объём увеличится в:",
                        "options": ["2 раза", "4 раза", "6 раз", "8 раз"],
                        "answer": 3,
                        "explain": "Объём масштабируется как k³: 2³ = 8.",
                    },
                    {
                        "q": "Площадь сферы радиуса 2:",
                        "options": ["4π", "8π", "16π", "32π"],
                        "answer": 2,
                        "explain": "S = 4πR² = 4π·4 = 16π.",
                    },
                ],
            },
            {
                "id": "ege-5",
                "title": "Теория вероятностей",
                "cards": [
                    {
                        "title": "Сложение вероятностей",
                        "text": "P(A ∪ B) = P(A) + P(B) − P(A ∩ B). Для несовместных событий P(A ∪ B) = P(A) + P(B).",
                    },
                    {
                        "title": "Умножение вероятностей",
                        "text": "P(A ∩ B) = P(A)·P(B), если события независимы. Вероятность «и то, и другое» перемножается.",
                    },
                    {
                        "title": "Противоположное событие",
                        "text": "P(не A) = 1 − P(A). Часто проще посчитать вероятность того, что событие НЕ произойдёт, и вычесть из 1.",
                    },
                ],
                "quiz": [
                    {
                        "q": "Вероятность события 0,3. Вероятность противоположного:",
                        "options": ["0,3", "0,7", "1,3", "0"],
                        "answer": 1,
                        "explain": "P(не A) = 1 − 0,3 = 0,7.",
                    },
                    {
                        "q": "Два независимых события с вероятностями 0,5 и 0,4. Вероятность обоих:",
                        "options": ["0,9", "0,2", "0,1", "0,45"],
                        "answer": 1,
                        "explain": "P = 0,5 · 0,4 = 0,2.",
                    },
                    {
                        "q": "P(A) = 0,6, P(B) = 0,3, события несовместны. P(A ∪ B):",
                        "options": ["0,9", "0,18", "0,3", "0,6"],
                        "answer": 0,
                        "explain": "Для несовместных: 0,6 + 0,3 = 0,9.",
                    },
                    {
                        "q": "Монету бросают дважды. Вероятность двух орлов:",
                        "options": ["1/2", "1/4", "1/8", "3/4"],
                        "answer": 1,
                        "explain": "1/2 · 1/2 = 1/4.",
                    },
                ],
            },
        ],
    },
    "eng": {
        "name": "Английский",
        "icon": "🌍",
        "subject": "English",
        "lessons": [
            {
                "id": "eng-1",
                "title": "Present Simple vs Continuous",
                "cards": [
                    {
                        "title": "Present Simple",
                        "text": "Факты, привычки, расписание. I work every day. She goes to school. Маркеры: always, usually, often, never, every day.",
                    },
                    {
                        "title": "Present Continuous",
                        "text": "Действие прямо сейчас или временная ситуация. I am working now. She is reading. Маркеры: now, right now, at the moment, look!",
                    },
                    {
                        "title": "Глаголы-исключения",
                        "text": "Глаголы состояния (like, love, know, want, need, understand) обычно не ставят в Continuous. Говорим I like it, а не I am liking it.",
                    },
                ],
                "quiz": [
                    {
                        "q": "She ___ to school every day.",
                        "options": ["go", "goes", "is going", "going"],
                        "answer": 1,
                        "explain": "Present Simple, 3-е лицо: goes.",
                    },
                    {
                        "q": "Look! The cat ___ on the sofa.",
                        "options": ["sleeps", "sleep", "is sleeping", "slept"],
                        "answer": 2,
                        "explain": "Действие сейчас: is sleeping.",
                    },
                    {
                        "q": "I usually ___ coffee in the morning.",
                        "options": ["drink", "am drinking", "drinks", "drank"],
                        "answer": 0,
                        "explain": "usually → Present Simple: drink.",
                    },
                    {
                        "q": "He ___ English at the moment.",
                        "options": ["studies", "study", "is studying", "studied"],
                        "answer": 2,
                        "explain": "at the moment → Present Continuous: is studying.",
                    },
                ],
            },
            {
                "id": "eng-2",
                "title": "Past Simple vs Present Perfect",
                "cards": [
                    {
                        "title": "Past Simple",
                        "text": "Завершённое действие в прошлом с указанием времени. I visited London last year. She worked there in 2020. Маркеры: yesterday, last week, in 2019, ago.",
                    },
                    {
                        "title": "Present Perfect",
                        "text": "Результат важен сейчас, время не указано. I have visited London. She has worked here for 5 years. Маркеры: already, yet, ever, never, just, since, for.",
                    },
                    {
                        "title": "Главное различие",
                        "text": "Если есть точное время в прошлом (yesterday, in 2020) — Past Simple. Если результат сейчас или опыт жизни — Present Perfect. I have done my homework (результат) vs I did it yesterday (время).",
                    },
                ],
                "quiz": [
                    {
                        "q": "I ___ my homework yesterday.",
                        "options": ["have done", "did", "do", "done"],
                        "answer": 1,
                        "explain": "yesterday → Past Simple: did.",
                    },
                    {
                        "q": "She ___ never been to Paris.",
                        "options": ["has", "have", "is", "did"],
                        "answer": 0,
                        "explain": "never + опыт → Present Perfect: has never been.",
                    },
                    {
                        "q": "We ___ this film last night.",
                        "options": ["have watched", "watched", "watch", "have watch"],
                        "answer": 1,
                        "explain": "last night → Past Simple: watched.",
                    },
                    {
                        "q": "He ___ his keys. We can't get in.",
                        "options": ["lost", "has lost", "loses", "is losing"],
                        "answer": 1,
                        "explain": "Результат сейчас (не можем войти) → Present Perfect: has lost.",
                    },
                ],
            },
            {
                "id": "eng-3",
                "title": "Conditionals",
                "cards": [
                    {
                        "title": "Zero & First Conditional",
                        "text": "Type 0 (факты): If + present, present. If you heat water, it boils. Type 1 (реально в будущем): If + present, will + verb. If it rains, I will stay home.",
                    },
                    {
                        "title": "Second Conditional",
                        "text": "Type 2 (нереально сейчас): If + past simple, would + verb. If I had a million, I would travel. В условии используем were для всех лиц: If I were you...",
                    },
                    {
                        "title": "Third Conditional",
                        "text": "Type 3 (нереально в прошлом): If + past perfect, would have + V3. If I had studied, I would have passed.",
                    },
                ],
                "quiz": [
                    {
                        "q": "If it ___ tomorrow, we will cancel the trip.",
                        "options": ["rains", "will rain", "rained", "is raining"],
                        "answer": 0,
                        "explain": "First Conditional: if + present simple (rains), will + verb.",
                    },
                    {
                        "q": "If I ___ you, I would apologize.",
                        "options": ["am", "was", "were", "be"],
                        "answer": 2,
                        "explain": "Second Conditional: If I were you — классическая форма.",
                    },
                    {
                        "q": "If she had studied, she ___ the exam.",
                        "options": ["will pass", "would pass", "would have passed", "passed"],
                        "answer": 2,
                        "explain": "Third Conditional: would have + V3.",
                    },
                    {
                        "q": "If you heat ice, it ___.",
                        "options": ["melts", "will melt", "melted", "would melt"],
                        "answer": 0,
                        "explain": "Zero Conditional (факт): if + present, present.",
                    },
                ],
            },
            {
                "id": "eng-4",
                "title": "Passive Voice",
                "cards": [
                    {
                        "title": "Как образуется",
                        "text": "Формула: be (в нужном времени) + V3. Present Simple: The book is read. Past Simple: The letter was sent. Present Perfect: The work has been done.",
                    },
                    {
                        "title": "Когда использовать",
                        "text": "Когда важен результат, а не исполнитель. English is spoken in many countries. The bridge was built in 1990.",
                    },
                    {
                        "title": "Исполнитель",
                        "text": "Если исполнитель важен, добавляем by: The novel was written by Tolstoy.",
                    },
                ],
                "quiz": [
                    {
                        "q": "The letters ___ yesterday.",
                        "options": ["sent", "were sent", "was sent", "are sent"],
                        "answer": 1,
                        "explain": "Past Simple passive, множественное число: were sent.",
                    },
                    {
                        "q": "English ___ all over the world.",
                        "options": ["speaks", "is spoken", "was spoken", "speaking"],
                        "answer": 1,
                        "explain": "Present Simple passive: is spoken.",
                    },
                    {
                        "q": "The work ___ already ___.",
                        "options": ["has / done", "has / been done", "is / done", "was / do"],
                        "answer": 1,
                        "explain": "Present Perfect passive: has been done.",
                    },
                    {
                        "q": "«Война и мир» была написана Толстым. — Это:",
                        "options": ["Активный залог", "Пассивный залог", "Present Perfect", "Conditional"],
                        "answer": 1,
                        "explain": "Действие над объектом: была написана — пассив.",
                    },
                ],
            },
            {
                "id": "eng-5",
                "title": "Phrasal Verbs",
                "cards": [
                    {
                        "title": "Топ-10 для экзамена",
                        "text": "give up — сдаваться; look after — заботиться; put off — откладывать; take after — быть похожим; break down — сломаться; find out — узнать; turn up — появиться; run out of — закончиться; get along with — ладить; look forward to — ждать с нетерпением.",
                    },
                    {
                        "title": "Как запоминать",
                        "text": "Не учите списком. Учите в предложениях: I gave up smoking. She looks after her sister. The meeting was put off. Так фразовые глаголы закрепляются в контексте.",
                    },
                    {
                        "title": "Частая ошибка",
                        "text": "У фразовых глаголов значение не складывается из частей: look = смотреть, look after = заботиться. Переводите целиком.",
                    },
                ],
                "quiz": [
                    {
                        "q": "I need to ___ what happened.",
                        "options": ["find out", "find", "look out", "turn up"],
                        "answer": 0,
                        "explain": "find out = узнать.",
                    },
                    {
                        "q": "Don't ___ — you can do it!",
                        "options": ["give up", "give", "give out", "give in"],
                        "answer": 0,
                        "explain": "give up = сдаваться.",
                    },
                    {
                        "q": "We ___ milk. Can you buy some?",
                        "options": ["ran out of", "ran out", "run into", "ran after"],
                        "answer": 0,
                        "explain": "run out of = закончиться (что-то).",
                    },
                    {
                        "q": "She ___ her mother — same eyes and smile.",
                        "options": ["takes after", "takes", "looks after", "takes off"],
                        "answer": 0,
                        "explain": "take after = быть похожим на кого-то.",
                    },
                ],
            },
        ],
    },
}

# Free trial: how many lessons are available without a subscription
FREE_LESSONS = 1

PLANS = {
    "week": {"stars": 49, "days": 7, "label": "Неделя", "note": "Попробовать · 7 дн."},
    "month": {"stars": 149, "days": 30, "label": "Месяц", "note": "Выгоднее на 24% · 30 дн."},
    "quarter": {"stars": 299, "days": 90, "label": "3 месяца", "note": "Максимум выгоды · −33%"},
}

# Programming courses are merged in as additional directions.
try:
    from content_prog import PROG_DIRECTIONS

    DIRECTIONS.update(PROG_DIRECTIONS)
except Exception:  # pragma: no cover - optional module
    pass


def _merge_lessons(key: str, extra: list):
    """Append lessons without duplicating ids."""
    if not extra:
        return
    base = DIRECTIONS.get(key, {}).get("lessons")
    if base is None:
        return
    seen = {l["id"] for l in base}
    for lesson in extra:
        if lesson.get("id") not in seen:
            base.append(lesson)
            seen.add(lesson["id"])


def _load_extra():
    import importlib

    # Exam directions: extend the built-in lessons.
    for module_name, var_name, key in [
        ("content_oge", "OGE_LESSONS", "oge"),
        ("content_ege", "EGE_LESSONS", "ege"),
        ("content_eng", "ENG_LESSONS", "eng"),
    ]:
        try:
            mod = importlib.import_module(module_name)
            _merge_lessons(key, getattr(mod, var_name))
        except Exception:
            pass

    # Programming: use the generated course if present.
    for module_name, var_name, key in [
        ("content_python", "PYTHON_LESSONS", "python"),
        ("content_rust", "RUST_LESSONS", "rust"),
        ("content_cpp", "CPP_LESSONS", "cpp"),
    ]:
        try:
            mod = importlib.import_module(module_name)
            lessons = getattr(mod, var_name)
            if lessons and key in DIRECTIONS:
                DIRECTIONS[key]["lessons"] = lessons
        except Exception:
            pass


_load_extra()


def get_lesson(direction: str, lesson_index: int) -> dict | None:
    d = DIRECTIONS.get(direction)
    if not d:
        return None
    lessons = d["lessons"]
    if 0 <= lesson_index < len(lessons):
        return lessons[lesson_index]
    return None


def total_lessons(direction: str) -> int:
    d = DIRECTIONS.get(direction)
    return len(d["lessons"]) if d else 0
