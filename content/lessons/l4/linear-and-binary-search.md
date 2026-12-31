---
title: "البحث الخطي والثنائي"
level: "L4"
weight: 2
date: 2026-12-30
tags: ["algorithms", "search"]
description: "البحث الخطي بيلف على كل حاجة. البحث الثنائي بيقصّ النص كل مرة، بس بشرط واحد: البيانات لازم تكون مرتبة."
reviewed: false
---

{{< learn >}}
- تنفذ البحث الخطي والثنائي.
- تفهم شرط الترتيب في البحث الثنائي.
- تعرف أشهر 3 باجات في البحث الثنائي.
- تحسب الحدود وتتجنب الحلقات اللانهائية.
{{< /learn >}}

{{< prereq >}}
درس Big O.
{{< /prereq >}}

## المشكلة

عندك دفتر تليفونات فيه 100 ألف اسم مرتب. عايز تلاقي اسم. بتلف من الأول؟ ده 50 ألف مقارنة في المتوسط.

لو الدفتر مرتب، تقدر تفتح في النص، وتقرر تروح يمين ولا شمال. في 17 مقارنة، بتوصل.

## محاولتك الأولى

```python
def search(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1
```

ده البحث الخطي. صح، بس بطيء. والبحث الثنائي أسرع بكتير، بس ليه شرط: البيانات مرتبة.

## التشبيه

البحث الخطي زي ما تدوّر على كلمة في كتاب صفحة صفحة. البحث الثنائي زي ما تفتح في النص، وتقرر.

**فين التشبيه بيقف؟** الكتاب مش مرتب بالضرورة. البحث الثنائي مابيشتغلش على كتاب غير مرتب، ولو جربت، هتوصل لنتيجة غلط.

## الرسمة

```text
البحث الثنائي عن 7 في [1,3,5,7,9,11,13]

[1,3,5,7,9,11,13]   low=0, high=6, mid=3 → 7 صح

البحث عن 11:
[1,3,5,7,9,11,13]   mid=3 → 7 أصغر، low=4
[9,11,13]           mid=5 → 11 صح

3 خطوات
```

## التتبع بالإيد

**البحث الخطي:**

| العنصر | المقارنات |
|---|---|
| الأول | 1 |
| الأخير | n |
| المتوسط | n/2 |

التعقيد **O(n)**.

**البحث الثنائي:**

```text
low = 0
high = n - 1

while low <= high:
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

return -1
```

كل خطوة بتقصّ النطاق للنص. عدد الخطوات = `log₂(n)`.

| n | مقارنات البحث الثنائي |
|---|---|
| 10 | 4 |
| 100 | 7 |
| 1000 | 10 |
| مليون | 20 |
| مليار | 30 |

**أشهر 3 باجات:**

1. **`mid = (low + high) // 2`** بيعمل Overflow في لغات زي C لو الأرقام كبيرة. الحل: `low + (high - low) // 2`.
2. **`while low < high`** بدل `<=` بيخلي العنصر الأخير مش بيتفحص.
3. **`low = mid`** بدل `low = mid + 1` بيعمل حلقة لانهائية لو النطاق فيه عنصرين.

{{< fade name="binary-search-trace" />}}

## المعنى العلمي

البحث الثنائي بيشتغل على أي **فضاء مرتب**، مش بس مصفوفة. ده بيشمل:

- مصفوفة مرتبة.
- دالة رتيبة (Monotonic Function).
- إجابة ممكنة في نطاق (Binary Search on Answer).

**الشرط الأساسي:** خاصية الرتابة. لازم تقدر تقول «كل اللي على الشمال أصغر، وكل اللي على اليمين أكبر». لو الخاصية دي مش موجودة، البحث الثنائي بيغلط.

في بايثون، `bisect` بتوفر البحث الثنائي على قوائم مرتبة:

```python
import bisect

items = [1, 3, 5, 7, 9]
index = bisect.bisect_left(items, 7)
```

`bisect_left` بترجع أول مكان ينفع تحط فيه القيمة، وده مفيد للإدخال والحفاظ على الترتيب.

{{< warning title="غلطة شائعة: البحث الثنائي على غير مرتب" >}}
لو المصفوفة مش مرتبة، البحث الثنائي بيرجع نتيجة غلط، مش خطأ. وده أخطر.

```python
items = [5, 1, 9, 3, 7]
print(binary_search(items, 9))
```

ممكن ترجع -1، وممكن ترجع مكان غلط. مفيش استثناء، فالباج بيفضل مستخبي.

القاعدة: قبل أي بحث ثنائي، اسأل «متأكد إنها مرتبة؟». ولو مش متأكد، رتّب (وكلفة الترتيب O(n log n)).
{{< /warning >}}

## كود

```python
def linear_search(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_first(items, target):
    low = 0
    high = len(items) - 1
    answer = -1
    while low <= high:
        mid = low + (high - low) // 2
        if items[mid] == target:
            answer = mid
            high = mid - 1
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return answer


def binary_search_last(items, target):
    low = 0
    high = len(items) - 1
    answer = -1
    while low <= high:
        mid = low + (high - low) // 2
        if items[mid] == target:
            answer = mid
            low = mid + 1
        elif items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return answer


data = sorted([5, 1, 9, 3, 7, 9, 2])
print(data)
print(linear_search(data, 9))
print(binary_search(data, 9))
print(binary_search_first(data, 9), binary_search_last(data, 9))
print(binary_search(data, 4))
```

`binary_search_first` و`binary_search_last` مهمين لما فيه تكرار. البحث العادي بيرجع أي واحدة، ومش مضمون أي واحدة.

{{< trace name="binary-search" />}}

## التعقيد

| الطريقة | الوقت | الشرط |
|---|---|---|
| خطي | O(n) | مفيش |
| ثنائي | O(log n) | مرتب |
| ترتيب + ثنائي | O(n log n) + O(log n) | مرة واحدة |

لو هتبحث مرة واحدة بس، البحث الخطي أنسب (مش محتاج ترتيب). لو هتبحث كتير، الترتيب بيستاهل.

{{< parsons name="l4-binary-search" />}}

## تمارين

**سهل:** نفّذ البحث الثنائي على مصفوفة فيها 1 لـ 100000، ولاقي 77777.

**متوسط:** عدّ كام مرة القيمة بتظهر في مصفوفة مرتبة، في O(log n).

**تحدي:** لاقي أصغر عنصر أكبر من قيمة معينة (Lower Bound) في مصفوفة مرتبة، في O(log n).

{{< solution >}}

**سهل:** البحث الثنائي عن `77777` في `1..100000`.

```python
import math


def binary_search(numbers, target):
    low = 0
    high = len(numbers) - 1
    steps = 0
    while low <= high:
        steps += 1
        middle = (low + high) // 2
        if numbers[middle] == target:
            return middle, steps
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1, steps


data = list(range(1, 100001))
print(binary_search(data, 77777))
print(math.ceil(math.log2(100000)))
```

الناتج `(77776, 16)` و`17`.

**الرقم `77777` موجود في الفهرس `77776`**، لأن القائمة بتبدأ من 1 (فالعنصر `n` في الفهرس `n-1`).

**عدد الخطوات 16.** الحد النظري `log₂(100000) ≈ 16.6`، يعني `17` خطوة كحد أقصى. الكود عمل 16، وده ضمن الحد.

**المقارنة بالبحث الخطي:** البحث الخطي هيعمل **77777** مقارنة للوصول لنفس العنصر. البحث الثنائي عمل **16**. الفرق حوالي **4861 مرة**.

**ليه البحث الثنائي بيشتغل؟** القائمة مرتبة، فالفحص عند `middle` بيستبعد **نص** القائمة. لو العنصر أكبر من `numbers[middle]`، أكيد في النص اليمين (لأن كل الشمال أصغر). ده بيقلل المساحة لنصها في كل خطوة.

**`high = len(numbers) - 1` مش `len(numbers)`:** لو خليتها `len`، `numbers[middle]` ممكن تطلع `IndexError` لما `middle == len`. النسخة اللي بتستخدم `high = len(numbers)` شغالة بس لو الشرط `low < high` والـ `middle` مش بيطلع برة.

**متوسط:** عدّ تكرارات قيمة في مصفوفة مرتبة في `O(log n)`.

```python
import bisect


def count_occurrences(numbers, target):
    left = bisect.bisect_left(numbers, target)
    right = bisect.bisect_right(numbers, target)
    return right - left


sample = [1, 2, 2, 2, 3, 4, 4, 5]
print(count_occurrences(sample, 2))
print(count_occurrences(sample, 4))
print(count_occurrences(sample, 9))
print(count_occurrences(sample, 1))
```

الناتج:
```text
3
2
0
1
```

**التحقق:** `2` بيظهر 3 مرات (الفهارس 1، 2، 3). `4` مرتين (5، 6). `9` مش موجود، صفر. `1` مرة واحدة.

**إزاي `bisect` بيشتغل؟**

- `bisect_left(numbers, 2)` بيدي **أول** فهرس ممكن تحط فيه `2` بحيث تفضل القائمة مرتبة. لـ `[1,2,2,2,3,...]` هو `1`.
- `bisect_right(numbers, 2)` بيدي **آخر** فهرس ممكن تحط فيه `2`. هو `4` (بعد آخر `2`).
- الفرق `4 - 1 = 3` هو عدد التكرارات.

**الفرق بين `left` و`right`:** `left` بيرجع أول موضع **لا يقل** عن `target`. `right` بيرجع أول موضع **أكبر** من `target`. على عناصر متساوية، `right` بيتخطاهم.

**من غير `bisect`:**

```python
def count_manual(numbers, target):
    def lower():
        low = 0
        high = len(numbers)
        while low < high:
            middle = (low + high) // 2
            if numbers[middle] < target:
                low = middle + 1
            else:
                high = middle
        return low

    def upper():
        low = 0
        high = len(numbers)
        while low < high:
            middle = (low + high) // 2
            if numbers[middle] <= target:
                low = middle + 1
            else:
                high = middle
        return low

    return upper() - lower()


print(count_manual(sample, 2), count_manual(sample, 4), count_manual(sample, 9))
```

الناتج `3 2 0`. مطابق.

**الفرق الوحيد بين `lower` و`upper`:** الشرط `numbers[middle] < target` مقابل `numbers[middle] <= target`. علامة `=` وحدة بتفرق بين "أول موضع ممكن" و"آخر موضع ممكن".

**`high = len(numbers)` مش `len - 1`:** في النمط ده، `high` هو فهرس **بعد** آخر عنصر ممكن. الـ `while low < high` بيوقف لما يتقابلوا، ومفيش خطر `IndexError` لأن `middle` دايماً `< high ≤ len`.

**تحدي:** Lower Bound — أصغر عنصر أكبر من أو يساوي قيمة معينة.

```python
def lower_bound(numbers, target):
    low = 0
    high = len(numbers)
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low


sample = [1, 2, 2, 2, 3, 4, 4, 5]
for target in [0, 1, 2, 3, 4, 5, 9]:
    position = lower_bound(sample, target)
    value = sample[position] if position < len(sample) else None
    print(target, position, value)
```

الناتج:
```text
0 0 1
1 0 1
2 1 2
3 4 3
4 5 4
5 7 5
9 8 None
```

**التحقق:** لكل `target`، الموضع بيرجع **أول** عنصر `≥ target`:

- `0`: أول عنصر `≥ 0` هو `1`، في الفهرس 0. صح.
- `2`: أول `2` في الفهرس 1. صح.
- `3`: أول `3` في الفهرس 4. صح (الفهارس 0-3 هي `1,2,2,2`).
- `9`: مفيش عنصر `≥ 9`. الموضع رجع `8`، وده `len(sample)`. لازم تفحص `position < len` قبل ما تقرا.

**`lower_bound` مقابل `bisect_left`:** الاتنين بيدوا نفس النتيجة بالظبط. `bisect_left` هو `lower_bound`.

**`upper_bound`** (أول عنصر **أكبر** من `target`) بيستخدم `<=` بدل `<`:

```python
def upper_bound(numbers, target):
    low = 0
    high = len(numbers)
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] <= target:
            low = middle + 1
        else:
            high = middle
    return low


print(upper_bound(sample, 2))
print(upper_bound(sample, 5))
```

الناتج `4` و`8`.

**الاستخدام العملي:** `lower_bound` و`upper_bound` هما الأساس اللي بيتبني عليه:

- **عدد التكرارات**: `upper - lower`.
- **إدراج في مكانه**: `lower_bound` بيدي المكان الصح لإدخال عنصر والحفاظ على الترتيب.
- **أقرب عنصر**: قارن `lower_bound` واللي قبله.
- **`bisect.insort`**: بيستخدم `upper_bound` (أو `left`).

**الفخ الشائع:** `low = middle` بدل `low = middle + 1` ممكن يدخل في حلقة لا نهائية لما `high = low + 1`. لأن `middle = low`، والشرط بيتحقق، فـ `low` مش بيتغير. **دي أشهر مشكلة في كتابة البحث الثنائي بالإيد.** `bisect` في المكتبة القياسية بتتفادى الغلطة دي، فاستخدمها لو مش مضطر تكتب بنفسك.

{{< /solution >}}

## جرّب بنفسك

{{< game name="search-race" title="سباق البحث" >}}
شوف الفرق بعينك: البحث الخطي بيمشي على كل عنصر، والثنائي بيقسّم كل مرة. عدّ المقارنات في الحالتين.
{{< /game >}}

## بنستخدمه فين في الشغل

- البحث في قواعد البيانات المفهرسة (B-Tree، نفس المبدأ).
- Auto-complete.
- البحث في ملفات مرتبة.
- `bisect` في بايثون للإدخال المرتب.
- أي مكان فيه نطاق وبتقسّمه لنصين.

{{< bit state="thinking" >}}
حاجة عملية: البحث الثنائي مش بس على أرقام. تقدر تبحث على «أصغر عدد ساعات يقدر يشحن فيه 100 طلب» لو الدالة رتيبة. ده اسمه البحث الثنائي على الإجابة، وهو أقوى استخدام للفكرة.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="1">
<p class="quiz__question">شرط البحث الثنائي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sr1" value="1"><span>البيانات مرتبة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sr1" value="2"><span>البيانات أرقام</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sr1" value="3"><span>البيانات صغيرة</span></label>
</div>
<p class="quiz__explain">من غير ترتيب، النتيجة غلط.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">البحث الثنائي على مليون عنصر، كام خطوة تقريباً؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sr2" value="1"><span>1000</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sr2" value="2"><span>100</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sr2" value="3"><span>20</span></label>
</div>
<p class="quiz__explain">log₂(مليون) ≈ 20.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`while low < high` بدل `<=`، بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sr3" value="1"><span>أسرع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sr3" value="2"><span>ممكن ما يفحصش العنصر الأخير</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sr3" value="3"><span>مفيش فرق</span></label>
</div>
<p class="quiz__explain">حالة حدية مشهورة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">لو بتبحث مرة واحدة على 100 عنصر، إيه الأنسب؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sr4" value="1"><span>البحث الخطي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sr4" value="2"><span>ترتيب ثم ثنائي</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sr4" value="3"><span>Hash Table</span></label>
</div>
<p class="quiz__explain">الترتيب أغلى من البحث نفسه.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`mid = (low + high) // 2` مشكلة إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sr5" value="1"><span>بطيء</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sr5" value="2"><span>Overflow في لغات بأرقام محدودة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sr5" value="3"><span>بيرجع كسر</span></label>
</div>
<p class="quiz__explain">الحل: `low + (high - low) // 2`.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مقارنة بحث" >}}
اعمل برنامج بيقارن البحث الخطي والثنائي على بيانات حقيقية.

**معايير النجاح:**
- 100 ألف عنصر عشوائي.
- قياس البحث الخطي عن 1000 عنصر مختلف.
- ترتيب مرة واحدة، ثم البحث الثنائي عن نفس العناصر.
- بيطبع الوقت الكلي والفرق.
- بيحدد نقطة التعادل (لما البحث الثنائي يبقى أنسب).

**تحدي إضافي:** ضيف `bisect` وقارن بالتنفيذ اليدوي.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تلاقي أول وآخر ظهور لعنصر في مصفوفة مرتبة، في O(log n)؟

**الإجابة:** بحثين ثنائيين. الأول بيبحث عن أول ظهور: لما تلاقي القيمة، لسه بتكمل شمال. التاني نفس الفكرة، بس بيكمل يمين.

اللي بيفرّقك: إنك تذكر إن البحث العادي مش مضمون يرجع أول أو آخر واحدة، وإن ده بيبان لما فيه تكرار.
{{< /interview >}}

{{< summary >}}
- البحث الخطي O(n)، بلا شروط.
- البحث الثنائي O(log n)، بشرط الترتيب.
- أشهر باجات: الـ mid، الـ while، الـ low/high تحديث.
- الترتيب + البحث بيستاهل لو البحث متكرر.
{{< /summary >}}

{{< again >}}
تخيل إنك بتدوّر على كلمة في قاموس. مش بتبدأ من أول صفحة، بتفتح في النص، وتقرر. لو القاموس مش مرتب، الطريقة دي مش هتشتغل. البحث الثنائي كده: بيشتغل بس على شيء مرتب.
{{< /again >}}

{{< grandma >}}
زي ما تدوّر على رقم تليفون في دفتر مرتب. بتفتح في النص، وتقرر. لكن لو الدفتر مش مرتب (زي ما بتكتب الأرقام على طول)، لازم تقرا كل سطر.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Algorithms — Princeton](https://algs4.cs.princeton.edu/) — الخوارزميات والـ Graph
- [VisuAlgo — NUS](https://visualgo.net/) — تشغيل الهياكل خطوة بخطوة
