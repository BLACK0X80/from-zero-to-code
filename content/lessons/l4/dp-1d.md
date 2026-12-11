---
title: "Dynamic Programming: بعد واحد"
level: "L4"
weight: 12
date: 2026-05-11
tags: ["algorithms", "dp"]
description: "DP بتحفظ نتايج المسائل الفرعية عشان ما تحسبهاش مرتين. الفكرة مش صعبة، الصعبة إنك تلاقي «المسألة الفرعية» الصح."
---

{{< learn >}}
- تفهم شرطين DP: المشاكل المتقاطعة والبنية التحتية المثلى.
- تفرّق بين Top-Down (memo) وBottom-Up (tabulation).
- تكتب recurrence وتحوّلها لكود.
- تحل مسائل: Fibonacci، Climbing Stairs، Coin Change، LIS.
{{< /learn >}}

{{< prereq >}}
درس Recursion من L1، ودرس Backtracking.
{{< /prereq >}}

## المشكلة

عندك سلم فيه n درجة، وكل مرة تقدر تطلع درجة أو درجتين. كام طريقة توصل للسلم؟

لو جربت كل الاحتمالات (backtracking)، العدد فيبوناتشي، وبيكبر بسرعة. مع n=40، العدد أكتر من مليار طريق.

المشكلة إنك بتحسب نفس الطرق مرات كتير. اللي بيوصل لدرجة 30، بيكمل بنفس الطرق. لو حفظت نتيجة الدرجة 30 مرة، مش هتحسبها تاني.

## محاولتك الأولى

بتحل بـ recursion مباشر:

```python
def climb(n):
    if n <= 2:
        return n
    return climb(n - 1) + climb(n - 2)
```

صح، بس التعقيد O(2ⁿ). كل نداء بينادي نداءين. مع n=40، ده 2⁴⁰ نداء تقريباً. الكود بيعلّق.

## التشبيه

تخيل إنك بتجمع طلبات في مطعم. كل طلب فيه حاجة مش موجودة، فبتنادي على الشخص اللي بيعرفها. لو كل واحد عنده دفتر بيسجل فيه الإجابات، مش هتسأل نفس السؤال مرتين.

الدفتر هو الـ memo. الـ DP هي الطلب بدفتر.

**فين التشبيه بيقف؟** الدفتر بيحفظ الإجابة بس. في DP، بتحفظ الإجابة في بنية محددة، وترتيب الحساب هو اللي بيحدد الكفاءة.

## الرسمة

```text
climb(5) = climb(4) + climb(3)
         = (climb(3) + climb(2)) + (climb(2) + climb(1))

شجرة النداء بدون memo:
            (5)
          /     \
        (4)     (3)
       /   \    /   \
     (3)  (2) (2)  (1)
     ...
     (3) اتزاور مرتين
     (2) اتزاور 3 مرات

شجرة النداء مع memo:
(5)
  → (4)
      → (3) [calc]
      → (2) [calc]
  → (3) [من الدفتر]  ← مفيش حساب
```

## التتبع بالإيد

**Fibonacci:**

```text
F(0) = 0
F(1) = 1
F(n) = F(n-1) + F(n-2)

Bottom-Up:
f[0] = 0
f[1] = 1
f[2] = F(1) + F(0) = 1
f[3] = F(2) + F(1) = 2
f[4] = F(3) + F(2) = 3
f[5] = F(4) + F(3) = 5
f[6] = F(5) + F(4) = 8
```

كل قيمة بتحسب من اللي قبلها، وبتتحفظ. كل خطوة O(1)، فالمجموع O(n).

**Top-Down (Memoization):**

```python
memo = {}

def fib(n):
    if n <= 1:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib(n - 1) + fib(n - 2)
    return memo[n]
```

نفس الـ recursion، بس كل قيمة بتحسب مرة واحدة. التعقيد O(n).

**Bottom-Up (Tabulation):**

```python
def fib(n):
    if n <= 1:
        return n
    table = [0] * (n + 1)
    table[1] = 1
    for i in range(2, n + 1):
        table[i] = table[i - 1] + table[i - 2]
    return table[n]
```

بتفكر من الأصغر للأكبر. مفيش recursion، مفيش stack overflow.

**تحسين المساحة:** لو محتاج آخر قيمتين بس، مش محتاج تحفظ الجدول كله.

```python
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

ده اللي بنسميه «تحسين المساحة من O(n) لـ O(1)».

**Coin Change:**

عايز أقل عدد عملات لمبلغ معين.

```text
dp[amount] = أقل عدد عملات لـ amount
dp[0] = 0
dp[x] = min(dp[x - coin] + 1) لكل عملة ≤ x
```

```text
coins = [1, 2, 5]
amount = 11

dp[0] = 0
dp[1] = dp[0] + 1 = 1
dp[2] = min(dp[1], dp[0]) + 1 = 1  (عملة 2)
dp[3] = min(dp[2], dp[1]) + 1 = 2
dp[4] = min(dp[3], dp[2]) + 1 = 2
dp[5] = min(dp[4], dp[3], dp[0]) + 1 = 1
...
dp[11] = 3  (5 + 5 + 1)
```

**LIS (أطول تتابع متزايد):**

```text
[10, 9, 2, 5, 3, 7, 101, 18]

dp[i] = طول أطول تتابع بينتهي عند i

dp[0] = 1
dp[1] = 1
dp[2] = 1
dp[3] = 2  (2, 5)
dp[4] = 2  (2, 3)
dp[5] = 3  (2, 5, 7)
dp[6] = 4  (2, 5, 7, 101)
dp[7] = 4  (2, 5, 7, 18)

الأكبر = 4
```

## المعنى العلمي

DP بتحتاج شرطين:

1. **المشاكل المتقاطعة (Overlapping Subproblems):** نفس المسألة الفرعية بتتحسب أكتر من مرة. في Fibonacci، `climb(3)` بتتحسب كذا مرة.
2. **البنية التحتية المثلى (Optimal Substructure):** الحل الأمثل بيبني على الحلول الأمثل للمسائل الفرعية.

**Top-Down vs Bottom-Up:**

| المعيار | Top-Down (Memo) | Bottom-Up (Table) |
|---|---|---|
| الأسلوب | recursion + cache | loops |
| الأسهل كتابة | أيوه، أقرب للفكرة | محتاج ترتيب |
| الحالات اللي مش محتاجها | مابيحسبهاش | بيحسبها كلها |
| Stack Overflow | ممكن | مفيش |
| المساحة | O(n) للـ memo + stack | O(n) للجدول |

**إزاي تلاقي الـ state؟** ده أصعب جزء. اسأل: «إيه المعلومة اللي محتاجها عشان أقرر الخطوة الجاية؟» لو عايز معرفة كذا حاجة، يبقى الـ state أكثر من بعد.

**أنواع DP من حيث الأبعاد:**

| النوع | الـ state | مثال |
|---|---|---|
| 1D | index | Fibonacci، Climbing، Coin Change |
| 2D | index × index | Edit Distance، LCS، Knapsack |
| Interval | بداية، نهاية | Matrix Chain |
| Bitmask | قناع بتات | TSP |

{{< warning title="غلطة شائعة: DP بدون تعريف state" >}}
أشهر فشل في DP: بتبدأ تكتب الكود قبل ما تعرف إيه الـ `dp[i]` معناه بالظبط.

لازم تقدر تقول في جملة واحدة: «`dp[i]` = ...». لو مش قادر، يبقى الحل مش جاهز.

مثال: في LIS، `dp[i]` = «طول أطول تتابع متزايد بينتهي عند العنصر i». لو خليتها «طول أطول تتابع متزايد من 0 لـ i»، الكود هيبقى غلط.

قبل الكود: اكتب تعريف الـ state، والـ transition، والحالة الأساسية. تلات جمل. لو مش قادر، متكتبش سطر كود.
{{< /warning >}}

## كود

```python
def climb_stairs(n):
    if n <= 2:
        return n
    first, second = 1, 2
    for _ in range(3, n + 1):
        first, second = second, first + second
    return second


def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], dp[value - coin] + 1)
    return -1 if dp[amount] == float("inf") else dp[amount]


def length_of_lis(numbers):
    if not numbers:
        return 0
    dp = [1] * len(numbers)
    for i in range(1, len(numbers)):
        for j in range(i):
            if numbers[j] < numbers[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


def house_robber(values):
    if not values:
        return 0
    if len(values) == 1:
        return values[0]
    previous, current = values[0], max(values[0], values[1])
    for i in range(2, len(values)):
        previous, current = current, max(current, previous + values[i])
    return current


def max_subarray_dp(numbers):
    best = current = numbers[0]
    for value in numbers[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


print(climb_stairs(10))
print(coin_change([1, 2, 5], 11))
print(length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]))
print(house_robber([2, 7, 9, 3, 1]))
print(max_subarray_dp([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
```

`house_robber` بتحل مسألة «سرقة بيوت متجاورة ما ينفعش». الـ state هنا: «أكبر مبلغ لحد البيت i». الـ transition: إما تسرق البيت ده وماتسرقش اللي قبله، أو ماتسرقهوش.

`max_subarray_dp` هي خوارزمية Kadane. الفكرة: «أكبر مجموع بينتهي عند i» إما العنصر نفسه، أو العنصر مضاف على اللي قبله.

## التعقيد

| المسألة | الـ state | التعقيد | المساحة |
|---|---|---|---|
| Fibonacci | 1D | O(n) | O(1) |
| Climbing Stairs | 1D | O(n) | O(1) |
| Coin Change | 1D | O(amount × coins) | O(amount) |
| LIS | 1D | O(n²) | O(n) |
| LIS (محسّن) | - | O(n log n) | O(n) |
| House Robber | 1D | O(n) | O(1) |
| Kadane | 1D | O(n) | O(1) |

## تمارين

**سهل:** نفّذ Climbing Stairs بالـ recursion، وبعدها زوّد memo، وقارن الوقت عند n=35.

**متوسط:** نفّذ Coin Change، وجرب على [2] وamount=3 (مفيش حل)، وتأكد إن الكود بيرجع -1.

**تحدي:** نفّذ LIS بـ O(n log n) باستخدام `bisect` وBinary Search على مصفوفة مساعدة.

## جرّب بنفسك

{{< game name="dp-table" title="جرّب الجدول" >}}
شوف كل خانة بتتحسب من اللي قبلها. ده اللي بيوفر الحساب المكرر اللي شرحناه.
{{< /game >}}

## بنستخدمه فين في الشغل

- تحسين المسارات (أقل تكلفة، أقصر مسافة).
- تحليل النصوص (Edit Distance، Autocorrect).
- تخصيص الموارد (Knapsack).
- علم الجينوم (تسلسل DNA).
- الأسواق المالية (أفضل وقت شراء/بيع).
- ألعاب (اختيار الحركة الأمثل).
- تحسين الشبكات والـ Routing.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Coin Change بتشتغل بـ DP وGreedy بتفشل؟ لأن Greedy بتقرر محلياً من غير رجوع. الـ DP بتجرّب كل العملات لكل قيمة، وبتختار الأقل، فبتلاقي الحل الأمثل. الفرق مش في السرعة، الفرق في الأمان.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">شرطين DP؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dp1" value="1"><span>البيانات مرتبة ومحدودة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dp1" value="2"><span>مشاكل متقاطعة وبنية تحتية مثلى</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dp1" value="3"><span>البحث والترتيب</span></label>
</div>
<p class="quiz__explain">اتنين لازم يتحققوا.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Top-Down DP = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dp2" value="1"><span>recursion + memo</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dp2" value="2"><span>loops + جدول</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dp2" value="3"><span>Greedy + Heap</span></label>
</div>
<p class="quiz__explain">بتنادي من الكبير، وبتحفظ.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Fibonacci بدون memo تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dp3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dp3" value="2"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dp3" value="3"><span>O(2ⁿ)</span></label>
</div>
<p class="quiz__explain">كل نداء بينادي نداءين.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">في Coin Change، `dp[x]` معناها إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dp4" value="1"><span>هل ينفع أوصل لـ x</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dp4" value="2"><span>أقل عدد عملات لـ x</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dp4" value="3"><span>أقصى عدد عملات لـ x</span></label>
</div>
<p class="quiz__explain">بناخد min.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">تحسين مساحة DP من O(n) لـ O(1) بيتطلب إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dp5" value="1"><span>إن الـ transition يعتمد على قيم قليلة بس</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dp5" value="2"><span>إن المسألة صغيرة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dp5" value="3"><span>استخدام recursion</span></label>
</div>
<p class="quiz__explain">زي Fibonacci، محتاج قيمتين بس.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مكتبة DP" >}}
اعمل ملف فيه 5 مسائل DP بعد واحد، كل واحدة بنسختين.

**معايير النجاح:**
- Fibonacci، Climbing Stairs، Coin Change، LIS، House Robber.
- كل مسألة بـ recursion+memo وBottom-Up.
- مقارنة الوقت والمساحة.
- تعريف الـ state والـ transition مكتوب قبل كل دالة.

**تحدي إضافي:** نفّذ LIS بـ O(n log n)، وقارنه بـ O(n²) على 10 آلاف عنصر.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تعرف إن مسألة معينة محتاجة DP؟

**الإجابة:** بأسأل 3 أسئلة: هل فيه خيارات متكررة (أخذ/عدم أخذ)؟ هل المسألة الكبيرة بتتبني من مسائل فرعية؟ هل المسائل الفرعية بتتقاطع؟ لو أيوه، DP. بعدها بحدد الـ state، والـ transition، والحالة الأساسية.

اللي بيفرّقك: إنك تذكر إن DP مش دايماً الأفضل. لو المسألة صغيرة، recursion عادي أسرع في الكتابة. لو فيه خاصية جشعة مثبتة، Greedy أسرع وأبسط.
{{< /interview >}}

{{< summary >}}
- DP = recursion + حفظ، أو loops على جدول.
- محتاجة مشاكل متقاطعة وبنية تحتية مثلى.
- الـ state هو كل الحكاية: عرّفه في جملة.
- Top-Down أسهل، Bottom-Up أأمن من stack overflow.
{{< /summary >}}

{{< again >}}
تخيل إنك بتعدّ درجات سلم. مش بتعدّ كل درجة من الأول كل مرة، بتفتكر إنك وصلت للدرجة 10، فاكتفيت. لو رجعت تاني، بتعرف إنك وصلت 10. الحفظ ده هو كل الـ DP.
{{< /again >}}

{{< grandma >}}
زي ما تسجل فلوس في دفتر. لو صرفت مرة، مش هتحسبها تاني. الدفتر بيحميك من الحساب المتكرر، وبيخليك تعرف حالك في أي وقت.
{{< /grandma >}}
