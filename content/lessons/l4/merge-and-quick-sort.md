---
title: "Merge Sort وQuick Sort"
level: "L4"
weight: 5
date: 2026-12-09
tags: ["algorithms", "sorting"]
description: "الاتنين O(n log n)، لكن كل واحد بيشتغل بطريقة مختلفة. Merge مضمون، Quick أسرع عملياً وأخطر في أسوأ حالة."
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

## تمارين

**سهل:** ارتب [7, 2, 9, 4] يدوياً بالاتنين، واكتب خطوات كل واحد.

**متوسط:** عدّل Quick Sort بحيث تستخدم Median-of-Three، وقيس على بيانات مرتبة.

**تحدي:** نفّذ Merge Sort بشكل تكرار (Iterative)، ومقارنة الأداء بـ recursion.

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
