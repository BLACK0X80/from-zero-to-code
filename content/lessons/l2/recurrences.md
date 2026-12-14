---
title: "المعادلات التكرارية"
level: "L2"
weight: 8
date: 2026-12-09
tags: ["math", "algorithms"]
description: "خوارزمية بتستدعي نفسها على نص المدخل، كام خطوة بتعمل؟ المعادلات التكرارية هي الآلة اللي بتحوّل النداء الذاتي لتعقيد."
reviewed: false
---

{{< learn >}}
- تكتب معادلة تكرارية لخوارزمية Recursive.
- تحل المعادلة بطريقة الشجرة أو التخمين.
- تعرف الحالات الأساسية: T(n)=T(n/2)+O(1) وT(n)=2T(n/2)+O(n).
- تفهم Master Theorem بشكل عملي.
{{< /learn >}}

{{< prereq >}}
درس الاستقراء ودرس الأسس واللوغاريتمات.
{{< /prereq >}}

## المشكلة

Merge Sort بيقسم المصفوفة لنصين، ويرتب كل نص، وبعدين يدمجهم.

كام خطوة بيعمل؟

مش سؤال نظري. لو مش عارف، مش هتعرف لو كودك ده كفاية لمليون عنصر ولا هيعلّق.

## محاولتك الأولى

بتقول «الاتنين على نص، يبقى O(log n)». ده ناقص. الدمج نفسه بيكلف O(n) في كل مستوى، فالإجمالي O(n log n).

المعادلة التكرارية هي اللي بتوضّح ده بالظبط.

## التشبيه

تخيل شجرة عائلة. كل جد ليه ولدين، وكل ولد ليه ولدين.

الأسئلة: كام مستوى؟ وكام شخص في كل مستوى؟

المعادلة التكرارية هي اللي بتحسب: عدد الأشخاص في كل مستوى، والمجموع الكلي.

**فين التشبيه بيقف؟** شجرة العائلة حقيقية، الأرقام محدودة. المعادلة التكرارية بتشتغل على n إلى اللانهاية، وبتعطيك صيغة.

## الرسمة

```text
T(n) = 2T(n/2) + n

              n
          /        \
       n/2          n/2
      /   \        /   \
   n/4   n/4    n/4   n/4
   ...

كل مستوى مجموع شغله = n
عدد المستويات = log₂(n)
الإجمالي = n × log₂(n)
```

## التتبع بالإيد

**الحالة 1: `T(n) = T(n/2) + 1`** (زي البحث الثنائي).

```text
T(n) = T(n/2) + 1
     = T(n/4) + 1 + 1
     = T(n/8) + 3
     = T(n/2ᵏ) + k
```

لما `n/2ᵏ = 1`، يعني `k = log₂(n)`. يبقى `T(n) = O(log n)`.

**الحالة 2: `T(n) = 2T(n/2) + n`** (زي Merge Sort).

```text
المستوى 0: n
المستوى 1: 2 × (n/2) = n
المستوى 2: 4 × (n/4) = n
...
المستوى k: n
عدد المستويات: log₂(n)
المجموع: n × log₂(n) = O(n log n)
```

**الحالة 3: `T(n) = 2T(n/2) + 1`** (زي المرور على شجرة).

```text
المستوى 0: 1
المستوى 1: 2
المستوى 2: 4
...
المستوى k: 2ᵏ
المجموع: 1 + 2 + 4 + ... + 2^log₂(n) = 2n - 1 = O(n)
```

**Master Theorem** في صورته العملية:

لـ `T(n) = aT(n/b) + f(n)`:

| الحالة | الشرط | النتيجة |
|---|---|---|
| 1 | `f(n)` أصغر من `n^log_b(a)` | `O(n^log_b(a))` |
| 2 | `f(n)` من نفس رتبة `n^log_b(a)` | `O(n^log_b(a) × log n)` |
| 3 | `f(n)` أكبر من `n^log_b(a)` | `O(f(n))` |

**تطبيق:**

| الخوارزمية | المعادلة | النتيجة |
|---|---|---|
| Binary Search | T(n)=T(n/2)+1 | O(log n) |
| Merge Sort | T(n)=2T(n/2)+n | O(n log n) |
| Tree Traversal | T(n)=2T(n/2)+1 | O(n) |
| Strassen | T(n)=7T(n/2)+n² | O(n^2.81) |

## المعنى العلمي

المعادلة التكرارية بتعبّر عن دالة بنفسها. حلها معناه إيجاد صيغة مغلقة، يعني تعبير مش بيعتمد على T.

الطرق الأساسية:

1. **التوسيع (Unrolling):** تكتب الحدود لحد ما توصل لحالة أساسية.
2. **شجرة النداء (Recursion Tree):** ترسم المستويات وتجمع.
3. **التخمين والتحقق (Guess & Prove):** تخمّن الصيغة وتثبتها بالاستقراء.
4. **Master Theorem:** للصيغة القياسية.

في الممارسة، Master Theorem بيغطي 90% من الحالات. الباقي بيحتاج شجرة.

{{< warning title="غلطة شائعة: T(n) = 2T(n/2) + n مش O(n)" >}}
ناس كتير بتشوف `n/2` وتقول لوغاريتمي. لكن معامل الـ 2 قدام T معناه إن عدد النداءات بيتضاعف، فالشغل الكلي في كل مستوى ثابت عند n.

المجموع `n × log n`، مش `n` ولا `log n`.

جرب على n = 8: Merge Sort بيعمل 8×3 = 24 وحدة شغل. لو كان O(n) كان 8. الفرق 3 أضعاف، وبيزيد مع الحجم.
{{< /warning >}}

## كود

```python
import math


def merge_sort_steps(n):
    if n <= 1:
        return 1
    return 2 * merge_sort_steps(n // 2) + n


def binary_search_steps(n):
    if n <= 1:
        return 1
    return binary_search_steps(n // 2) + 1


for n in [8, 16, 32, 64, 128]:
    ms = merge_sort_steps(n)
    bs = binary_search_steps(n)
    print(n, "merge:", ms, "≈", round(n * math.log2(n)), "| binary:", bs, "≈", round(math.log2(n)))
```

الدوال دي بتعدّ الخطوات فعلياً بدل ما تحسب الصيغة. المقارنة بتأكد إن الصيغة مطابقة للتنفيذ.

## التعقيد

| الصيغة | التعقيد | مثال |
|---|---|---|
| T(n)=T(n-1)+1 | O(n) | لفة خطية Recursive |
| T(n)=T(n-1)+n | O(n²) | Quick Sort أسوأ حالة |
| T(n)=T(n/2)+1 | O(log n) | Binary Search |
| T(n)=2T(n/2)+n | O(n log n) | Merge Sort |
| T(n)=2T(n-1)+1 | O(2ⁿ) | Towers of Hanoi |
| T(n)=T(n-1)+T(n-2) | O(2ⁿ) | Fibonacci بدون memo |

## تمارين

**سهل:** حل `T(n) = T(n/2) + 1`.

**متوسط:** حل `T(n) = 2T(n/2) + n` بالشجرة، وتأكد بالكود على n=8, 16, 32.

**تحدي:** Towers of Hanoi فيها `T(n) = 2T(n-1) + 1`. حلّها، وقارن عدد الحركات بـ `2ⁿ - 1`.

{{< solution >}}

**سهل:** `T(n) = T(n/2) + 1` معناها: شغل ثابت (1) في كل مستوى، وبتقسم المدخل لنص.

```text
T(n) = 1 + 1 + 1 + ... (log₂(n) مرة)
     = O(log n)
```

عدد المرات اللي تقدر تقسم فيها `n` على 2 قبل ما توصل 1 = `log₂(n)`.

```python
def t(n):
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps


for size in [8, 16, 32, 1024]:
    print(size, t(size))
```

الناتج `8 3` و`16 4` و`32 5` و`1024 10`. كل مرة الحجم بيتضاعف، الخطوات بتزيد واحد بس. ده معنى `O(log n)` عملياً.

قارن: لو التعقيد كان `O(n)`، كان `1024` محتاج 1024 خطوة. هنامحتاج 10. الفرق ده هو اللي بيخلي البحث الثنائي مفيد.

**متوسط:** `T(n) = 2T(n/2) + n` هي معادلة Merge Sort: بتقسم لنصين، بتشتغل على كل واحد، وبعدين بتدمجهم في `O(n)`.

```python
def work(n):
    if n <= 1:
        return 0
    return 2 * work(n // 2) + n


import math
for size in [8, 16, 32]:
    total = work(size)
    print(size, total, size * math.log2(size))
```

الناتج:
```text
8 24 24.0
16 64 64.0
32 160 160.0
```

الرقمين متطابقين في التلات حالات. ده يعني `T(n) = n·log₂(n)` بالظبط لما `n` قوة للـ 2.

طريقة الشجرة: كل مستوى فيه شغل `n` (المستوى الأول `n`، التاني `2 × n/2 = n`، التالت `4 × n/4 = n`). وعدد المستويات `log₂(n)` (لأن `n` بتتقسم لنص لحد 1). فالمجموع `n × log₂(n)`.

تحذير من تفصيلة: `work(n)` بترجع **عدد العمليات** مش الوقت. لو حسبت الوقت الحقيقي، الأرقام مش هتطابق `n log n` بالظبط، لأن الـ cache وعمليات النسخ بتفرق. المعادلة بتوصف الشكل، والقياس بيأكد الشكل.

**تحدي:** Towers of Hanoi: `T(n) = 2T(n-1) + 1`.

```python
def moves(n):
    if n == 0:
        return 0
    return 2 * moves(n - 1) + 1


for disks in range(1, 11):
    count = moves(disks)
    print(disks, count, 2 ** disks - 1, count == 2 ** disks - 1)
```

كل الصفوف طلعت متطابقة، من `n=1` (`1` حركة) لحد `n=10` (`1023` حركة).

الحل:

```text
T(n) = 2T(n-1) + 1
     = 2(2T(n-2) + 1) + 1 = 4T(n-2) + 3
     = 2ᵏT(n-k) + (2ᵏ - 1)
```

لما `k = n`: `T(n) = 2ⁿT(0) + 2ⁿ - 1 = 2ⁿ - 1`.

الرقم ده بيكبر بسرعة مرعبة. `n = 64` (الأسطورة الأصلية) = `2⁶⁴ - 1 = 18,446,744,073,709,551,615` حركة. حسبتها: لو حركة كل ثانية، ده حوالي **585 مليار سنة**، أطول من عمر الكون بكثير. ده مثال على `O(2ⁿ)`، وليه الخوارزميات الأسيّة بتفشل عملياً.

المعادلة دي بتتحل بطرق مختلفة: الشجرة، أو الاستقراء، أو الطريقة العامة للمعادلات الخطية. الشجرة أوضح لو مالكش خبرة، والطريقة العامة أسرع بس محتاجة حفظ.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تحليل الخوارزميات التكرارية.
- تقدير زمن التنفيذ على بيانات كبيرة.
- اختيار خوارزمية قبل الكتابة.
- تحليل الأداء في أنظمة موزّعة (Divide and Conquer).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Quick Sort المتوسط O(n log n) والأسوأ O(n²)؟ لأن التقسيم بيعتمد على اختيار المحور. لو اختار أسوأ محور كل مرة (أكبر أو أصغر عنصر)، التقسيم بيبقى غير متوازن، والمعادلة بتبقى T(n)=T(n-1)+O(n) = O(n²).
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`T(n) = 2T(n/2) + n` تعقيدها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rr1" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rr1" value="2"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rr1" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">Merge Sort.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`T(n) = T(n/2) + 1` تعقيدها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rr2" value="1"><span>O(log n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rr2" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rr2" value="3"><span>O(1)</span></label>
</div>
<p class="quiz__explain">Binary Search.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`T(n) = 2T(n-1) + 1` تعقيدها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rr3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rr3" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rr3" value="3"><span>O(2ⁿ)</span></label>
</div>
<p class="quiz__explain">النداءات بتتضاعف كل مستوى.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">في `T(n)=2T(n/2)+n`، مجموع الشغل في كل مستوى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rr4" value="1"><span>n ثابت</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rr4" value="2"><span>n/2</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rr4" value="3"><span>بيقل النص</span></label>
</div>
<p class="quiz__explain">2 × (n/2) = n، وفي كل مستوى.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">عدد مستويات `T(n)=2T(n/2)+n`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rr5" value="1"><span>n</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rr5" value="2"><span>log₂(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rr5" value="3"><span>n/2</span></label>
</div>
<p class="quiz__explain">لأننا بنقسم على 2 في كل مستوى.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مختبر معادلات" >}}
اعمل برنامج بيحسب عدد الخطوات الفعلي لثلاث خوارزميات Recursive، ويقارنه بالصيغة النظرية.

**معايير النجاح:**
- Merge Sort، Binary Search، وشجرة بسيطة.
- لكل واحدة، دالة بتعد الخطوات الفعلية.
- بيطبع n، الخطوات، والتقدير النظري، والنسبة.
- بيثبت إن النسبة بتقرب من ثابت.

**تحدي إضافي:** ضيف Quick Sort أسوأ حالة وقارن.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تحسب تعقيد خوارزمية Recursive؟

**الإجابة:** بتكتب المعادلة التكرارية: الشغل في المستوى الحالي زائد النداءات على مدخلات أصغر. بعدين بتحلها بالشجرة أو Master Theorem.

اللي بيفرّقك: إنك تفرّق بين عدد النداءات (المعامل قدام T) وحجم الشغل في كل مستوى (الحد الزيادة). المعامل هو اللي بيحدد شكل الشجرة، والحد هو اللي بيحدد الوزن.
{{< /interview >}}

{{< summary >}}
- المعادلة التكرارية بتحوّل Recursion لتعقيد.
- T(n)=T(n/2)+1 = O(log n).
- T(n)=2T(n/2)+n = O(n log n).
- T(n)=2T(n-1)+1 = O(2ⁿ).
{{< /summary >}}

{{< again >}}
تخيل إنك بتقسم شغل بين فريق. المدير بيقسم الشغل على 2، وكل واحد بيقسم على 2، وهكذا. عدد المستويات = كام مرة تقدر تقسم لحد ما توصل لواحد. الشغل الكلي = الشغل في كل مستوى × عدد المستويات.
{{< /again >}}

{{< grandma >}}
زي ما تقسم كيكة: كل مرة تقسم نص، بتاخد خطوة. لو عندك 8 قطع وعايز توصل لـ 1، محتاج 3 تقسيمات. لو 16، محتاج 4. الرقم مش بيكبر بسرعة، وده سر اللوغاريتم.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
