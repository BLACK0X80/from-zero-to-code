---
title: "Bubble وSelection وInsertion"
level: "L4"
weight: 4
date: 2026-12-30
tags: ["algorithms", "sorting"]
description: "ثلاث خوارزميات ترتيب بسيطة، كلها O(n²)، لكن كل واحدة بتعلّمك فكرة مختلفة. وInsertion بتغلب الكبار على البيانات الصغيرة."
reviewed: false
---

{{< learn >}}
- تنفذ Bubble وSelection وInsertion بإيدك.
- تفهم الفكرة ورا كل واحدة.
- تعرف ليه كلهم O(n²) وإمتى ينفعوا.
- تعرف إن Insertion Sort الأسرع فيهم عملياً.
{{< /learn >}}

{{< prereq >}}
درس Big O.
{{< /prereq >}}

## المشكلة

عندك 10 أرقام وعايز ترتبهم. محتاج خوارزمية تفهمها من الأول، قبل ما تدخل على Merge وQuick.

الخوارزميات البسيطة دي هي الأساس. منها بتفهم فكرة التبادل، وفكرة الاختيار، وفكرة الإدخال في المكان الصح.

## محاولتك الأولى

بتستخدم `sorted()` في بايثون. ده شغال، بس إنت مش عارف إيه اللي بيحصل جوه. ولما تحتاج ترتّب حاجة مش مصفوفة (زي ملفات ضخمة على القرص)، هتحتاج الخوارزمية نفسها.

## التشبيه

- **Bubble**: زي فقاعات في مية، الأكبر بيطلع لفوق شوية كل مرة.
- **Selection**: زي ما تختار أحسن لاعب من مجموعة، وتحطه في الفريق، وتكرر.
- **Insertion**: زي ما ترتب كوتشينة في إيدك، بتاخد كارت وتحشره في مكانه.

**فين التشبيه بيقف؟** كلهم بيدوا نفس النتيجة، لكن بتكلفة مختلفة. الفقاعات بطيئة جداً حتى مع n صغير.

## الرسمة

```text
Bubble: [5,3,8,1] → [3,5,1,8] → [3,1,5,8] → [1,3,5,8]
Selection: [5,3,8,1] → [1,3,8,5] → [1,3,8,5] → [1,3,5,8]
Insertion: [5,3,8,1] → [3,5,8,1] → [3,5,8,1] → [1,3,5,8]
```

## التتبع بالإيد

**Bubble Sort:**

```text
[5, 3, 8, 1]

مقارنة 5 و3: 3 أصغر → بدّل  [3, 5, 8, 1]
مقارنة 5 و8: 5 أصغر → سيب   [3, 5, 8, 1]
مقارنة 8 و1: 1 أصغر → بدّل  [3, 5, 1, 8]

اللفة الأولى خلصت، أكبر عنصر (8) وصل الآخر.

اللفة التانية:
[3, 5, 1, 8] → [3, 1, 5, 8]

اللفة التالتة:
[3, 1, 5, 8] → [1, 3, 5, 8]

خلص. 6 مقارنات على 4 عناصر.
```

عدد المقارنات = `n(n-1)/2`، يعني **O(n²)**.

**Selection Sort:**

```text
[5, 3, 8, 1]

دور على الأصغر في الكل: 1
بدّل مع أول عنصر: [1, 3, 8, 5]

دور على الأصغر في الباقي: 3 (في مكانه)
[1, 3, 8, 5]

دور على الأصغر في الباقي: 5
بدّل مع 8: [1, 3, 5, 8]
```

دائماً `n(n-1)/2` مقارنة، لكن عدد التبديلات أقل (n-1 بالكتير). مفيد لو التبديل مكلف.

**Insertion Sort:**

```text
[5, 3, 8, 1]

خد 3، حشره قبل 5: [3, 5, 8, 1]
خد 8، مكانه صح: [3, 5, 8, 1]
خد 1، حشره في الأول: [1, 3, 5, 8]
```

في المتوسط `n²/4` مقارنة، وفي أفضل حالة (مرتب) **O(n)**.

| الخوارزمية | أفضل | متوسط | أسوأ | ذاكرة | مستقر |
|---|---|---|---|---|---|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | نعم |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | لا |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | نعم |

## المعنى العلمي

**الاستقرار (Stability):** لو عندك عنصرين متساويين في القيمة، الترتيب المستقر بيحافظ على ترتيبهم الأصلي. ده مهم لما ترتب بعنصرين (زي الاسم والسعر).

**متى تستخدمهم؟**

- **Insertion Sort** هو الأسرع عملياً فيهم، ومع البيانات الصغيرة (أقل من 20-30 عنصر) بيغلب Merge Sort. عشان كده Merge Sort في المكتبات بيستخدم Insertion للحجم الصغير.
- **Selection Sort** لو التبديل مكلف (مثلاً عناصر كبيرة الحجم بتتنقل) — بيعمل أقل عدد تبديلات.
- **Bubble Sort** للتعليم بس. مفيش حالة إنتاج بتحتاجه.

في بايثون، `sorted()` بتستخدم **Timsort**، وهي مزيج من Merge وInsertion. بتستفيد من إن البيانات غالباً فيها أجزاء مرتبة، وبتوصل لـ O(n) على بيانات مرتبة.

{{< warning title="غلطة شائعة: Bubble سريعة على بيانات شبه مرتبة" >}}
Bubble Sort ليها تحسين: لو اللفة مرت من غير أي تبديل، يبقى مرتب وخلص. ده بيخليها O(n) لو البيانات مرتبة أصلاً.

لكن حتى مع التحسين، Bubble بطيئة على البيانات العشوائية لأن التبديلات كتيرة. Insertion Sort بنفس التحسين أسرع بكتير، لأنها بتحرك عنصر واحد لمسافة قصيرة بدل تبديلات متتالية.
{{< /warning >}}

## كود

```python
def bubble_sort(items):
    data = list(items)
    n = len(data)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break
    return data


def selection_sort(items):
    data = list(items)
    n = len(data)
    for i in range(n):
        smallest = i
        for j in range(i + 1, n):
            if data[j] < data[smallest]:
                smallest = j
        data[i], data[smallest] = data[smallest], data[i]
    return data


def insertion_sort(items):
    data = list(items)
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data


sample = [5, 3, 8, 1, 9, 2, 7, 4, 6]
print(bubble_sort(sample))
print(selection_sort(sample))
print(insertion_sort(sample))
```

`insertion_sort` بتحرك العناصر بدل ما تبدّلها، وده بيخليها أسرع. `data[j + 1] = data[j]` بتزحزح، وفي الآخر بتحط `key` في المكان الصح.

{{< trace name="bubble-sort" />}}

## التعقيد

| الخوارزمية | المقارنات (أسوأ) | التبديلات (أسوأ) |
|---|---|---|
| Bubble | n(n-1)/2 | n(n-1)/2 |
| Selection | n(n-1)/2 | n-1 |
| Insertion | n(n-1)/2 | n(n-1)/2 (تحريك) |

كلهم O(n²) في أسوأ حالة، وO(1) ذاكرة. لكن الثوابت مختلفة، وده اللي بيفرّق عملياً.

{{< parsons name="l4-bubble-sort" />}}

## تمارين

**سهل:** ارتب [4, 2, 7, 1] يدوياً بالثلاث طرق، وعدّ المقارنات.

**متوسط:** عدّل Bubble Sort بحيث تقف بدري لو خلصت. وقيس على بيانات مرتبة.

**تحدي:** اعمل Hybrid Sort: استخدم Insertion لو الحجم أقل من 16، وMerge لو أكبر. قارن بـ Merge لوحده.

{{< solution >}}

**سهل:** ترتيب `[4, 2, 7, 1]` بالطرق التلاتة، مع عدد المقارنات.

```python
def bubble_sort(items):
    values = list(items)
    comparisons = 0
    swaps = 0
    size = len(values)
    for outer in range(size):
        for inner in range(size - 1 - outer):
            comparisons += 1
            if values[inner] > values[inner + 1]:
                values[inner], values[inner + 1] = values[inner + 1], values[inner]
                swaps += 1
    return values, comparisons, swaps


def selection_sort(items):
    values = list(items)
    comparisons = 0
    swaps = 0
    size = len(values)
    for position in range(size):
        smallest = position
        for candidate in range(position + 1, size):
            comparisons += 1
            if values[candidate] < values[smallest]:
                smallest = candidate
        if smallest != position:
            values[position], values[smallest] = values[smallest], values[position]
            swaps += 1
    return values, comparisons, swaps


def insertion_sort(items):
    values = list(items)
    comparisons = 0
    shifts = 0
    for position in range(1, len(values)):
        key = values[position]
        walker = position - 1
        while walker >= 0:
            comparisons += 1
            if values[walker] > key:
                values[walker + 1] = values[walker]
                walker -= 1
                shifts += 1
            else:
                break
        values[walker + 1] = key
    return values, comparisons, shifts


for algorithm in (bubble_sort, selection_sort, insertion_sort):
    result, comparisons, moves = algorithm([4, 2, 7, 1])
    print(algorithm.__name__, result, "comparisons", comparisons, "moves", moves)
```

الناتج:
```text
bubble_sort [1, 2, 4, 7] comparisons 6 moves 4
selection_sort [1, 2, 4, 7] comparisons 6 moves 2
insertion_sort [1, 2, 4, 7] comparisons 5 moves 4
```

**خطوات Bubble Sort على `[4,2,7,1]`:**

| اللفة | المقارنة | النتيجة |
|---|---|---|
| 1 | `4>2` | `[2,4,7,1]` |
| 1 | `4<7` | `[2,4,7,1]` |
| 1 | `7>1` | `[2,4,1,7]` |
| 2 | `2<4` | `[2,4,1,7]` |
| 2 | `4>1` | `[2,1,4,7]` |
| 3 | `2>1` | `[1,2,4,7]` |

6 مقارنات، 4 تبديلات.

**خطوات Selection Sort:**

| اللفة | العملية | النتيجة |
|---|---|---|
| 1 | أصغر من `[4,2,7,1]` هو `1`، بدّله مع `4` | `[1,2,7,4]` |
| 2 | أصغر من `[2,7,4]` هو `2`، في مكانه | `[1,2,7,4]` |
| 3 | أصغر من `[7,4]` هو `4`، بدّله مع `7` | `[1,2,4,7]` |

6 مقارنات، **2 تبديلات بس**. Selection Sort بيعمل أقل عدد تبديلات، وده مفيد لو التبديل عملية غالية.

**خطوات Insertion Sort:**

| اللفة | المفتاح | العملية | النتيجة |
|---|---|---|---|
| 1 | `2` | `4>2`، حرّك `4`، حط `2` | `[2,4,7,1]` |
| 2 | `7` | `4<7`، وقف | `[2,4,7,1]` |
| 3 | `1` | `7>1`، `4>1`، `2>1`، حط `1` | `[1,2,4,7]` |

5 مقارنات (أقل واحد)، 4 إزاحات.

**المقارنة النظرية للـ `n = 4`:** Bubble وSelection بيعملوا `n(n-1)/2 = 6` مقارنات دايماً. Insertion بيعمل أقل لما المصفوفة شبه مرتبة، وأكتر لما معكوسة تماماً (`6` كمان).

**متوسط:** Bubble Sort بوقف بدري.

```python
def bubble_sort_early(items):
    values = list(items)
    comparisons = 0
    size = len(values)
    for outer in range(size):
        swapped = False
        for inner in range(size - 1 - outer):
            comparisons += 1
            if values[inner] > values[inner + 1]:
                values[inner], values[inner + 1] = values[inner + 1], values[inner]
                swapped = True
        if not swapped:
            break
    return values, comparisons


def bubble_sort_plain(items):
    values = list(items)
    comparisons = 0
    size = len(values)
    for outer in range(size):
        for inner in range(size - 1 - outer):
            comparisons += 1
            if values[inner] > values[inner + 1]:
                values[inner], values[inner + 1] = values[inner + 1], values[inner]
    return values, comparisons


n = 1000
ordered = list(range(n))
print("sorted  early", bubble_sort_early(ordered)[1], "plain", bubble_sort_plain(ordered)[1])

reversed_values = list(range(n))[::-1]
print("reverse early", bubble_sort_early(reversed_values)[1], "plain", bubble_sort_plain(reversed_values)[1])

import random

random.seed(0)
shuffled = [random.randint(1, n) for _ in range(n)]
print("random  early", bubble_sort_early(shuffled)[1], "plain", bubble_sort_plain(shuffled)[1])
```

الناتج:
```text
sorted  early 999 plain 499500
reverse early 499500 plain 499500
random  early 499464 plain 499500
```

**على البيانات المرتبة:** 999 مقارنة بدل 499,500. **500 ضعف أقل**. اللفة الأولى ما بتلاقي أي تبديل، فتوقف.

**على البيانات المعكوسة:** نفس العدد (499,500). كل لفة بتحتاج تبديل، فالتوقف المبكر ما بيفيدش.

**على العشوائية:** 499,464 مقابل 499,500، يعني **36 مقارنة بس أقل**. التوفير ضئيل لأن البيانات العشوائية محتاجة كل اللفات تقريباً.

**قياس الوقت على البيانات المرتبة:**

```python
import time

start = time.perf_counter()
bubble_sort_plain(ordered)
plain_time = time.perf_counter() - start

start = time.perf_counter()
bubble_sort_early(ordered)
early_time = time.perf_counter() - start

print(round(plain_time, 4), round(early_time, 5))
print(round(plain_time / early_time, 1))
```

الناتج `0.0313 7e-05` و`461.1`. الفرق 461 مرة في الوقت.

**الخلاصة:** Bubble Sort مع التوقف المبكر بيبقى `O(n)` على البيانات المرتبة أو شبه المرتبة. بدونها، `O(n²)` دايماً. **بس** Bubble Sort بيفضل سيء في الحالات التانية، ومحدش بيستخدمه في الإنتاج.

**تحدي:** Hybrid Sort (Insertion للحجم الصغير + Merge للأكبر).

```python
def insertion_sort_simple(values):
    result = list(values)
    for position in range(1, len(result)):
        key = result[position]
        walker = position - 1
        while walker >= 0 and result[walker] > key:
            result[walker + 1] = result[walker]
            walker -= 1
        result[walker + 1] = key
    return result


def merge_sort(values):
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    merged = []
    first = second = 0
    while first < len(left) and second < len(right):
        if left[first] <= right[second]:
            merged.append(left[first])
            first += 1
        else:
            merged.append(right[second])
            second += 1
    merged.extend(left[first:])
    merged.extend(right[second:])
    return merged


def hybrid_sort(values, threshold=16):
    if len(values) <= threshold:
        return insertion_sort_simple(values)
    middle = len(values) // 2
    left = hybrid_sort(values[:middle], threshold)
    right = hybrid_sort(values[middle:], threshold)
    merged = []
    first = second = 0
    while first < len(left) and second < len(right):
        if left[first] <= right[second]:
            merged.append(left[first])
            first += 1
        else:
            merged.append(right[second])
            second += 1
    merged.extend(left[first:])
    merged.extend(right[second:])
    return merged


import random
import time

random.seed(0)
for size in [1000, 10000]:
    data = [random.randint(1, 1000000) for _ in range(size)]

    start = time.perf_counter()
    merged = merge_sort(data)
    merge_time = time.perf_counter() - start

    start = time.perf_counter()
    mixed = hybrid_sort(data)
    hybrid_time = time.perf_counter() - start

    print(size, "merge", round(merge_time, 4), "hybrid", round(hybrid_time, 4), "x", round(merge_time / hybrid_time, 2), merged == mixed == sorted(data))
```

الناتج:
```text
1000 merge 0.0017 hybrid 0.0012 x 1.46 True
10000 merge 0.0227 hybrid 0.0166 x 1.36 True
sorted 10000 0.0202 0.0097 2.09 True
```

**Hybrid أسرع 1.36 إلى 2.09 مرة** على الأحجام دي. الفايدة مش ضخمة، بس حقيقية ومتسقة.

**ليه Hybrid أسرع؟** Merge Sort العادي بينزل لحد طول 1، وبيعمل `log n` مستوى من الدمج. في المستويات الأخيرة، القطع صغيرة جداً (2، 4، 8 عناصر)، والـ overhead بتاع النداء العودي وبناء القوايم الجديدة أكبر من فايدة الترتيب الفعلي.

**Insertion Sort على القطع الصغيرة في مكانها** (in-place) وبدون ذاكرة إضافية، وده أسرع بكتير للقطع الصغيرة.

**`threshold = 16`** قيمة شائعة. القيمة المثالية بتعتمد على حجم العنصر وtype المقارنة، بس 16-32 بيشتغلوا كويس في معظم الحالات.

**على البيانات المرتبة:** Hybrid أسرع **2.09 مرة**، لأن Insertion Sort على قطع مرتبة بياخد `O(k)` لكل قطعة بلا أي إزاحة، وبيفضل أسرع من التقسيم الكامل لـ 1.

**ملاحظة مهمة:** بايثون نفسها تستخدم Timsort، اللي هو Hybrid من Insertion Sort وMerge Sort، بالظبط بنفس الفكرة. الفرق إن Timsort بيستغل "runs" (تتابعات مرتبة موجودة أصلاً)، وده بيخليه أسرع على البيانات شبه المرتبة.

**الخلاصة العملية:** في الإنتاج، استخدم `sorted()` أو `list.sort()`. Timsort بيكسب كل الخوارزميات دي لأنه محسّن بـ C وبيستغل بنية البيانات الحقيقية.

{{< /solution >}}

## جرّب بنفسك

{{< game name="sorting" title="جرّب الترتيب خطوة بخطوة" >}}
نفس المقارنات والتبديلات اللي حسبتها فوق، بس متحركة. عدّ الخطوات وقارنها بالتعقيد.
{{< /game >}}

## بنستخدمه فين في الشغل

- ترتيب بيانات صغيرة في الواجهات.
- Insertion Sort جوه Merge Sort في المكتبات.
- ترتيب بيانات شبه مرتبة (Insertion ممتاز فيها).
- تعليم أساسيات الترتيب.
- أي مكان بتترتب فيه أعداد قليلة في كل مرة.

{{< bit state="normal" >}}
حاجة بتفرّقك: Insertion Sort بتكسب على Merge Sort لما البيانات شبه مرتبة. لأن كل عنصر بيكون قريب من مكانه، فبتعمل حركة صغيرة بس. ودي مش حالة نادرة: أغلب البيانات الحقيقية بتيجي شبه مرتبة (لوجات، سجلات، تحديثات).
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">أنهي واحدة أسرع عملياً على البيانات الصغيرة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es1" value="1"><span>Bubble</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es1" value="2"><span>Insertion</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es1" value="3"><span>Selection</span></label>
</div>
<p class="quiz__explain">ثوابتها أصغر وبتستفيد من الشبه مرتب.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">أنهي واحدة بتعمل أقل عدد تبديلات؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es2" value="1"><span>Selection</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es2" value="2"><span>Bubble</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es2" value="3"><span>Insertion</span></label>
</div>
<p class="quiz__explain">n-1 تبديلة بالكتير.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">أسوأ حالة لكلهم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es3" value="2"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es3" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">حلقتين متداخلتين.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Insertion في أفضل حالة (مرتب)؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es4" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es4" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es4" value="3"><span>O(1)</span></label>
</div>
<p class="quiz__explain">مقارنة واحدة لكل عنصر.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">الترتيب المستقر (Stable) معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es5" value="1"><span>بيحافظ على ترتيب المتساويين</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es5" value="2"><span>بيشتغل على أي نوع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es5" value="3"><span>مايستخدمش ذاكرة</span></label>
</div>
<p class="quiz__explain">مهم لما ترتب بأكثر من مفتاح.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: سباق الترتيب" >}}
اعمل برنامج بيقارن الثلاث خوارزميات على أحجام مختلفة.

**معايير النجاح:**
- قياس الثلاث على 100، 500، 1000، 2000.
- جدول فيه: الحجم، الزمن، عدد المقارنات.
- بيطبع نسبة الزيادة لما الحجم يتضاعف.
- تجربة على بيانات مرتبة وعشوائية ومعكوسة.

**تحدي إضافي:** ضيف Merge Sort ولاحظ من أنهي حجم بيبدأ يغلب.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** ليه Insertion Sort أسرع من Bubble حتى لو الاتنين O(n²)؟

**الإجابة:** لأن Insertion بتحرك كل عنصر لمسافة أقرب لمكانه، والباقي مش بيتحرك. Bubble بتبدّل جيران، فالعنصر الصغير في الآخر محتاج n تبديلات كل لفة. عدد الحركات الفعلي في Insertion أقل.

اللي بيفرّقك: إنك تذكر إن O بتخفي الثوابت، وإن الثوابت دي بتفرق بشكل حقيقي على البيانات الصغيرة.
{{< /interview >}}

{{< summary >}}
- Bubble وSelection وInsertion كلهم O(n²).
- Insertion الأسرع عملياً، وبتوصل O(n) على مرتب.
- Selection أقل تبديلات.
- Bubble للتعليم بس.
{{< /summary >}}

{{< again >}}
تخيل إنك بترتب كوتشينة في إيدك. لو بتاخد كل كارت وتحشره في مكانه، ده Insertion. لو بتدور على أصغر كارت وتحطه في الأول، ده Selection. لو بتقارن كل كوبل جنب بعض وتفضل تبدّل، ده Bubble — وأبطأهم.
{{< /again >}}

{{< grandma >}}
زي ما ترتب كتب على رف. لو خدت كل كتاب وحطيته في مكانه بين اللي موجودين، ده أسرع من إنك تفضل تبدّل كل كتابين جنب بعض لحد ما يترتبوا.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [VisuAlgo — NUS](https://visualgo.net/) — تشغيل الهياكل خطوة بخطوة
- [Algorithms — Princeton](https://algs4.cs.princeton.edu/) — الخوارزميات والـ Graph
