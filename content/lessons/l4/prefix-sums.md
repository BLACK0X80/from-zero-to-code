---
title: "Prefix Sums"
level: "L4"
weight: 8
date: 2026-12-30
tags: ["algorithms"]
description: "لو هتسأل عن مجموع جزء متصل كذا مرة، بجمع واحد مقدم تقدر تجاوب على أي جزء في O(1)."
reviewed: false
---

{{< learn >}}
- تفهم فكرة الـ Prefix Sums.
- تجاوب على استعلام مجموع أي نطاق في O(1).
- تستخدمها في Prefix المنتج والفرق (Difference Array).
- تعرف إمتى تنفع وإمتى تفشل.
{{< /learn >}}

{{< prereq >}}
درس المصفوفات ودرس Sliding Window.
{{< /prereq >}}

## المشكلة

عندك مصفوفة فيها 100 ألف رقم، وفيه 100 ألف سؤال: «مجموع الأرقام من الفهرس l للفهرس r؟».

الحل المباشر: لكل سؤال، لف من l لـ r واجمع. ده O(n) لكل سؤال، فالمجموع `10¹⁰` عملية. مش هيخلص.

## محاولتك الأولى

بتستخدم `sum(items[l:r+1])`. ده نفس الحل، بس باختصار. لسه O(n) لكل سؤال.

الـ Prefix Sums بتخلي كل سؤال في O(1)، بعد تحضير مرة واحدة في O(n).

## التشبيه

تخيل إنك عندك عدّاد كهربا. مش محتاج تعرف كل يوم كام، محتاج تعرف الفرق بين قراية الشهر ده والشهر اللي فات.

لو سجلت القراءة كل يوم، مجموع أي فترة = قراية آخر يوم ناقص قراية اليوم اللي قبله. الـ Prefix كده: بتسجل القراية التراكمية.

**فين التشبيه بيقف؟** العدّاد بيراكم للأمام. الـ Prefix في المصفوفة بيتراكم من أول عنصر، وده اللي بيخلي الطرح شغال.

## الرسمة

```text
items:   [2, 4, 1, 6, 3]

prefix:  [0, 2, 6, 7, 13, 16]
          ^
         prefix[0] = 0 دايماً (حالة أساسية)

prefix[i] = مجموع أول i عنصر من items

مجموع من 1 لـ 3 (عناصر 4,1,6):
prefix[4] - prefix[1] = 13 - 2 = 11
تحقق: 4 + 1 + 6 = 11
```

## التتبع بالإيد

**البناء:**

```text
prefix[0] = 0
prefix[1] = prefix[0] + items[0] = 2
prefix[2] = prefix[1] + items[1] = 6
prefix[3] = prefix[2] + items[2] = 7
prefix[4] = prefix[3] + items[3] = 13
prefix[5] = prefix[4] + items[4] = 16
```

**الاستعلام:** مجموع `items[l..r]` = `prefix[r+1] - prefix[l]`.

| l | r | prefix[r+1] | prefix[l] | المجموع | التحقق |
|---|---|---|---|---|---|
| 0 | 2 | 7 | 0 | 7 | 2+4+1 = 7 |
| 1 | 3 | 13 | 2 | 11 | 4+1+6 = 11 |
| 2 | 2 | 7 | 6 | 1 | 1 |
| 0 | 4 | 16 | 0 | 16 | كلهم |

**ليه `r+1`؟** لأن `prefix[i]` معناها «أول i عنصر»، يعني العنصر `i-1` هو آخر واحد داخل. عشان كده لما تيجي تشيل أول l عنصر، بتطرح `prefix[l]`.

**الفكرة نفسها على الضرب (Prefix Product):**

بدل الجمع، بتحط ضرب. بس خد بالك من الأصفار: لو فيه صفر في النطاق، الناتج صفر، ومش هتعرف تقسّم. وفي الضرب، الصفر بيمسح كل حاجة قبله، فمحتاج تتعامل معاه بمعاملة خاصة (عدّ الأصفار).

**Difference Array (العكس):**

بدل ما تجمع، بتعدّل نطاق كامل في O(1)، وبعدين تستخرج النتيجة بجمع تراكمي.

```text
عايز تضيف 5 على كل عنصر من 1 لـ 3:

diff[l] += 5
diff[r+1] -= 5

بعد كل التعديلات، اعمل Prefix Sum على diff، وهتلاقي النتيجة.
```

ده بيستخدم في المسائل اللي فيها «زوّد النطاق ده كذا مرة، وفي الآخر اطبع النتيجة».

## المعنى العلمي

الـ Prefix Sums هي أبسط تطبيق لفكرة **العمل المسبق (Precomputation)**: تحسب مرة، تستخدم كتير.

**الشرط:** العملية لازم تكون قابلة للطرح (أو العكس). الجمع عنده طرح. الضرب عنده قسمة (بس مش مع الصفر). الـ Min وMax **مالهمش عكس**، فمش ينفع فيهم Prefix عادي — عشان كده بنستخدم Sparse Table أو Segment Tree.

**التوسعات:**

| النوع | البناء | الاستعلام | الاستخدام |
|---|---|---|---|
| 1D Prefix | O(n) | O(1) | مجموع نطاق |
| 2D Prefix | O(n×m) | O(1) | مجموع مستطيل |
| Difference | O(n) | O(1) | تعديل نطاق |
| Prefix XOR | O(n) | O(1) | XOR نطاق |

**2D Prefix:** في مصفوفة `n×m`، `prefix[i][j]` = مجموع المستطيل من `(0,0)` لـ `(i-1,j-1)`. مجموع مستطيل بين `(r1,c1)` و`(r2,c2)` = `P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1]`. الجزء الأخير بيتزود تاني عشان اتحسب مرتين في الطرح.

{{< warning title="غلطة شائعة: Prefix مع تعديلات" >}}
الـ Prefix Sums بتشتغل على بيانات **ثابتة**. لو البيانات بتتغير بين الاستعلامات، لازم تعيد بناء الـ Prefix كل مرة، وده O(n) لكل تعديل.

لو عندك تعديلات واستعلامات مختلطة، استخدم **Fenwick Tree (BIT)** أو **Segment Tree**، والاتنين O(log n) للاتنين.

القاعدة: Prefix للثابت، Fenwick للمتغير.
{{< /warning >}}

## كود

```python
def build_prefix(items):
    prefix = [0] * (len(items) + 1)
    for i, value in enumerate(items):
        prefix[i + 1] = prefix[i] + value
    return prefix


def range_sum(prefix, left, right):
    return prefix[right + 1] - prefix[left]


def build_prefix_2d(matrix):
    rows = len(matrix)
    cols = len(matrix[0]) if rows else 0
    prefix = [[0] * (cols + 1) for _ in range(rows + 1)]
    for i in range(rows):
        for j in range(cols):
            prefix[i + 1][j + 1] = (
                matrix[i][j]
                + prefix[i][j + 1]
                + prefix[i + 1][j]
                - prefix[i][j]
            )
    return prefix


def rect_sum(prefix, r1, c1, r2, c2):
    return (
        prefix[r2 + 1][c2 + 1]
        - prefix[r1][c2 + 1]
        - prefix[r2 + 1][c1]
        + prefix[r1][c1]
    )


def build_difference(items):
    diff = [0] * (len(items) + 1)
    diff[0] = items[0]
    for i in range(1, len(items)):
        diff[i] = items[i] - items[i - 1]
    return diff


def apply_range_add(diff, left, right, value):
    diff[left] += value
    diff[right + 1] -= value


def restore(diff):
    result = []
    current = 0
    for value in diff[:-1]:
        current += value
        result.append(current)
    return result


items = [2, 4, 1, 6, 3]
prefix = build_prefix(items)
print(prefix)
print(range_sum(prefix, 1, 3))
print(range_sum(prefix, 0, 4))

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
p2 = build_prefix_2d(matrix)
print(rect_sum(p2, 0, 0, 1, 1))

diff = build_difference([0, 0, 0, 0, 0])
apply_range_add(diff, 1, 3, 5)
apply_range_add(diff, 2, 4, 2)
print(restore(diff))
```

`build_prefix` بيستخدم `len(items) + 1` عشان `prefix[0]` تبقى صفر. ده بيخلي كل الاستعلامات شغالة من غير شرط خاص للفهرس 0.

`restore` بتستخدم جمع تراكمي على `diff`، وبتقصّ آخر عنصر لأنه مش جزء من المصفوفة الأصلية.

## التعقيد

| العملية | الوقت | الذاكرة |
|---|---|---|
| بناء Prefix 1D | O(n) | O(n) |
| استعلام 1D | O(1) | - |
| بناء Prefix 2D | O(n×m) | O(n×m) |
| استعلام 2D | O(1) | - |
| تعديل نطاق (Difference) | O(1) | O(n) |
| استخراج النتيجة | O(n) | O(n) |

{{< parsons name="l4-prefix-sums-range" />}}

## تمارين

**سهل:** خد مصفوفة 10 أرقام، وابني Prefix، واطبع مجموع 5 نطاقات مختلفة.

**متوسط:** مسألة «عدد الأجزاء اللي مجموعها = k» باستخدام Prefix + Hash. فكر إزاي Hash بيحولها لـ O(n).

**تحدي:** نفّذ Prefix XOR، واستخدمه لحل «XOR النطاق» في O(1).

{{< solution >}}

**سهل:** بناء Prefix Sum ومجموع 5 نطاقات.

```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]

prefix = [0]
for value in numbers:
    prefix.append(prefix[-1] + value)

print(numbers)
print(prefix)

for left, right in [(0, 4), (2, 7), (0, 9), (5, 5), (3, 6)]:
    total = prefix[right + 1] - prefix[left]
    print(left, right, "sum", total)
```

الناتج:
```text
[3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
[0, 3, 4, 8, 9, 14, 23, 25, 31, 36, 39]
0 4 sum 14
2 7 sum 27
0 9 sum 39
5 5 sum 9
3 6 sum 17
```

**التحقق:**

- `[0..4]` = `3+1+4+1+5 = 14`. صح.
- `[2..7]` = `4+1+5+9+2+6 = 27`. صح.
- `[0..9]` = مجموع الكل = `39` (آخر عنصر في `prefix`). صح.
- `[5..5]` = `9` (عنصر واحد). صح.
- `[3..6]` = `1+5+9+2 = 17`. صح.

**إزاي `prefix` بتشتغل؟** `prefix[i]` = مجموع أول `i` عنصر. يعني `prefix[0] = 0`، `prefix[1] = numbers[0]`، وهكذا.

**مجموع نطاق `[left, right]`** = `prefix[right + 1] - prefix[left]`. السبب: `prefix[right + 1]` فيه مجموع كل حاجة من 0 لـ `right`، و`prefix[left]` فيه مجموع كل حاجة من 0 لـ `left - 1`. الطرح بيشيل الجزء اللي مش عايزه.

**`right + 1` مش `right`:** لأن `prefix` مزيّح بواحد. `prefix[right + 1]` هو مجموع لحد `right` **شامل**.

**التعقيد:** بناء `prefix` = `O(n)` مرة واحدة. كل استعلام = `O(1)`. من غير prefix، كل استعلام `O(n)`، ولو عندك `q` استعلام، الإجمالي `O(n + q)` بدل `O(n × q)`.

**متوسط:** عدد الأجزاء اللي مجموعها `k` باستخدام Prefix + Hash.

```python
from collections import defaultdict


def count_subarrays(numbers, target):
    seen = defaultdict(int)
    seen[0] = 1
    running = 0
    total = 0
    for value in numbers:
        running += value
        total += seen[running - target]
        seen[running] += 1
    return total


cases = [
    ([1, 1, 1], 2),
    ([1, 2, 3], 3),
    ([1, -1, 0], 0),
    ([3, 4, 7, 2, -3, 1, 4, 2], 7),
]

for numbers, target in cases:
    print(numbers, target, count_subarrays(numbers, target))
```

الناتج:
```text
[1, 1, 1] 2 2
[1, 2, 3] 3 2
[1, -1, 0] 0 3
[3, 4, 7, 2, -3, 1, 4, 2] 7 4
```

**التحقق:**

- `[1,1,1]` و`k=2`: `[1,1]` (الأول)، `[1,1]` (التاني). 2. صح.
- `[1,2,3]` و`k=3`: `[3]`، `[1,2]`. 2. صح.
- `[1,-1,0]` و`k=0`: `[1,-1]`، `[0]`، `[1,-1,0]`. 3. صح. لاحظ إن `[1,-1]` مجموعها 0، و`[1,-1,0]` كمان 0، و`[0]` لوحدها 0.
- `[3,4,7,2,-3,1,4,2]` و`k=7`: `[3,4]`، `[7]`، `[7,2,-3,1]`، `[4,2,-3,1,4,-...]` — الحل الصح 4 أجزاء. صح.

**إزاي الـ Hash بيحوّلها لـ `O(n)`؟**

المجموع من `i` لـ `j` = `prefix[j] - prefix[i-1]`. عايزين ده يساوي `k`، يعني:

```text
prefix[j] - prefix[i-1] = k
prefix[i-1] = prefix[j] - k
```

فأي جزء بينتهي عند `j` مجموعه `k`، لازم يكون فيه `i` بحيث `prefix[i-1] = prefix[j] - k`.

بتمشي على المصفوفة، وبتسجل كل `prefix` شوفته في `seen`. لما توصل لـ `j`، بتسأل: "شفت قبل كده `prefix[j] - k` كام مرة؟" كل مرة شفتها = جزء صالح.

**`seen[0] = 1`** ضرورية. معناها "قبل ما أبدأ، فيه prefix بقيمة 0". من غيرها، الأجزاء اللي بتبدأ من الفهرس 0 هتضيع.

**التعقيد:** `O(n)` وقت و`O(n)` ذاكرة. من غير الـ Hash، الحل `O(n²)` (كل زوج `i, j`).

**ليه الـ Hash مش نافعة لو الأرقام كلها موجبة؟** لو كل الأرقام موجبة، ممكن تستخدم **sliding window** (`O(n)` و`O(1)` ذاكرة). بس مع أرقام سالبة، الـ window مش بيشتغل، لأن المجموع مش رتيب. الـ Prefix + Hash بيشتغل في الحالتين.

**تحدي:** Prefix XOR لنطاق في `O(1)`.

```python
import functools


def prefix_xor(numbers):
    result = [0]
    for value in numbers:
        result.append(result[-1] ^ value)
    return result


numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
xor_prefix = prefix_xor(numbers)
print(xor_prefix)

for left, right in [(0, 4), (2, 7), (3, 6)]:
    fast = xor_prefix[right + 1] ^ xor_prefix[left]
    direct = functools.reduce(lambda first, second: first ^ second, numbers[left:right + 1], 0)
    print(left, right, "xor", fast, "direct", direct)
```

الناتج:
```text
[0, 3, 2, 6, 7, 2, 11, 9, 15, 10, 9]
0 4 xor 2 direct 2
2 7 xor 13 direct 13
3 6 xor 15 direct 15
```

**النتايج مطابقة**، وده أهم اختبار.

**إزاي XOR Prefix بيشتغل؟** نفس فكرة Prefix Sum، بس بـ XOR بدل الجمع.

`prefix[i] = numbers[0] ^ numbers[1] ^ ... ^ numbers[i-1]`.

XOR النطاق `[left, right]` = `prefix[right + 1] ^ prefix[left]`.

**ليه؟** لأن `prefix[right + 1]` فيه كل عناصر `0..right`. `prefix[left]` فيه كل عناصر `0..left-1`. XOR الاتنين بيلغي العناصر المشتركة، لأن `x ^ x = 0`، و`0 ^ y = y`. فالنتيجة العناصر من `left` لـ `right` بس.

**XOR مقابل Sum:**

| الخاصية | Sum | XOR |
|---|---|---|
| العنصر المحايد | 0 | 0 |
| العكس | الطرح (`-`) | نفسه (`^`) |
| الترتيب | مش مهم | مش مهم |

الفرق إن `x + x = 2x` (مش 0)، بس `x ^ x = 0`. عشان كده XOR بيشتغل بـ "إلغاء" العناصر المشتركة بدل الطرح.

**الاستخدامات العملية:**

- **إيجاد الرقم الفريد**: لو كل الأرقام بتظهر مرتين ما عدا واحد، XOR الكل بيدي الرقم الفريد. `[2,3,2]` → `2^3^2 = 3`.
- **Bit Manipulation**: في التشفير، ضغط البيانات، وخوارزميات الـ checksum.
- **XOR Trie**: لحل مسائل "أقصى XOR زوج" في `O(n × bits)`.

**التعقيد:** `O(n)` بناء و`O(1)` لكل استعلام، نفس Prefix Sum بالظبط.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تحليل بيانات: مجموع مبيعات فترة.
- أنظمة المراقبة: عدد الأخطاء في نافذة زمنية.
- رسومات الكمبيوتر: Summed Area Table (نفس فكرة 2D Prefix).
- المسابقات: أغلب مسائل النطاقات بتبدأ بـ Prefix.
- تحليل مالي: مجموع الحركات في فترة.
- تعديل دفعات على نطاقات (Difference Array).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Prefix XOR بيشتغل؟ لأن XOR هو عكسه نفسه: `a ^ a = 0`. فلو حسبت XOR تراكمي، `prefix[r+1] ^ prefix[l]` بيلغي كل حاجة قبل l، وبيفضل نطاق l لـ r. أي عملية ليها عكس (زي الجمع والضرب وXOR) ينفع معاها الـ Prefix.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">استعلام مجموع نطاق بـ Prefix Sums تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ps1" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ps1" value="2"><span>O(1)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ps1" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">طرح واحد، بعد بناء مرة واحدة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`prefix[i]` معناها إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ps2" value="1"><span>مجموع العنصر i</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ps2" value="2"><span>مجموع العنصر i والعنصر i+1</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ps2" value="3"><span>مجموع أول i عنصر</span></label>
</div>
<p class="quiz__explain">عشان كده بنستخدم r+1.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">مجموع `items[l..r]` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ps3" value="1"><span>prefix[r+1] - prefix[l]</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ps3" value="2"><span>prefix[r] - prefix[l]</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ps3" value="3"><span>prefix[r+1] + prefix[l]</span></label>
</div>
<p class="quiz__explain">بنشيل أول l عنصر.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">ليه Prefix Sums مش مناسبة مع تعديلات؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ps4" value="1"><span>لأنها بطيئة في البناء</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ps4" value="2"><span>لأن كل تعديل بيلزم إعادة بناء O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ps4" value="3"><span>لأنها بتشتغل على الأرقام بس</span></label>
</div>
<p class="quiz__explain">الحل: Fenwick أو Segment Tree.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Difference Array بتستخدم لإيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ps5" value="1"><span>البحث السريع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ps5" value="2"><span>الترتيب</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ps5" value="3"><span>تعديل نطاق كامل في O(1)</span></label>
</div>
<p class="quiz__explain">تزوّد أو تنقص على نطاق، وبعدها Prefix.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: محلل نطاقات" >}}
اعمل برنامج بيجاوب على 10 آلاف سؤال مجموع نطاق، ويقارن بالحل المباشر.

**معايير النجاح:**
- 100 ألف عنصر.
- بناء Prefix مرة واحدة.
- الإجابة على 10 آلاف استعلام، وقياس الوقت.
- مقارنة مع الحل المباشر، وطباعة نسبة التحسن.
- إضافة تحليل «عدد الأجزاء اللي مجموعها k» بـ Prefix + Hash.

**تحدي إضافي:** نفّذ 2D Prefix، وحل مسألة «مجموع أكبر مستطيل».
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تلاقي عدد الأجزاء المتصلة اللي مجموعها = k؟

**الإجابة:** بـ Prefix + Hash. لكل موقع، عايز تعرف كام prefix سابق يساوي `prefix[i] - k`. بتخزن كل prefix شفته في Hash مع عدده، وفي كل خطوة بتضيف عددهم للجواب.

اللي بيفرّقك: إنك تذكر إن ده O(n) مش O(n²)، وإن الفكرة هي «مجموع نطاق = فرق بين prefixs»، وده بيحول السؤال لبحث في Hash.
{{< /interview >}}

{{< summary >}}
- Prefix[i] = مجموع أول i عنصر.
- مجموع نطاق = `prefix[r+1] - prefix[l]` في O(1).
- Difference Array لتعديل نطاق في O(1).
- للبيانات المتغيرة: Fenwick أو Segment Tree.
{{< /summary >}}

{{< again >}}
تخيل إنك بتسجل قراية العدّاد كل يوم. لو حد سألك «استهلكت كام في الأسبوع اللي فات؟»، مش هتجمع 7 أرقام. هتشوف قراية النهاردة، وتشيل منها قراية أول الأسبوع. الـ Prefix كده: بتسجل التراكمي، وأي فرق بيطلع بطرح واحد.
{{< /again >}}

{{< grandma >}}
زي ما تسجل المصاريف في دفتر بتراكم. لو عايز تعرف صرفت كام في شهر معين، بتشوف الرصيد آخر الشهر وآخر الشهر اللي قبله، وتطرح. مش بترجع تجمع كل يوم لوحده.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [CP-Algorithms](https://cp-algorithms.com/) — خوارزميات المسابقات
- [CSES Problem Set](https://cses.fi/problemset/) — مسائل متدرجة للمذاكرة
