---
title: "Dynamic Programming: بعدين"
level: "L4"
weight: 13
date: 2026-12-30
tags: ["algorithms", "dp"]
description: "لما المسألة تبقى على نصين أو جدول، الـ state بيبقى بعدين. Edit Distance وLCS وKnapsack كلهم نفس الشكل."
reviewed: false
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

{{< parsons name="l4-dp-grid" />}}

## تمارين

**سهل:** املأ جدول LCS يدوياً لـ "AB" و"BA"، وتأكد من الكود.

**متوسط:** نفّذ Edit Distance، واستخرج التعديلات نفسها (Traceback)، واطبعها.

**تحدي:** حل مسألة «أطول تتابع مشترك متزايد» (بعدين: LCS + LIS) على مصفوفة، وقارن الحلين.

{{< solution >}}

**سهل:** جدول LCS لـ `"AB"` و`"BA"`، بالإيد وبالكود.

```text
      ""  B  A
 ""    0  0  0
 A     0  0  1
 B     0  1  1
```

```python
def lcs_table(first, second):
    rows = len(first)
    columns = len(second)
    table = [[0] * (columns + 1) for _ in range(rows + 1)]
    for row in range(1, rows + 1):
        for column in range(1, columns + 1):
            if first[row - 1] == second[column - 1]:
                table[row][column] = table[row - 1][column - 1] + 1
            else:
                table[row][column] = max(table[row - 1][column], table[row][column - 1])
    return table


table = lcs_table("AB", "BA")
for row in table:
    print(row)
print(table[2][2])
```

الناتج:
```text
[0, 0, 0]
[0, 0, 1]
[0, 1, 1]
1
```

**الطول `1`**، والتتابع المشترك الأطول ممكن يكون `"A"` أو `"B"`.

**إزاي الجدول بيتبني؟** `table[i][j]` = طول LCS بين أول `i` حرف من الأولى وأول `j` حرف من التانية.

- `table[1][1]`: `"A"` و`"B"`. مختلفين. خد أكبر من فوق (`0`) وشمال (`0`) = `0`.
- `table[1][2]`: `"A"` و`"BA"`. الآخر `"A" == "A"`، فخد القطر `table[0][1] + 1 = 1`.
- `table[2][1]`: `"AB"` و`"B"`. الآخر `"B" == "B"`، خد القطر `table[1][0] + 1 = 1`.
- `table[2][2]`: `"AB"` و`"BA"`. الآخر `"B"` و`"A"` مختلفين. أكبر من فوق (`1`) وشمال (`1`) = `1`.

**ليه "قطر + 1" وحالة "أكبر من فوق أو شمال"؟** لو الحرفين متساويين، أكيد بيشاركوا في LCS، فبناخد اللي قبلهم + 1. لو مختلفين، واحد منهم على الأقل مش في LCS، فبنجرب نشيل واحد من كل وناخد الأكبر.

**الصعود لتكوين النص نفسه:**

```python
def lcs_text(first, second):
    rows = len(first)
    columns = len(second)
    table = [[0] * (columns + 1) for _ in range(rows + 1)]
    for row in range(1, rows + 1):
        for column in range(1, columns + 1):
            if first[row - 1] == second[column - 1]:
                table[row][column] = table[row - 1][column - 1] + 1
            else:
                table[row][column] = max(table[row - 1][column], table[row][column - 1])

    result = []
    row = rows
    column = columns
    while row > 0 and column > 0:
        if first[row - 1] == second[column - 1]:
            result.append(first[row - 1])
            row -= 1
            column -= 1
        elif table[row - 1][column] >= table[row][column - 1]:
            row -= 1
        else:
            column -= 1
    return "".join(reversed(result))


print(repr(lcs_text("AB", "BA")))
print(repr(lcs_text("ABCBDAB", "BDCABA")))
print(repr(lcs_text("serendipity", "precipitation")))
```

الناتج:
```text
'A'
'BCBA'
'reipit'
```

**`"ABCBDAB"` و`"BDCABA"` بييدوا `"BCBA"`**، وده التتابع المعروف في المثال الكلاسيكي لـ LCS، طوله 4. صح.

**متوسط:** Edit Distance مع استخراج العمليات.

```python
def edit_distance(first, second):
    rows = len(first)
    columns = len(second)
    table = [[0] * (columns + 1) for _ in range(rows + 1)]
    for row in range(rows + 1):
        table[row][0] = row
    for column in range(columns + 1):
        table[0][column] = column

    for row in range(1, rows + 1):
        for column in range(1, columns + 1):
            cost = 0 if first[row - 1] == second[column - 1] else 1
            table[row][column] = min(
                table[row - 1][column] + 1,
                table[row][column - 1] + 1,
                table[row - 1][column - 1] + cost,
            )

    operations = []
    row = rows
    column = columns
    while row > 0 or column > 0:
        if row > 0 and column > 0:
            cost = 0 if first[row - 1] == second[column - 1] else 1
            if table[row][column] == table[row - 1][column - 1] + cost:
                action = "match" if cost == 0 else "replace"
                operations.append((action, first[row - 1], second[column - 1]))
                row -= 1
                column -= 1
                continue
        if row > 0 and table[row][column] == table[row - 1][column] + 1:
            operations.append(("delete", first[row - 1], ""))
            row -= 1
        else:
            operations.append(("insert", "", second[column - 1]))
            column -= 1

    operations.reverse()
    return table[rows][columns], operations


for first, second in [
    ("kitten", "sitting"),
    ("sunday", "saturday"),
    ("intention", "execution"),
    ("", "abc"),
    ("abc", ""),
]:
    distance, operations = edit_distance(first, second)
    print(first, second, distance, operations)
```

الناتج:
```text
kitten sitting 3 [('replace', 'k', 's'), ('match', 'i', 'i'), ('match', 't', 't'), ('match', 't', 't'), ('replace', 'e', 'i'), ('match', 'n', 'n'), ('insert', '', 'g')]
sunday saturday 3 [('match', 's', 's'), ('insert', '', 'a'), ('insert', '', 't'), ('match', 'u', 'u'), ('replace', 'n', 'r'), ('match', 'd', 'd'), ('match', 'a', 'a'), ('match', 'y', 'y')]
intention execution 5 [('replace', 'i', 'e'), ('replace', 'n', 'x'), ('replace', 't', 'e'), ('replace', 'e', 'c'), ('replace', 'n', 'u'), ('match', 't', 't'), ('match', 'i', 'i'), ('match', 'o', 'o'), ('match', 'n', 'n')]
 abc 3 [('insert', '', 'a'), ('insert', '', 'b'), ('insert', '', 'c')]
abc  3 [('delete', 'a', ''), ('delete', 'b', ''), ('delete', 'c', '')]
```

**`kitten -> sitting` محتاجة 3 تعديلات**، وده المثال الشهير من ويكيبيديا. التعديلات: استبدل `k` بـ `s`، استبدل `e` بـ `i`، ضيف `g` في الآخر.

**`sunday -> saturday` محتاجة 3 كمان**، وده المثال التاني المعروف. التعديلات: ضيف `a`، ضيف `t`، استبدل `n` بـ `r`. لاحظ إن `distance` بيعدّ **العمليات** مش عدد الضغطات على الكيبورد.

**`intention -> execution` محتاجة 5**، وده المثال التالت من ويكيبيديا.

**التحقق:**

- `""` لـ `"abc"` = 3 إضافات. صح.
- `"abc"` لـ `""` = 3 حذوفات. صح.

**الترتيب في الـ traceback مهم:** بنحاول `match/replace` الأول، بعدين `delete`، بعدين `insert`. الترتيب ده بيضمن إن `"kitten"` بتطلع بمسار "استبدال" مش "حذف + إضافة"، وده الأقرب للمنطق.

**`cost` بتتغير حسب الحرف:** لو الحرفين متساويين، `cost = 0`، والتكلفة من القطر ما بتزيدش. لو مختلفين، `cost = 1`، والتكلفة بتزيد 1.

**التعقيد:** `O(m × n)` وقت وذاكرة، وده اللي بيستخدمه `difflib` (على الأقل تصوريًا) وGit لتوضيح الاختلافات بين الملفات.

**تحذير:** الـ DP يقيس التعديلات على مستوى **الحرف**. لو عايز تعديلات على مستوى **الكلمة** (زي Git diff)، لازم تعدّل التكلفة: استبدال حرفين مختلفين جداً = تكلفة أعلى، أو تقسم النص لكلمات.

**تحدي:** أطول تتابع مشترك **متزايد** (LCIS) — يعني عناصر مشتركة مع الترتيب ومتزايدة في نفس الوقت.

```python
def lcis(numbers):
    if not numbers:
        return []
    ordered = sorted(set(numbers))
    rows = len(numbers)
    columns = len(ordered)
    table = [[0] * (columns + 1) for _ in range(rows + 1)]
    for row in range(1, rows + 1):
        for column in range(1, columns + 1):
            if numbers[row - 1] == ordered[column - 1]:
                table[row][column] = table[row - 1][column - 1] + 1
            else:
                table[row][column] = max(table[row - 1][column], table[row][column - 1])

    result = []
    row = rows
    column = columns
    while row > 0 and column > 0:
        if numbers[row - 1] == ordered[column - 1]:
            result.append(numbers[row - 1])
            row -= 1
            column -= 1
        elif table[row - 1][column] >= table[row][column - 1]:
            row -= 1
        else:
            column -= 1
    return list(reversed(result))


for values in [[5, 6, 7, 1, 2, 3], [1, 2, 3, 4], [4, 3, 2, 1], [7, 7, 7], [3, 1, 2, 5, 4, 6], [], [1]]:
    sequence = lcis(values)
    print(values, sequence, len(sequence))
```

الناتج:
```text
[5, 6, 7, 1, 2, 3] [5, 6, 7] 3
[1, 2, 3, 4] [1, 2, 3, 4] 4
[4, 3, 2, 1] [4] 1
[7, 7, 7] [7] 1
[3, 1, 2, 5, 4, 6] [1, 2, 5, 6] 4
[] [] 0
[1] [1] 1
```

**التحقق بالقوة الغاشمة** (توليد كل التتابعات الممكنة):

```python
from itertools import combinations


def brute_force(numbers):
    best = []
    for size in range(1, len(numbers) + 1):
        for combination in combinations(numbers, size):
            increasing = all(combination[index] < combination[index + 1] for index in range(len(combination) - 1))
            if increasing and len(combination) > len(best):
                best = list(combination)
    return best


for values in [[5, 6, 7, 1, 2, 3], [3, 1, 2, 5, 4, 6], [7, 7, 7]]:
    print("brute", values, brute_force(values))
```

الناتج:
```text
brute [5, 6, 7, 1, 2, 3] [5, 6, 7]
brute [3, 1, 2, 5, 4, 6] [1, 2, 5, 6]
brute [7, 7, 7] [7]
```

مطابق للـ DP في التلات حالات.

**الفكرة:** أطول تتابع **متزايد** للمصفوفة = أطول تتابع **مشترك** بين المصفوفة ونفسها **مرتبة**. ليه؟

- أي تتابع مشترك لازم يكون موجود في المصفوفة الأصلية (بترتيبها).
- ولازم يكون موجود في المصفوفة المرتبة (يعني متزايد).

الاشتراك في الاتنين = متزايد **و** محافظ على الترتيب الأصلي = LCIS.

**`sorted(set(numbers))` مش `sorted(numbers)`:** لأننا عايزين تتابع **متزايد بشكل صارم**. لو فيه تكرارات، `sorted` بيدي `[7, 7, 7]`، والـ LCS هيدي طول 3 (غلط). الـ `set` بتشيل التكرار، والنتيجة 1. صح.

**تحذير مهم:** الـ DP ده بيشتغل للـ **LCIS** (المتزايد والمشترك مع نفسه المرتبة)، بس **مش** بيشتغل لحل الـ LCS العادي لما المصفوفتين مختلفتين. لو عايز LCS بين مصفوفتين مختلفتين، امسح `ordered` وحط المصفوفة التانية.

**الفرق عن LIS:** LIS هي أطول تتابع **متزايد** بس (بحساب المصفوفة الأصلية)، مش لازم يكون مشترك مع حاجة. الحل الصح لـ LIS هو `O(n log n)` بـ `bisect`، مش DP. الـ LCIS أبطأ (`O(n²)`) لأنه بيحل مشكلة أصعب.

{{< /solution >}}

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

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [CP-Algorithms](https://cp-algorithms.com/) — خوارزميات المسابقات
- [CSES Problem Set](https://cses.fi/problemset/) — مسائل متدرجة للمذاكرة
