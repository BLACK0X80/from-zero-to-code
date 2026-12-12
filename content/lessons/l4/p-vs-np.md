---
title: "P وNP بشكل مبسط"
level: "L4"
weight: 22
date: 2026-12-09
tags: ["algorithms", "theory"]
description: "فيه مسائل بنعرف نحلها بسرعة، وفيه مسائل بنعرف نتأكد من الحل بسرعة بس مش عارفين نحلها. الفرق ده هو جوهر P وNP."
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
