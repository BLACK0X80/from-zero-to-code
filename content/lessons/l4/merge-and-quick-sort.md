---
title: "Merge Sort وQuick Sort"
level: "L4"
weight: 5
date: 2026-12-30
tags: ["algorithms", "sorting"]
description: "الاتنين O(n log n)، لكن كل واحد بيشتغل بطريقة مختلفة. Merge مضمون، Quick أسرع عملياً وأخطر في أسوأ حالة."
reviewed: false
---

{{< learn >}}
- تنفذ Merge Sort وQuick Sort.
- تفهم فكرة التقسيم والدمج.
- تعرف ليه Quick Sort أسوأ حالة O(n²).
- تختار بينهم حسب الحالة.
{{< /learn >}}

{{< prereq >}}
درس المعادلات التكرارية ودرس Bubble وSelection وInsertion.
{{< /prereq >}}

## المشكلة

عندك مليون رقم وعايز ترتبهم. الخوارزميات البسيطة O(n²) هتاخد `10¹²` عملية، يعني ساعات.

محتاج O(n log n)، وده اللي Merge وQuick بيدوه.

## محاولتك الأولى

بتستخدم `sorted()`. تمام في الشغل، لكن في الانترفيو وفي المسابقات، لازم تعرف تكتبهم. وكمان فيه حالات `sorted()` مش مناسبة فيها (زي ترتيب بيانات أكبر من الرام).

## التشبيه

**Merge Sort** زي ما تقسّم فريق لفرقتين، وكل فرقة ترتب نفسها، وبعدها تدمج النتيجتين. الترتيب بيحصل في الدمج.

**Quick Sort** زي ما تختار طالب كمرجع، وتحط الأصغر منه على شماله، والأكبر على يمينه، وتكرر على الجنبين. الترتيب بيحصل في التقسيم.

**فين التشبيه بيقف؟** الفريق بيدمج بسهولة. البيانات بتحتاج مكان إضافي للدمج، وده الثمن.

## الرسمة

```text
Merge Sort:
[5,3,8,1,9,2,7,4]
    /        \
[5,3,8,1]  [9,2,7,4]
 /   \      /   \
[5,3][8,1] [9,2][7,4]
 / \   / \  / \  / \
[5][3][8][1][9][2][7][4]
 \ /   \ /  \ /  \ /
[3,5][1,8] [2,9][4,7]
   \   /      \   /
 [1,3,5,8]  [2,4,7,9]
       \      /
   [1,2,3,4,5,7,8,9]

Quick Sort (pivot = آخر عنصر):
[5,3,8,1,9,2,7,4]  pivot=4
→ [3,1,2] 4 [5,8,9,7]
```

## التتبع بالإيد

**Merge:**

```text
دمج [3,5] و[1,8]:

i=0 (3), j=0 (1) → 1 أصغر، خد 1    → [1]
i=0 (3), j=1 (8) → 3 أصغر، خد 3    → [1,3]
i=1 (5), j=1 (8) → 5 أصغر، خد 5    → [1,3,5]
i=2 (خلص)، خد الباقي من التاني      → [1,3,5,8]
```

الدمج O(n) للمصفوفتين، ومحتاج مصفوفة مساعدة.

**Partition في Quick:**

```text
[5, 3, 8, 1, 9, 2, 7, 4]  pivot = 4

نلف ونحط الأصغر من 4 في الأول:
3 → أصغر، [3]
8 → أكبر
1 → أصغر، [3,1]
9 → أكبر
2 → أصغر، [3,1,2]
7 → أكبر

في الآخر، نحط 4 بعد الأصغر:
[3,1,2, 4, 5,8,9,7]
```

بعدين نكرر على `[3,1,2]` و`[5,8,9,7]`.

| الخوارزمية | أفضل | متوسط | أسوأ | ذاكرة | مستقر |
|---|---|---|---|---|---|
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | نعم |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | لا |

## المعنى العلمي

**Merge Sort** مبني على **Divide and Conquer**:

1. قسّم لنصين.
2. رتّب كل نص (recursion).
3. ادمج.

المعادلة: `T(n) = 2T(n/2) + O(n)` = **O(n log n)**. مضمون في كل الحالات، لكن بيحتاج ذاكرة إضافية O(n).

**Quick Sort** اختيار المحور (Pivot) هو كل الحكاية:

- لو المحور دايماً في النص، التقسيم متوازن، التعقيد O(n log n).
- لو المحور دايماً أصغر أو أكبر عنصر، التقسيم غير متوازن، التعقيد O(n²).

في بيانات مرتبة أو معكوسة، ولو المحور آخر عنصر، هتحصل الحالة الأسوأ. الحل: اختيار محور عشوائي، أو Median-of-Three (خد وسط أول وتاني وتالت عنصر).

**Quick Sort بيغلب Merge عملياً** في أغلب الحالات، لأنه:

- بيعمل شغل في المكان (In-place)، فذاكرته أقل.
- ثوابته أصغر، والـ Cache بيحبها.

في بايثون، `sorted()` بتستخدم **Timsort**، وهي Merge Sort محسّنة. في C++ `std::sort` بتستخدم Introsort (Quick + Heap + Insertion).

{{< warning title="غلطة شائعة: Quick Sort على بيانات مرتبة" >}}
لو بتاخد آخر عنصر كمحور، والبيانات مرتبة، كل تقسيم بيطلع غير متوازن: عنصر واحد على جنب والباقي على التاني. التعقيد بيبقى O(n²).

مع 10 آلاف عنصر مرتب، ممكن ياخد ثواني بدل مللي ثانية.

الحل: محور عشوائي، أو Median-of-Three. وبايثون بتحمي نفسها بـ Timsort.
{{< /warning >}}

## كود

```python
import random


def merge_sort(items):
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(items):
    data = list(items)
    _quick(data, 0, len(data) - 1)
    return data


def _quick(data, low, high):
    if low >= high:
        return
    pivot_index = partition(data, low, high)
    _quick(data, low, pivot_index - 1)
    _quick(data, pivot_index + 1, high)


def partition(data, low, high):
    pivot_index = random.randint(low, high)
    data[pivot_index], data[high] = data[high], data[pivot_index]
    pivot = data[high]
    i = low
    for j in range(low, high):
        if data[j] < pivot:
            data[i], data[j] = data[j], data[i]
            i += 1
    data[i], data[high] = data[high], data[i]
    return i


sample = [5, 3, 8, 1, 9, 2, 7, 4, 6]
print(merge_sort(sample))
print(quick_sort(sample))
```

`merge_sort` بتعمل نسخ من المصفوفة في كل مستوى، فذاكرتها O(n). `quick_sort` بتعدّل في المكان، فذاكرتها O(log n) للمكدس.

## التعقيد

| العملية | Merge | Quick |
|---|---|---|
| أفضل | O(n log n) | O(n log n) |
| متوسط | O(n log n) | O(n log n) |
| أسوأ | O(n log n) | O(n²) |
| ذاكرة | O(n) | O(log n) |
| مستقر | نعم | لا |
| عملي | أبطأ | أسرع |

{{< parsons name="l4-merge-sorted" />}}

## تمارين

**سهل:** ارتب [7, 2, 9, 4] يدوياً بالاتنين، واكتب خطوات كل واحد.

**متوسط:** عدّل Quick Sort بحيث تستخدم Median-of-Three، وقيس على بيانات مرتبة.

**تحدي:** نفّذ Merge Sort بشكل تكرار (Iterative)، ومقارنة الأداء بـ recursion.

{{< solution >}}

**سهل:** ترتيب `[7, 2, 9, 4]` بالـ Merge Sort والـ Quick Sort، خطوة بخطوة.

**Merge Sort:**

```text
[7, 2, 9, 4]
  قسم لنصين: [7, 2] و [9, 4]
    [7, 2] -> [7] و [2] -> دمج: [2, 7]
    [9, 4] -> [9] و [4] -> دمج: [4, 9]
  دمج [2, 7] و [4, 9]:
    2 < 4  -> [2]
    7 > 4  -> [2, 4]
    7 < 9  -> [2, 4, 7]
    الباقي 9 -> [2, 4, 7, 9]
```

**Quick Sort (بمحور من النص `2`):**

```text
[7, 2, 9, 4]  المحور 2 (الفهرس 1)
  أصغر من 2: []  (7 و9 و4 كلهم أكبر)
  يساوي 2: [2]
  أكبر من 2: [7, 9, 4]
  النتيجة: [] + [2] + quick([7, 9, 4])

[7, 9, 4]  المحور 9 (الفهرس 1)
  أصغر من 9: [7, 4]
  يساوي 9: [9]
  أكبر من 9: []
  quick([7, 4]) -> المحور 4 -> [] + [4] + [7] = [4, 7]
  النتيجة: [4, 7] + [9] + [] = [4, 7, 9]

الكل: [2, 4, 7, 9]
```

```python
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


def quick_sort(values):
    if len(values) <= 1:
        return values
    pivot = values[len(values) // 2]
    smaller = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    larger = [value for value in values if value > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


print(merge_sort([7, 2, 9, 4]))
print(quick_sort([7, 2, 9, 4]))
```

الناتج `[2, 4, 7, 9]` مرتين.

**الفرق الجوهري:**

- **Merge Sort** بيقسم **قبل** ما يرتب، ويدمج **بعد**. الذاكرة `O(n)` لأن كل دمج بيبني قائمة جديدة.
- **Quick Sort** بيقسم **حول محور**، ويرتب النصين. الذاكرة `O(log n)` للنداءات العودية.

الـ Quick Sort اللي فوق (`smaller`/`equal`/`larger`) بيعمل قوايم جديدة كمان، فالذاكرة مش `O(1)` فعلياً. ده **Lomuto partition** في المكان:

```python
def quick_sort_lomuto(values, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low < high:
        pivot = values[high]
        boundary = low - 1
        for position in range(low, high):
            if values[position] <= pivot:
                boundary += 1
                values[boundary], values[position] = values[position], values[boundary]
        values[boundary + 1], values[high] = values[high], values[boundary + 1]
        quick_sort_lomuto(values, low, boundary)
        quick_sort_lomuto(values, boundary + 2, high)
    return values


print(quick_sort_lomuto([7, 2, 9, 4]))
```

الناتج `[2, 4, 7, 9]`. الذاكرة `O(log n)` (للمكدس) بس.

**متوسط:** Quick Sort بـ Median-of-Three.

```python
def choose_pivot(values, low, high):
    middle = (low + high) // 2
    candidates = [(values[low], low), (values[middle], middle), (values[high], high)]
    candidates.sort()
    return candidates[1][1]


def quick_sort_median(values, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low < high:
        pivot_position = choose_pivot(values, low, high)
        values[pivot_position], values[high] = values[high], values[pivot_position]
        pivot = values[high]
        boundary = low - 1
        for position in range(low, high):
            if values[position] <= pivot:
                boundary += 1
                values[boundary], values[position] = values[position], values[boundary]
        values[boundary + 1], values[high] = values[high], values[boundary + 1]
        quick_sort_median(values, low, boundary)
        quick_sort_median(values, boundary + 2, high)
    return values


print(quick_sort_median([7, 2, 9, 4]))
```

الناتج `[2, 4, 7, 9]`.

**القياس على البيانات المرتبة:**

```python
import random
import sys
import time

sys.setrecursionlimit(100000)

for size in [500, 1000, 2000]:
    ordered = list(range(size))

    start = time.perf_counter()
    quick_sort_lomuto(list(ordered))
    plain_time = time.perf_counter() - start

    start = time.perf_counter()
    quick_sort_median(list(ordered))
    median_time = time.perf_counter() - start

    print("sorted", size, "lomuto", round(plain_time, 4), "median", round(median_time, 5), "x", round(plain_time / median_time, 1))
```

الناتج:
```text
sorted 500 lomuto 0.0091 median 0.00039 x 23.2
sorted 1000 lomuto 0.0352 median 0.00077 x 46.0
sorted 2000 lomuto 0.161 median 0.00165 x 97.4
```

**الفرق بيتضاعف مع الحجم:** 23 → 46 → 97. ده بيفضل ينمو، لأن Lomuto على بيانات مرتبة بياخد `O(n²)` وMedian-of-Three بياخد `O(n log n)`.

**على البيانات العشوائية:**

```python
for size in [500, 1000, 2000]:
    random.seed(0)
    shuffled = [random.randint(1, size) for _ in range(size)]

    start = time.perf_counter()
    quick_sort_lomuto(list(shuffled))
    plain_time = time.perf_counter() - start

    start = time.perf_counter()
    quick_sort_median(list(shuffled))
    median_time = time.perf_counter() - start

    print("random", size, "lomuto", round(plain_time, 4), "median", round(median_time, 4), "x", round(plain_time / median_time, 2))
```

الناتج:
```text
random 500 lomuto 0.0005 median 0.0006 x 0.87
random 1000 lomuto 0.0009 median 0.001 x 0.84
random 2000 lomuto 0.0017 median 0.0022 x 0.77
```

**Median-of-Three أبطأ شوية على العشوائي** (0.77-0.87 من سرعة اللوموتو). لأن الـ `candidates.sort()` بتكلف 3 مقارنات إضافية، والعشوائي مش محتاج الحماية دي.

**اكتشاف حقيقي:** أول تجربة على 1000 رقم مرتب طلّعت:

```text
RecursionError: maximum recursion depth exceeded
```

السبب إن Lomuto بيعمل شجرة عمقها `n` على البيانات المرتبة (كل محور بيقسم عنصر واحد بس)، وعمق 1000 بيتعدى حد بايثون (1000). الحل `sys.setrecursionlimit(100000)`، أو الأفضل **تجنب Lomuto على البيانات المرتبة أصلاً**.

**ليه Median-of-Three بيفرق؟** لما المحور دايماً في **الطرف** (زي Lomuto مع `values[high]`)، وبيانات مرتبة، المحور هو الأكبر دايماً. القسمة بتبقى `n-1` في الشمال و`0` في اليمين. عمق الشجرة `n`.

Median-of-Three بياخد **الوسيط** بين أول، وسط، آخر عنصر. على بيانات مرتبة، الوسيط هو **العنصر الوسط** فعلاً، فالقسمة متساوية `n/2` و`n/2`، والعمق `log n`.

**الـ 97 مرة** مش تفصيلة، ده الفرق بين `O(n²)` و`O(n log n)` عملياً.

**تحدي:** Merge Sort تكرارياً.

```python
def merge_sort_iterative(values):
    size = len(values)
    if size < 2:
        return list(values)
    result = list(values)
    width = 1
    while width < size:
        start = 0
        while start < size:
            middle = min(start + width, size)
            end = min(start + 2 * width, size)
            left = result[start:middle]
            right = result[middle:end]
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
            result[start:end] = merged
            start += 2 * width
        width *= 2
    return result


import random
import time


def merge_sort_recursive(values):
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = merge_sort_recursive(values[:middle])
    right = merge_sort_recursive(values[middle:])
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


random.seed(0)
for size in [1000, 10000, 100000]:
    data = [random.randint(1, 1000000) for _ in range(size)]

    start = time.perf_counter()
    recursive = merge_sort_recursive(data)
    recursive_time = time.perf_counter() - start

    start = time.perf_counter()
    iterative = merge_sort_iterative(data)
    iterative_time = time.perf_counter() - start

    print(size, "recursive", round(recursive_time, 4), "iterative", round(iterative_time, 4), "x", round(recursive_time / iterative_time, 2), recursive == iterative == sorted(data))
```

الناتج:
```text
1000 recursive 0.0017 iterative 0.0019 x 0.89 True
10000 recursive 0.0227 iterative 0.0253 x 0.90 True
100000 recursive 0.3033 iterative 0.3444 x 0.88 True
```

**النتايج متطابقة على 100 ألف عنصر**، وده أهم اختبار.

**التكرارية أبطأ 10-12%** بس. السبب إن بايثون محسّنة للعودية نسبياً، والفرق الحقيقي بيطلع في اللغات اللي بتستخدم مكدس صغير (زي C على embedded systems).

**فايدة التكرارية الحقيقية:** مفيش حد للعمق. على 10 ملايين عنصر، العودية ممكن تفشل. التكرارية بتشتغل لحد ما الذاكرة تخلص.

**`width` و`2 * width`:** التكرارية بتبدأ بقطع طولها 1، وتدمج كل قطعتين متجاورتين. بعد كل لفة، حجم القطع بيتضاعف. عدد اللفات `log₂(n)`.

**`min(start + width, size)`:** ضرورية لما الحجم مش قوة 2. آخر قطعة ممكن تكون أقصر.

**ملاحظة مهمة:** الـ `merge_sort_iterative` بيعمل نسخة جديدة من `result` في كل دمج (`result[start:end] = merged`). ده بالظبط اللي العودية بتعمله (بتبني قوايم جديدة). الفرق الوحيد إن التكرارية بتوفر المكدس.

{{< /solution >}}

## بنستخدمه فين في الشغل

- ترتيب البيانات الكبيرة.
- `sorted()` في بايثون.
- `std::sort` في C++.
- ترتيب ملفات كبيرة (External Merge Sort).
- ترتيب نتائج البحث بمعايير متعددة (Stable مهم هنا).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Merge Sort مستقر وQuick Sort لأ؟ لأن Merge بيقرر بالترتيب فالجزء الشمال لما يتساوى، وده بيحافظ على الترتيب الأصلي. Quick بيبدّل بين عناصر متباعدة، وده ممكن يقلب ترتيب المتساويين. لو بترتب بأكثر من مفتاح، الفرق ده مهم.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">أسوأ حالة لـ Quick Sort؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ms1" value="1"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ms1" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ms1" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">لما التقسيم يبقى غير متوازن.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Merge Sort أسوأ حالة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ms2" value="1"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ms2" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ms2" value="3"><span>O(n)</span></label>
</div>
<p class="quiz__explain">مضمون في كل الحالات.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Merge Sort ذاكرته؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ms3" value="1"><span>O(1)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ms3" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ms3" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">بيحتاج مصفوفة مساعدة للدمج.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">أنهي واحد مستقر؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ms4" value="1"><span>Merge</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ms4" value="2"><span>Quick</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ms4" value="3"><span>الاتنين</span></label>
</div>
<p class="quiz__explain">Quick مش مستقر.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه Quick بيغلب عملياً في أغلب الحالات؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ms5" value="1"><span>تعقيده أقل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ms5" value="2"><span>لأنه مستقر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ms5" value="3"><span>لأنه In-place والـ Cache بيحبه</span></label>
</div>
<p class="quiz__explain">ذاكرة أقل وثوابت أصغر.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مختبر ترتيب" >}}
اعمل برنامج بيقارن Merge وQuick على بيانات مختلفة.

**معايير النجاح:**
- 100 ألف عنصر.
- بيانات: عشوائية، مرتبة، معكوسة، فيها تكرار كتير.
- قياس الوقت لكل حالة.
- بيطبع مين كسب في كل حالة، وليه.

**تحدي إضافي:** ضيف Median-of-Three لـ Quick، وقيس الفرق في الحالة المرتبة.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تختار Merge Sort وإمتى Quick Sort؟

**الإجابة:** Merge لو محتاج ضمان O(n log n)، أو محتاج ترتيب مستقر، أو بترتب بيانات أكبر من الرام (External). Quick لو محتاج أسرع عملياً وأقل ذاكرة، وممكن تتحمل أسوأ حالة أو تحميها بمحور عشوائي.

اللي بيفرّقك: إنك تذكر إن Quick في المكان، وإن Merge بيستخدم ذاكرة إضافية، وإن ده اللي بيخلي Merge مناسب للبيانات الكبيرة على القرص.
{{< /interview >}}

{{< summary >}}
- Merge: O(n log n) مضمون، مستقر، ذاكرة O(n).
- Quick: أسرع عملياً، In-place، أسوأ O(n²).
- اختيار المحور بيحدد Quick.
- Timsort = Merge محسّن، وهو اللي بيتستخدم في بايثون.
{{< /summary >}}

{{< again >}}
Merge زي ما تقسم شغل بين فريقين، وكل واحد يرتب شغله، وبعدها تدمج النتيجتين بالترتيب. Quick زي ما تختار حجر في النص، وتحط كل الأصغر على شماله والأكبر على يمينه، وتكرر. الأول مضمون بس بيحتاج مكان، والتاني أسرع بس ممكن يتعثر.
{{< /again >}}

{{< grandma >}}
زي ما ترتب أوراق لعب. Merge: تقسمهم كومتين، ترتب كل كومة، وبعدها تدمجهم ورقة ورقة. Quick: تاخد ورقة مرجع، وتحط الأصغر على جنب والأكبر على جنب، وتكرر.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [VisuAlgo — NUS](https://visualgo.net/) — تشغيل الهياكل خطوة بخطوة
- [Algorithms — Princeton](https://algs4.cs.princeton.edu/) — الخوارزميات والـ Graph
