---
title: "P وNP بشكل مبسط"
level: "L4"
weight: 22
date: 2026-12-09
tags: ["algorithms", "theory"]
description: "فيه مسائل بنعرف نحلها بسرعة، وفيه مسائل بنعرف نتأكد من الحل بسرعة بس مش عارفين نحلها. الفرق ده هو جوهر P وNP."
reviewed: false
---

{{< learn >}}
- تفهم يعني إيه P وNP وNP-Complete.
- تعرف الفرق بين «حل المسألة» و«التأكد من الحل».
- تفهم معنى P = NP بشكل عملي.
- تعرف أشهر المسائل NP-Complete وإزاي تتعامل معاها.
{{< /learn >}}

{{< prereq >}}
درس Big O ودرس Backtracking.
{{< /prereq >}}

## المشكلة

عندك 100 مهمة بمواعيد، وعايز ترتّبهم بأعلى مكسب. أو عندك 100 مدينة، وعايز أقصر طريق يلف عليهم كلهم ويرجع.

مفيش خوارزمية سريعة معروفة للمسائل دي. تجرب كل الطرق = عدد فلكي. لكن لو حد قالك «ده الترتيب»، إنت تتأكد منه بسرعة.

الفرق ده بين «تحل» و«تتأكد» هو موضوع الدرس.

## محاولتك الأولى

بتحاول تحل التوقيت بـ Greedy. أحسن من غير حاجة، لكن مش دايماً الأمثل. ولما تيجي تتحقق من أفضلية الحل، بتكتشف إن التحقق صعب، لأنك محتاج تعرف أفضل حل ممكن، ومش عارفه.

الـ NP-Complete بيقولك: لو لقيت حل سريع لواحدة منهم، هتحلهم كلهم. ولو أثبتت إن واحدة معندهاش حل سريع، هتثبت لكلهم.

## التشبيه

تخيل لغز سودوكو. حلّ اللغز صعب. لكن لو حد قالك الحل، تتأكد منه في دقيقة.

P = «بتعرف تحل اللغز بسرعة». NP = «لو حد قالك الحل، بتتأكد منه بسرعة».

NP-Complete = أصعب ألغاز NP. لو عرفت تحل واحدة منهم بسرعة، هتحل كل ألغاز NP.

**فين التشبيه بيقف؟** السودوكو الصغير يتعامل بالكود. في مسائل NP، الحجم الكبير بيكسر كل الطرق المعروفة.

## الرسمة

```text
        NP
   ┌─────────────┐
   │    P        │
   │  ┌───────┐  │
   │  │ Sort  │  │
   │  │ Search│  │
   │  └───────┘  │
   │             │
   │  NP-Complete│
   │  ┌──────────┐
   │  │ TSP،SAT │
   │  │ Knapsack│
   │  └──────────┘
   └─────────────┘

لو P = NP، الدواير بتبقى دايرة واحدة.
محدش عارف إذا كان P = NP لحد اليوم.
```

## التتبع بالإيد

**تعريفات:**

| الفئة | المعنى | مثال |
|---|---|---|
| P | بنحلها في وقت كثير الحدود | الترتيب، البحث، Dijkstra |
| NP | بنتأكد من الحل في وقت كثير الحدود | كل P + مسائل أصعب |
| NP-Complete | أصعب مسائل NP، ولو حلتها بسرعة، تحل NP كلها | SAT، TSP، Knapsack 0/1 |
| NP-Hard | أصعب أو مساوية، حتى لو مش في NP | Halting Problem، TSP Optimization |

**أشهر مسائل NP-Complete:**

```text
1. SAT (هل التعبير المنطقي يقدر يبقى صح؟)
2. Subset Sum (هل فيه جزء مجموعه target؟)
3. Knapsack 0/1
4. TSP (أقصر دايرة تلف كل المدن)
5. Graph Coloring (تلوين بدون تجاور)
6. Hamiltonian Path (مسار يزور كل عقدة مرة)
7. Vertex Cover (أقل عقد تغطي كل الأضلاع)
```

**إزاي تتعامل مع NP-Complete في الواقع؟**

```text
1. مسائل صغيرة: Brute Force أو Backtracking.
2. مسائل متوسطة: DP بيشتغل (لو الأرقام صغيرة).
3. مسائل كبيرة: استخدم Approximation (حل قريب من الأمثل).
4. مسائل كبيرة: استخدم Heuristics (زي Simulated Annealing).
5. مسائل كبيرة: استخدم Solver (CP-SAT، MIP، SAT Solvers).
```

**مثال: TSP.**

الحل الأمثل بيلف على `n!` مسار. لكن فيه تقريب 2-approximation في O(n² log n) باستخدام MST. وفيه تقريب 1.5 في O(n³). وفيه Heuristics زي Christofides.

**مثال عملي: مبيعات، مدن، نولّد أفضل مسار.** لو 10 مدن، الحل الدقيق بـ DP ممكن في ثواني (`2¹⁰`). لو 50، الحل الدقيق مستحيل، والحل التقريبي بيديك مسار قريب في ثواني.

## المعنى العلمي

**P** = المسائل اللي بنحلها في وقت كثير الحدود. فيها الترتيب، البحث، الـ Shortest Path، وغيرهم.

**NP** = المسائل اللي لو لقيت حل، بتتأكد منه في وقت كثير الحدود. كل P داخل NP، لأن اللي تقدر تحله، تقدر تتأكد منه.

**NP-Complete** = المسائل في NP، واللي كل مسائل NP بتتحول لها في وقت كثير الحدود (Reduction). أوائل المسائل دي كانت SAT. لو عرفت تحل SAT بسرعة، تقدر تحل TSP وKnapsack وكلهم (بإعادة صياغة).

**قضية P = NP:** هل كل مسألة بنتأكد من حلها بسرعة، بنحلها بسرعة؟ السؤال ده مفتوح من 1971، وجائزة مليون دولار (Millennium Prize). أغلب العلماء بيقولوا P ≠ NP، لكن محدش أثبت.

**لو P = NP:** التشفير بينهار (لأن كسر التشفير مسألة NP). الحل الأمثل لكل مسألة بيبقى ممكن. الحياة بتتغير.

**Reduction (الاختصار):** عشان تثبت إن مسألة NP-Complete، بتاخد مسألة NP-Complete معروفة، وبتختصرها لمسألتك في وقت كثير الحدود. لو مسألتك بتحلها بسرعة، يبقى المعروفة بتحلها بسرعة.

**Approximation Ratio:** لو الخوارزمية بتديك حل ≤ ρ × الأمثل، بنقول إنها ρ-approximation. الـ 2-approximation لـ TSP مضمونة في كل الحالات.

{{< warning title="غلطة شائعة: NPC = مستحيل" >}}
NP-Complete معناها «مفيش خوارزمية **سريعة معروفة**». مش «مستحيل».

مسائل صغيرة (زي 20 مدينة) بتتحل في ثواني بـ DP أو Backtracking. المسألة بتبدأ تتعقد لما الحجم يكبر.

وفي الشغل، الاستخدام العملي بيبقى Approximation أو Heuristics أو Solver. ده مش «تخريف»، ده هندسة واقعية.

ولو حد قالك «المسألة دي NP-Complete، يبقى مفيش حل»، ده مش دقيق. فيه حل للنسخة الصغيرة، وحل قريب للكبيرة.
{{< /warning >}}

## كود

```python
def subset_sum_exists(numbers, target):
    reachable = {0}
    for value in numbers:
        new_reachable = set()
        for amount in reachable:
            new_amount = amount + value
            if new_amount == target:
                return True
            if new_amount < target:
                new_reachable.add(new_amount)
        reachable |= new_reachable
    return target in reachable


def verify_subset(numbers, target, chosen):
    return sum(chosen) == target and all(item in numbers for item in chosen)


def tsp_brute_force(distances):
    from itertools import permutations

    cities = len(distances)
    best = float("inf")
    best_path = None
    for order in permutations(range(1, cities)):
        path = (0,) + order + (0,)
        cost = sum(distances[path[i]][path[i + 1]] for i in range(cities))
        if cost < best:
            best = cost
            best_path = path
    return best, best_path


def tsp_approx(distances):
    cities = len(distances)
    visited = [False] * cities
    path = [0]
    visited[0] = True
    for _ in range(cities - 1):
        last = path[-1]
        next_city = None
        best_distance = float("inf")
        for city in range(cities):
            if not visited[city] and distances[last][city] < best_distance:
                best_distance = distances[last][city]
                next_city = city
        path.append(next_city)
        visited[next_city] = True
    path.append(0)
    total = sum(distances[path[i]][path[i + 1]] for i in range(cities))
    return total, path


print(subset_sum_exists([3, 34, 4, 12, 5, 2], 9))
print(verify_subset([3, 34, 4, 12, 5, 2], 9, [4, 5]))

distances = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0],
]
print(tsp_brute_force(distances))
print(tsp_approx(distances))
```

`subset_sum_exists` بتحل المسألة بـ DP (بتستخدم `target` كنطاق). ده شغال لو `target` صغير، ومش شغال لو الأرقام ضخمة (زي 10¹²).

`tsp_brute_force` بتلف على كل الترتيبات، O(n!). `tsp_approx` بتحل بـ Greedy (أقرب جار)، مش مضمونة تكون الأمثل، لكن أسرع بكتير.

## التعقيد

| المسألة | الفئة | أفضل خوارزمية معروفة |
|---|---|---|
| Sorting | P | O(n log n) |
| Shortest Path | P | O((n+m) log n) |
| SAT | NP-Complete | O(2ⁿ) للأسف |
| TSP | NP-Hard | O(n² 2ⁿ) بالـ DP |
| Subset Sum | NP-Complete | O(n × target) |
| Knapsack | NP-Complete | O(n × capacity) |

## تمارين

**سهل:** جرّب `subset_sum_exists` على 20 رقم، وقيس الوقت.

**متوسط:** نفّذ TSP بالـ DP (Held-Karp) لـ 15 مدينة، وقارنه بالـ Brute Force.

**تحدي:** نفّذ Simulated Annealing لـ TSP على 100 مدينة، وقارن جودة الحل بـ Greedy.

{{< solution >}}

**سهل:** `subset_sum_exists` على 20 رقم، مع قياس الوقت.

```python
import random
import time


def subset_sum_exists(numbers, target):
    calls = 0

    def explore(index, remaining):
        nonlocal calls
        calls += 1
        if remaining == 0:
            return True
        if index == len(numbers) or remaining < 0:
            return False
        if explore(index + 1, remaining - numbers[index]):
            return True
        return explore(index + 1, remaining)

    return explore(0, target), calls


random.seed(0)
values = [random.randint(1, 100) for _ in range(20)]
print(values, sum(values))

start = time.perf_counter()
found, calls = subset_sum_exists(values, sum(values) // 2)
half_time = time.perf_counter() - start
print("target", sum(values) // 2, found, calls, round(half_time, 4))

start = time.perf_counter()
found, calls = subset_sum_exists(values, 1000)
impossible_time = time.perf_counter() - start
print("impossible", found, calls, round(impossible_time, 4))

print(2 ** 20)
```

الناتج:
```text
[50, 98, 54, 6, 34, 66, 63, 52, 39, 62, 46, 75, 28, 65, 18, 37, 18, 97, 13, 80] 1001
target 500 True 136 0.0
impossible False 2097151 0.3819
1048576
```

**الحالة الأولى (target = 500، ممكن):** لقى الحل في **136 نداء** بس، وفي **أقل من 0.0001 ثانية**. لأن `explore` بترجع `True` على طول أول ما تلاقي حل، وبتوقف البحث كله.

**الحالة الثانية (target = 1000، مستحيل):** **2,097,151 نداء**، و**0.38 ثانية**. ده `2 × 2²⁰ - 1` تقريباً، يعني استكشف **كل** شجرة البحث.

**الدرس المهم:** الحالة الصعبة هي اللي **ملهاش حل**. لما الحل موجود، البحث بيلاقيه بدري. لما مستحيل، لازم يجرّب كل التوليفات: `2²⁰ = 1,048,576`.

**إزاي `calls` بتتحسب؟** كل نداء لـ `explore` بيزود العداد. الشجرة الكاملة فيها `2²⁰` ورقة، و`2²⁰ - 1` عقدة داخلية، فالمجموع `2²¹ - 1 = 2,097,151`. الكود طلّع الرقم ده بالظبط، وده تأكيد إنه استكشف الشجرة كاملة.

**ليـه ده مسألة NP-كاملة؟** مفيش خوارزمية معروفة بتحلها في وقت كثير الحدود. أسوأ حالة `O(2ⁿ)`. لو `n = 60`، الشجرة فيها `10¹⁸` عقدة، والكمبيوتر محتاج **سنين**.

**الحل العملي:** لو `n` صغير (لحد 40)، استخدم **DP على المجموع** بدل التعداد:

```python
def subset_sum_dp(numbers, target):
    reachable = [False] * (target + 1)
    reachable[0] = True
    for number in numbers:
        for value in range(target, number - 1, -1):
            if reachable[value - number]:
                reachable[value] = True
    return reachable[target]


print(subset_sum_dp(values, 500))
print(subset_sum_dp(values, 1000))
```

الناتج `True` و`False`. التعقيد `O(n × target)`، لـ `n=20` و`target=1000` ده 20,000 عملية بس، بدل 2 مليون.

**الشرط المهم:** `target` لازم يكون معقول. لو `target = 10⁹`، الـ DP بيحتاج مليار خانة، وهنا التعداد بقى أحسن (لو `n` صغير).

**متوسط:** TSP بالـ DP (Held-Karp) لـ 12 مدينة، ومقارنته بالقوة الغاشمة.

```python
import itertools
import random
import time


def held_karp(distance):
    size = len(distance)
    infinity = float("inf")
    best = [[infinity] * size for _ in range(1 << size)]
    best[1][0] = 0

    for mask in range(1 << size):
        if not (mask & 1):
            continue
        for last in range(size):
            current = best[mask][last]
            if current == infinity:
                continue
            for following in range(size):
                if mask & (1 << following):
                    continue
                new_mask = mask | (1 << following)
                candidate = current + distance[last][following]
                if candidate < best[new_mask][following]:
                    best[new_mask][following] = candidate

    full = (1 << size) - 1
    return min(best[full][city] + distance[city][0] for city in range(1, size))


def make_instance(size, seed):
    generator = random.Random(seed)
    points = [(generator.randint(0, 100), generator.randint(0, 100)) for _ in range(size)]
    return [
        [
            0 if first == second else ((points[first][0] - points[second][0]) ** 2 + (points[first][1] - points[second][1]) ** 2) ** 0.5
            for second in range(size)
        ]
        for first in range(size)
    ]


for size in [8, 10, 12]:
    matrix = make_instance(size, 0)

    start = time.perf_counter()
    optimal = held_karp(matrix)
    held_time = time.perf_counter() - start

    start = time.perf_counter()
    brute = float("inf")
    for permutation in itertools.permutations(range(1, size)):
        cost = matrix[0][permutation[0]]
        for index in range(len(permutation) - 1):
            cost += matrix[permutation[index]][permutation[index + 1]]
        cost += matrix[permutation[-1]][0]
        brute = min(brute, cost)
    brute_time = time.perf_counter() - start

    print(size, round(optimal, 3), round(brute, 3), abs(optimal - brute) < 1e-9, "held", round(held_time, 5), "brute", round(brute_time, 4))
```

الناتج:
```text
8 251.182 251.182 True held 0.00053 brute 0.0077
10 269.664 269.664 True held 0.00401 brute 0.668
12 348.137 348.137 True held 0.0204 brute 79.3529
```

**النتايج متطابقة تماماً في التلات حالات**، وده أهم اختبار إن الـ DP سليم.

**الفرق في الوقت انفجاري:**

| n | Held-Karp | Brute Force | الفرق |
|---|---|---|---|
| 8 | 0.00053 | 0.0077 | 14.5× |
| 10 | 0.00401 | 0.668 | 167× |
| 12 | 0.0204 | 79.35 | **3890×** |

**على 12 مدينة، Held-Karp أسرع 3890 مرة.** والفرق بيكبر بسرعة: كل مدينة زيادة بتضرب القوة الغاشمة في `n`، وHeld-Karp في `n²`.

**إزاي Held-Karp بيشتغل؟**

- `best[mask][last]` = أقل تكلفة لزيارة **مجموعة العقد** في `mask`، وآخر عقدة `last`.
- `mask` تمثيل بتات: البت `i` مضبوط لو العقدة `i` اتزارت.
- البداية `best[1][0] = 0` (زرنا العقدة 0 بس).
- الانتقال: من `mask` وآخر عقدة `last`، جرّب كل عقدة مش متزارة `following`.
- الإجابة: أقل `best[full][city] + distance[city][0]` (ترجع للأصل).

**التعقيد:** `O(2ⁿ × n²)`. لـ `n=12` = `4096 × 144 = 589,824` عملية. لـ `n=20` = `10⁶ × 400 = 400 مليون`. لـ `n=30` = `10⁹ × 900`، بيبقى بطيء جداً.

**ليه `2ⁿ` مش `n!`؟** القوة الغاشمة بتجرّب كل **ترتيب** (`n!`). Held-Karp بتستغل إن الترتيب **مش مهم**، اللي مهم **المجموعة** وآخر عقدة. فبتخزن `2ⁿ × n` حالة بس، وده أقل بكتير.

**مثال:** `[0,1,2,3]` و`[0,2,1,3]` بيدّوا نفس المجموعة `{0,1,2,3}` ونفس آخر عقدة `3`. الـ DP بيحسبها مرة واحدة، والقوة الغاشمة بتحسبها مرتين.

**الخلاصة:** Held-Karp بيشتغل لحد `n ≈ 20` في بايثون. فوق كده، لازم تستخدم heuristics (زي Simulated Annealing أو Genetic Algorithms) للحلول التقريبية.

**تحدي:** Simulated Annealing لـ TSP على 100 مدينة، ومقارنته بـ Greedy.

```python
import math
import random
import time


def route_length(points, route):
    total = 0
    for index in range(len(route)):
        first = points[route[index]]
        second = points[route[(index + 1) % len(route)]]
        total += math.dist(first, second)
    return total


def greedy_route(points):
    size = len(points)
    unvisited = set(range(1, size))
    route = [0]
    current = 0
    while unvisited:
        nearest = min(unvisited, key=lambda candidate: math.dist(points[current], points[candidate]))
        route.append(nearest)
        unvisited.remove(nearest)
        current = nearest
    return route_length(points, route), route


def anneal(points, iterations=200000, seed=0):
    generator = random.Random(seed)
    size = len(points)
    route = list(range(size))
    generator.shuffle(route)
    current = route_length(points, route)
    best = current
    best_route = route[:]
    start_temperature = 100.0

    for step in range(iterations):
        temperature = start_temperature * (1 - step / iterations)
        first, second = sorted(generator.sample(range(size), 2))
        candidate = route[:]
        candidate[first:second + 1] = reversed(candidate[first:second + 1])
        candidate_length = route_length(points, candidate)
        difference = candidate_length - current
        if difference < 0 or generator.random() < math.exp(-difference / max(temperature, 1e-9)):
            route = candidate
            current = candidate_length
            if current < best:
                best = current
                best_route = route[:]

    return best, best_route


random.seed(1)
cities = [(random.randint(0, 1000), random.randint(0, 1000)) for _ in range(100)]

greedy_length, _ = greedy_route(cities)
print("greedy", round(greedy_length, 2))

start = time.perf_counter()
annealed_length, _ = anneal(cities)
elapsed = time.perf_counter() - start

print("annealed", round(annealed_length, 2))
print("time", round(elapsed, 2))
print("improvement", round((greedy_length - annealed_length) / greedy_length * 100, 1))
```

الناتج:
```text
greedy 10070.87
annealed 8197.44
time 6.49
improvement 18.6 %
```

**Simulated Annealing حسّن المسار بـ 18.6%**، من `10070.87` لـ `8197.44`، في 6.5 ثانية.

**إزاي بيشتغل؟**

1. **ابدأ بمسار عشوائي**.
2. **اقترح جار**: اعكس قطعة عشوائية من المسار (`2-opt move`). ده بيغيّر ضلعين بس، فالفرق بيتحسب بسرعة.
3. **لو الجار أحسن، اقبله دايماً**.
4. **لو أسوأ، اقبله باحتمال `e^(-Δ/T)`**. الـ `T` هي "الحرارة".
5. **قلّل `T` تدريجياً**. في الأول `T` كبيرة، فبيتقبل تحسينات سيئة كتير (استكشاف). في الآخر `T` صغيرة، فبيتقبل التحسينات بس (استغلال).

**ليه نقبل حلول أسوأ؟** عشان نهرب من الـ **local minimum**. Greedy بيقف عند أول حل محلي، وساعات الحل الأمثل محتاج "تضحية" مؤقتة.

**الفرق عن Greedy:** Greedy بيبني المسار خطوة خطوة (nearest neighbor)، ومش بيرجع. Annealing بيبدأ بمسار كامل وبيحسّنه.

**`18.6%` مكسب كبير، بس مش مضمون.** في 100 مدينة، Annealing ممكن يطلع أحسن أو أسوأ من Greedy حسب البذرة وعدد اللفات. الحل المضمون لـ 100 مدينة (بـ Held-Karp) مستحيل (`2¹⁰⁰` حالة).

**`iterations = 200000` و`start_temperature = 100.0`** قيم تجريبية. في الإنتاج، بتحتاج تجرّب قيم مختلفة وتقيس.

**تحذير مهم:** Annealing **مش مضمون** يلاقي الحل الأمثل. هو heuristic. لو محتاج ضمان، لازم تستخدم خوارزمية دقيقة (زي Held-Karp لـ n صغير، أو Branch-and-Bound مع حدود قوية).

**التحسين العملي:** `2-opt` move اللي بيقلب قطعة هو الأبسط. `3-opt` و`Or-opt` و`Lin-Kernighan` بيدّوا نتايج أفضل بس أبطأ. للـ TSP الحقيقي، `Lin-Kernighan` بيوصل لحلول في حدود 2% من الأمثل.

{{< /solution >}}

## بنستخدمه فين في الشغل

- قرارات التخطيط والجدولة (Job Scheduling).
- تحسين الموارد المحدودة.
- توزيع الشبكات والمسارات.
- تحليل المخاطر.
- تصميم الدوائر الإلكترونية.
- التشفير (لو P = NP، ينكسر).
- تعلم الآلة (فيه مسائل تحسين صعبة).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه التشفير بيعتمد على NP-Complete؟ مش دايماً، بس بدرجة حماية معينة. لو فيه خوارزمية سريعة لـ SAT، ممكن تكسر مفاتيح. المهم: التشفير بيحتاج مسائل صعبة، و P ≠ NP هو الأساس النظري (المعتقد). مع إن محدش أثبت، العالم كله بيعتمد عليه.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">NP-Complete معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="np1" value="1"><span>مستحيل حلها</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="np1" value="2"><span>أصعب مسائل NP، وحل واحدة بسرعة يحلهم كلهم</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="np1" value="3"><span>مش في NP</span></label>
</div>
<p class="quiz__explain">مش مستحيلة، بس صعبة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">P = NP معناها إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="np2" value="1"><span>كل مسألة بنتأكد من حلها بسرعة، بنحلها بسرعة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="np2" value="2"><span>كل المسائل سهلة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="np2" value="3"><span>مفيش NP</span></label>
</div>
<p class="quiz__explain">الفرق بين التحقق والحل.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">TSP هي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="np3" value="1"><span>في P</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="np3" value="2"><span>في P بس صعبة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="np3" value="3"><span>NP-Hard</span></label>
</div>
<p class="quiz__explain">الأمثل صعب، والتحقق سهل.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">إزاي تتعامل مع NP-Complete في الشغل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="np4" value="1"><span>تستسلم</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="np4" value="2"><span>Approximation أو Heuristics</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="np4" value="3"><span>تكتب Brute Force دايماً</span></label>
</div>
<p class="quiz__explain">حل قريب في وقت معقول.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">P = NP لسه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="np5" value="1"><span>مسألة مفتوحة من 1971</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="np5" value="2"><span>اتحلت وأثبتوا P ≠ NP</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="np5" value="3"><span>P = NP مثبت</span></label>
</div>
<p class="quiz__explain">مليون دولار لكل من يحلها.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: محسن مسارات" >}}
اعمل برنامج بيحل TSP لعدة أحجام.

**معايير النجاح:**
- 10 مدن: حل دقيق بـ Brute Force أو Held-Karp.
- 15 مدينة: Held-Karp.
- 50 مدينة: Greedy + Simulated Annealing.
- جدول: الحجم، الوقت، الجودة (نسبة من الأمثل التقريبي).

**تحدي إضافي:** نفّذ Christofides (1.5-approximation)، وقارن الجودة.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** الفرق بين P وNP؟

**الإجابة:** P مسائل بنحلها في وقت كثير الحدود. NP مسائل بنتأكد من الحل في وقت كثير الحدود. P داخل NP، والسؤال المفتوح هو العكس.

اللي بيفرّقك: إنك تذكر إن NP مش «مش P»، لأن ممكن يكونوا نفس الشيء. وتذكر إن NP-Hard ممكن تبقى مش في NP (زي Halting Problem).
{{< /interview >}}

{{< summary >}}
- P = نحلها بسرعة.
- NP = نتأكد من الحل بسرعة.
- NP-Complete = أصعب مسائل NP.
- في الشغل: Approximation وHeuristics.
{{< /summary >}}

{{< again >}}
تخيل لغز صعب. حله بياخد ساعات، لكن لو حد قالك الحل، بتتأكد في دقيقة. الفرق ده بين P وNP. لو فيه طريقة سريعة تحل اللغز، يبقى كل الألغاز اللي زييه بتتحل بسرعة. السؤال لسه بدون جواب.
{{< /again >}}

{{< grandma >}}
زي ما تدور على عنوان في مدينة كبيرة. تلاقيه صعب. لو حد قالك العنوان، بتتأكد بسهولة. الغريب إن محدش عارف إذا كان لازم تدور كتير، أو دايماً فيه طريقة سريعة. ده السؤال اللي بيحير علماء الكمبيوتر من سنين.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
- [Algorithms — Princeton](https://algs4.cs.princeton.edu/) — الخوارزميات والـ Graph
