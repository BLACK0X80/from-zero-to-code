---
title: "Dynamic Programming: بعدين"
level: "L4"
weight: 13
date: 2026-05-13
tags: ["algorithms", "dp"]
description: "لما المسألة تبقى على نصين أو جدول، الـ state بيبقى بعدين. Edit Distance وLCS وKnapsack كلهم نفس الشكل."
---

{{< learn >}}
- تحدد الـ state ثنائي الأبعاد.
- تكتب جدول DP وتملاه صح.
- تحل Edit Distance وLCS و0/1 Knapsack.
- تحسّن المساحة لصف واحد.
{{< /learn >}}

{{< prereq >}}
درس DP بعد واحد.
{{< /prereq >}}

## المشكلة

عندك نصين، وعايز تعرف أقل عدد تعديلات (حذف، إضافة، استبدال) تحوّل الأول للتاني.

أو عندك شنطة بسعة معينة، ومواد بأوزان وقيم، وعايز أعلى قيمة من غير ما تعدّي السعة.

الاتنين ليهم نفس الشكل: **قرارين لكل عنصر** (آخده أو أسيبه)، والـ state محتاج بُعدين.

## محاولتك الأولى

بتجرب كل التوليفات بـ backtracking. مع 30 مادة، `2³⁰` = مليار احتمال. مش عملي.

الـ DP بتحفظ نتيجة كل (عنصر، سعة) مرة واحدة، فبتوصل لـ O(n × capacity).

## التشبيه

تخيل جدول كبير: صفوف المواد، وأعمدة السعات. كل خانة بتقولك «أحسن قيمة لو عندي أول i مادة وسعة j».

بتملا الجدول من فوق لتحت، وكل خانة بتعتمد على خانة فوقها أو على شمالها. مفيش حساب مكرر.

**فين التشبيه بيقف؟** الجدول بياخد مساحة. في المسائل الكبيرة، ممكن تحتاج صف واحد بس، لأن كل صف بيعتمد على اللي قبله.

## الرسمة

```text
Edit Distance: "cat" → "cut"

      ""  c   u   t
""     0  1   2   3
c      1  0   1   2
a      2  1   1   2
t      3  2   2   1

القراية: dp[i][j] = أقل تعديلات لتحويل أول i حرف من الأول
لأول j حرف من التاني.

dp[3][3] = 1 (استبدال a بـ u)
```

## التتبع بالإيد

**Edit Distance:**

```text
dp[i][j] = أقل تكلفة لتحويل s1[0..i) لـ s2[0..j)

لو s1[i-1] == s2[j-1]:
    dp[i][j] = dp[i-1][j-1]        (مفيش تكلفة)
غير كده:
    dp[i][j] = 1 + min(
        dp[i-1][j],      حذف حرف من s1
        dp[i][j-1],      إضافة حرف لـ s1
        dp[i-1][j-1]     استبدال
    )

الحالة الأساسية:
dp[0][j] = j   (تحويل فراغ لـ j حرف = j إضافة)
dp[i][0] = i   (تحويل i حرف لفراغ = i حذف)
```

**تتبع "cat" → "cut":**

| i | j | s1 | s2 | القرار | dp |
|---|---|---|---|---|---|
| 1 | 1 | c | c | نفس الحرف | 0 |
| 2 | 2 | a | u | مختلف | 1 + min(1,1,0) = 1 |
| 3 | 3 | t | t | نفس الحرف | 1 |

**LCS (أطول تتابع مشترك):**

```text
لو s1[i-1] == s2[j-1]:
    dp[i][j] = dp[i-1][j-1] + 1
غير كده:
    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
```

مثال "ABCBDAB" و"BDCABA" → LCS = 4 ("BCBA" أو "BDAB").

**0/1 Knapsack:**

```text
dp[i][w] = أعلى قيمة بأول i مادة وسعة w

لو weight[i-1] > w:
    dp[i][w] = dp[i-1][w]              (مش ينفع تاخده)
غير كده:
    dp[i][w] = max(
        dp[i-1][w],                    ماتخدوش
        dp[i-1][w - weight[i-1]] + value[i-1]   خده
    )
```

**مثال:** سعة 5، مواد [(2,3), (3,4), (4,5)].

| i | w=0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (2,3) | 0 | 0 | 3 | 3 | 3 | 3 |
| 2 (3,4) | 0 | 0 | 3 | 4 | 4 | 7 |
| 3 (4,5) | 0 | 0 | 3 | 4 | 5 | 7 |

النتيجة `dp[3][5] = 7` (المادة الأولى والتانية).

## المعنى العلمي

الـ DP ثنائي الأبعاد بيظهر لما الـ state محتاج معلومتين مع بعض: موقع في نصين، أو عنصر وسعة، أو صف وعمود.

**الأنماط المشهورة:**

| المسألة | الصفوف | الأعمدة | الـ transition |
|---|---|---|---|
| Edit Distance | حروف s1 | حروف s2 | min من 3 |
| LCS | حروف s1 | حروف s2 | max من 2 |
| Knapsack | المواد | السعة | max من 2 |
| LCS (طول) | index | index | نفس فكرة LCS |
| Matrix Chain | نطاق البداية | نطاق النهاية | min على نقطة تقسيم |
| Grid Paths | صف | عمود | مجموع من فوق وشمال |

**تحسين المساحة:** في أغلب مسائل الجدول، `dp[i][j]` بيعتمد على الصف اللي فات (`i-1`) وعلى نفس الصف (`j-1`). فمش محتاج الجدول كله، صفين كفاية. وفي بعض الحالات، صف واحد مع متغير مساعد.

**استخراج الحل نفسه:** الجدول بيدي القيمة، لكن لو عايز تعرف التعديلات أو المواد المختارة، بتعمل backtracking على الجدول من الآخر للأول. ده اسمه Traceback، وبيستخدم في كل مكان.

{{< warning title="غلطة شائعة: تحسين المساحة بيقلب الـ transition" >}}
لما تحسّن من جدول `n×m` لصف واحد، لازم تخد بالك من إن `dp[j-1]` (الشمال) بقى من الصف الجديد، و`dp[j]` (فوق) لسه من الصف القديم.

لو بدلت الاتنين بالعكس، النتيجة هتطلع غلط من غير أي error. اختبر دايمًا على مثال صغير قبل التحسين.

وفي Knapsack بـ صف واحد، لازم تلف على السعة من **الكبير للصغير**. لو لفيت من الصغير للكبير، هتاخد نفس المادة أكتر من مرة، وده بيحوّلها لـ Unbounded Knapsack من غير ما تقصد.
{{< /warning >}}

## كود

```python
def edit_distance(first, second):
    rows = len(first) + 1
    cols = len(second) + 1
    dp = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        dp[i][0] = i
    for j in range(cols):
        dp[0][j] = j

    for i in range(1, rows):
        for j in range(1, cols):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],
                    dp[i][j - 1],
                    dp[i - 1][j - 1],
                )
    return dp[-1][-1]


def lcs_length(first, second):
    rows = len(first) + 1
    cols = len(second) + 1
    dp = [[0] * cols for _ in range(rows)]

    for i in range(1, rows):
        for j in range(1, cols):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]


def knapsack_01(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i][w],
                    dp[i - 1][w - weights[i - 1]] + values[i - 1],
                )
    return dp[n][capacity]


def knapsack_01_space_optimized(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for i in range(len(weights)):
        for w in range(capacity, weights[i] - 1, -1):
            dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
    return dp[capacity]


def grid_paths(rows, cols):
    dp = [[1] * cols for _ in range(rows)]
    for i in range(1, rows):
        for j in range(1, cols):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    return dp[-1][-1]


print(edit_distance("cat", "cut"))
print(lcs_length("ABCBDAB", "BDCABA"))
print(knapsack_01([2, 3, 4], [3, 4, 5], 5))
print(knapsack_01_space_optimized([2, 3, 4], [3, 4, 5], 5))
print(grid_paths(3, 3))
```

`knapsack_01_space_optimized` بتلف على السعة من الآخر للأول. الترتيب ده ضروري عشان ما تاخدش نفس المادة مرتين.

`grid_paths` بتحسب عدد المسارات من الزاوية العليا للزاوية السفلى في شبكة، بخطوات يمين أو تحت بس.

## التعقيد

| المسألة | الوقت | المساحة | المساحة المحسّنة |
|---|---|---|---|
| Edit Distance | O(n × m) | O(n × m) | O(m) |
| LCS | O(n × m) | O(n × m) | O(m) |
| 0/1 Knapsack | O(n × capacity) | O(n × capacity) | O(capacity) |
| Grid Paths | O(rows × cols) | O(rows × cols) | O(cols) |

## تمارين

**سهل:** املأ جدول LCS يدوياً لـ "AB" و"BA"، وتأكد من الكود.

**متوسط:** نفّذ Edit Distance، واستخرج التعديلات نفسها (Traceback)، واطبعها.

**تحدي:** حل مسألة «أطول تتابع مشترك متزايد» (بعدين: LCS + LIS) على مصفوفة، وقارن الحلين.

## بنستخدمه فين في الشغل

- تصحيح النصوص (Edit Distance في Spell Checker).
- مقارنة النسخ (Diff Tools).
- تحليل DNA (LCS وSequence Alignment).
- تخصيص الموارد (Knapsack).
- أنظمة التوصية.
- جدولة المهام بقيود.
- تحسين المسارات في الشبكات.

{{< bit state="thinking" >}}
سؤال يفرّقك: Edit Distance بتحتاج 3 قرارات (حذف، إضافة، استبدال)، لكن ممكن تبقى 2 بس لو التكلفة مختلفة. في «أقل عدد عمليات»، الاستبدال = حذف + إضافة، فبعض المسائل بتحذفه. وفي مسائل الترجمة، لكل عملية تكلفة مختلفة، والـ DP بيستوعب ده عادي.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">في 0/1 Knapsack، `dp[i][w]` معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="d2q1" value="1"><span>أعلى قيمة بأول i مادة وكل السعات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="d2q1" value="2"><span>أعلى قيمة بأول i مادة وسعة w</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="d2q1" value="3"><span>عدد المواد اللي دخلت</span></label>
</div>
<p class="quiz__explain">بعدين: العنصر والسعة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه في Knapsack بـ صف واحد بلف من الكبير للصغير؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="d2q2" value="1"><span>أسرع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="d2q2" value="2"><span>عشان الترتيب</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="d2q2" value="3"><span>عشان ما تاخدش نفس المادة مرتين</span></label>
</div>
<p class="quiz__explain">لو لفيت من الصغير، هتستخدم القيمة المعدّلة نفسها.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Edit Distance بين "cat" و"cut"؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="d2q3" value="1"><span>1</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="d2q3" value="2"><span>2</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="d2q3" value="3"><span>3</span></label>
</div>
<p class="quiz__explain">استبدال واحد.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">تعقيد Edit Distance؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="d2q4" value="1"><span>O(n + m)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="d2q4" value="2"><span>O(n × m)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="d2q4" value="3"><span>O(2ⁿ)</span></label>
</div>
<p class="quiz__explain">جدول بحجم نصين.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Traceback على جدول DP بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="d2q5" value="1"><span>بيحسب التعقيد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="d2q5" value="2"><span>بيرتب الجدول</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="d2q5" value="3"><span>بيسترجع القرارات اللي وصلت للحل</span></label>
</div>
<p class="quiz__explain">من الآخر للأول.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: أدوات مقارنة" >}}
اعمل برنامج بيقارن نصين، ويطلع الفروق.

**معايير النجاح:**
- Edit Distance وLCS على نصوص حقيقية.
- Traceback يطبع التعديلات (احذف، أضف، استبدل).
- عرض النصوص جنب بعض مع تمييز الاختلافات.
- مقارنة السرعة على نصوص 1000 حرف.

**تحدي إضافي:** ضيف خيار «الاستبدال أغلى من الحذف والإضافة»، وقارن النتيجة.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تحل 0/1 Knapsack، وليه Greedy بتفشل؟

**الإجابة:** بـ DP ثنائي الأبعاد: `dp[i][w]` أعلى قيمة بأول i مادة وسعة w. كل خانة بتاخد max بين «ماتخدش المادة» و«خدها لو السعة تكفي». Greedy بتفشل لأن الترتيب بالنسبة (قيمة/وزن) ممكن يختار مادة كبيرة تمنع اختيار مواد أصغر أنفع.

اللي بيفرّقك: إنك تذكر إن Fractional Knapsack (اللي بيقبل الكسر) Greedy بتحلها صح، والفرق بينهم هو إن الكسر بيسمح بتعديل محلي، والـ 0/1 لأ.
{{< /interview >}}

{{< summary >}}
- DP بعدين = جدول، الصف والعمود هما الـ state.
- الحدود (`dp[0][j]`, `dp[i][0]`) هي الأساس.
- تحسين المساحة لصف واحد، مع الانتباه لاتجاه اللف.
- Traceback بيسترجع الحل نفسه مش قيمته بس.
{{< /summary >}}

{{< again >}}
تخيل إنك بتقارن نسختين من ورق مكتوب. بتحطهم جنب بعض، وبتعدّ الاختلافات سطر سطر. الجدول اللي في دماغك ده هو DP: كل خانة بتعرف أقل تعديل لحد المكان ده. لو النسخة كبيرة، مش هتفتكر الجدول كله، بس هتفتكر السطر اللي فات.
{{< /again >}}

{{< grandma >}}
زي ما تعمل جدول مصاريف: الشهور فوق، والفئات على الجنب. كل خانة فيها مجموع الشهر والفئة. لو حد سألك عن مجموع سنة معينة، بتجمع الأعمدة. الجدول بيوفر عليك إعادة الحساب.
{{< /grandma >}}
