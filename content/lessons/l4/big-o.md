---
title: "Big O: لغة التكلفة"
level: "L4"
weight: 1
date: 2026-12-11
tags: ["algorithms", "complexity"]
description: "Big O مش رياضيات للتعقيد. هي طريقة تتكلم بيها عن التكلفة بشكل مايتغيرش مع الجهاز، عشان تقدر تقارن حلين قبل ما تكتبهم."
---

{{< learn >}}
- تقرا وتعرف تكتب O(1) وO(log n) وO(n) وO(n log n) وO(n²).
- تفهم إن Big O بتوصف النمو مش الزمن بالثانية.
- تتجاهل الثوابت والحدود الصغيرة بأمان.
- تحسب تعقيد دالة فيها حلقات متداخلة ونداءات.
{{< /learn >}}

{{< prereq >}}
درس المصفوفات والقوائم من L1، ودرس المعادلات التكرارية من L2.
{{< /prereq >}}

## المشكلة

عندك دالة بتاخد 0.2 ثانية على 1000 عنصر. هل هي كفاية لمليون عنصر؟

مش هتعرف من الرقم. لو التعقيد O(n²)، الحجم كبر ألف مرة (من 1000 لمليون)، والوقت بيتضاعف بالتربيع: 0.2 × 1000 × 1000 = 200,000 ثانية، يعني حوالي يومين وتلت. ولو O(1)، هتفضل 0.2 ثانية.

Big O بتقولك شكل النمو، وده اللي بيحدد الإجابة.

## محاولتك الأولى

بتقيس الوقت بـ `time.time()` وتقارن. المشكلة إن الوقت بيتأثر بالجهاز واللغة والـ Cache. على جهازك اللابتوب بتبان سريعة، وعلى سيرفر قديم بطيئة. الأرقام مش قابلة للمقارنة.

Big O بتشيل العوامل دي كلها، وبتسيب شكل النمو.

## التشبيه

تخيل إنك بتحسب تكلفة رحلة. المشي مسافة كيلومتر في المدينة بيكلف 15 دقيقة. لو المسافة اتضاعفت، الوقت بيتضاعف.

Big O بتقولك «العلاقة خطية»، مش «15 دقيقة». التفاصيل بتتغير، الشكل ثابت.

**فين التشبيه بيقف؟** المشي بيتعب، فالمسافات الطويلة مش مضاعفة خطية بالظبط. Big O بتفترض إن كل خطوة بنفس التكلفة، وده تقريب مقبول في أغلب الحالات.

## الرسمة

```text
عدد العمليات مقابل n

n=10    n=100    n=1000
O(1)      1        1         1
O(log n)  3        7        10
O(n)     10      100      1000
O(n log n) 33    664     9966
O(n²)   100    10000   1000000
O(2ⁿ)  1024  10³⁰      10³⁰⁰
```

## التتبع بالإيد

**قواعد الحساب:**

1. **الحلقات البسيطة** = O(n) لكل حلقة.
2. **الحلقات المتداخلة** = نضرب: O(n²).
3. **الحلقات المتتالية** = نجمع: O(n) + O(n) = O(n).
4. **القسمة على 2 كل مرة** = O(log n).
5. **الثوابت بتتشال**: O(3n + 5) = O(n).
6. **الحدود الصغيرة بتتشال**: O(n² + n) = O(n²).

**مثال:**

```python
def f(items):
    total = 0
    for x in items:
        total += x
    for x in items:
        for y in items:
            total += x * y
    return total
```

الحلقة الأولى O(n). المتداخلة O(n²). المجموع O(n + n²) = **O(n²)**.

**مثال تاني:**

```python
def g(n):
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count
```

كل خطوة بتقسم على 2. عدد الخطوات = `log₂(n)`. التعقيد **O(log n)**.

**مثال تالت:**

```python
def h(items):
    for x in items:
        for y in items:
            print(x, y)
    for x in items:
        print(x)
```

الحلقة المتداخلة O(n²)، والتانية O(n). المجموع O(n²).

**مثال رابع:** البحث الثنائي على مصفوفة مرتبة بيديك O(log n). البحث الخطي O(n). على مليون عنصر: 20 خطوة مقابل مليون.

## المعنى العلمي

Big O بتوصف **الحد الأعلى** لنمو الدالة، لما n تقرب من اللانهاية.

التعريف الرسمي: `f(n) = O(g(n))` لو فيه ثابت `c` و`n₀` بحيث إن `f(n) ≤ c·g(n)` لكل `n ≥ n₀`.

يعني: فيه حد أعلى، بعد نقطة معينة.

**عائلة الرموز:**

| الرمز | المعنى |
|---|---|
| O | حد أعلى للنمو — الدالة مش هتعديه |
| Ω | حد أدنى للنمو — الدالة مش هتقل عنه |
| Θ | حد أعلى وأدنى مع بعض — شكل النمو الوحيد الممكن |
| o | حد أعلى مش ضيق — أصغر تماماً |

خد بالك: O وΩ وΘ بتوصف **شكل النمو**، مش «أسوأ حالة» و«أفضل حالة». أسوأ وأفضل حالة دي بتتحدد من **شكل البيانات**، وتحسب لها تعقيد لوحده.

مثال: البحث الخطي في مصفوفة. لو العنصر أول واحد، بيلاقيه في خطوة واحدة (أفضل حالة، Θ(1)). لو آخر واحد أو مش موجود، بيلف على الكل (أسوأ حالة، Θ(n)). بس التعقيد اللي بنقوله عادة هو أسوأ حالة، فبنكتب O(n).

**الترتيب من الأسرع للأبطأ:**

```text
O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)
```

**أمثلة عملية:**

| التعقيد | مثال |
|---|---|
| O(1) | الوصول لعنصر في مصفوفة |
| O(log n) | البحث الثنائي |
| O(n) | اللف على قائمة |
| O(n log n) | الترتيب بـ Merge Sort |
| O(n²) | الترتيب بـ Bubble Sort |
| O(2ⁿ) | كل المجموعات الجزئية |
| O(n!) | كل الترتيبات |

{{< warning title="غلطة شائعة: O(2n) أسوأ من O(n)" >}}
الثوابت بتتشال. O(2n) = O(n)، ومش «أسوأ بمرتين» في لغة Big O.

لكن في الواقع، الثوابت بتفرق! دالة O(n) بمعامل 100 أبطأ من دالة O(n log n) على n صغيرة.

عشان كده بنختار الخوارزمية الأبسط لو n صغيرة، حتى لو تعقيدها «أسوأ» نظرياً. الـ Insertion Sort بيغلب Merge Sort على 20 عنصر بسبب الثابت.
{{< /warning >}}

## كود

```python
import time


def measure(func, items, reps=3):
    best = float("inf")
    for _ in range(reps):
        start = time.perf_counter()
        func(items)
        best = min(best, time.perf_counter() - start)
    return best


def linear_pass(items):
    total = 0
    for value in items:
        total += value
    return total


def quadratic_pass(items):
    total = 0
    for a in items:
        for b in items:
            total += a * b
    return total


def per_item(ns, n, power):
    return ns / (n ** power)


print("n", "linear: t/n", "quadratic: t/n^2")
for size in [500, 1000, 2000, 4000]:
    data = list(range(size))
    t1 = measure(linear_pass, data) * 1e9
    t2 = measure(quadratic_pass, data) * 1e9
    print(size, round(per_item(t1, size, 1), 2), round(per_item(t2, size, 2), 4))
```

الفكرة: لو التعقيد صح، قسمة الوقت على `n` (أو `n²`) بتطلع رقم شبه ثابت. قسّم على القوة الغلط، الرقم هيفضل يكبر.

ناتج التشغيل عندي:
```text
n    linear: t/n   quadratic: t/n^2
500  36.6         72.05
1000 27.2         69.55
2000 27.05        69.92
4000 24.4         53.94
```

عمود `t/n` للدالة الخطية فضل في نطاق 24–37 نانوثانية لكل عنصر، مفيش اتجاه واضح للزيادة. عمود `t/n²` للدالة التربيعية فضل في نطاق 54–72، برضه ثابت تقريباً. لو قسمت وقت الدالة التربيعية على `n` بدل `n²`، الرقم كان هيكبر مع `n`: من حوالي 36,000 في أول قياس لـ 216,000 في آخر واحد. القسمة على القوة الغلط بتوريك اتجاه زيادة، والقسمة على القوة الصح بتوريك ثبات.

الأرقام بتتغير من جهاز لجهاز، بس **ثبات** النسبة هو الإشارة، مش قيمتها.

## التعقيد

الجدول اللي فوق هو المرجع. أهم حاجة: تعرف تحسب التعقيد من شكل الكود، مش من قياس الوقت.

| الشكل | التعقيد |
|---|---|
| تعليمة واحدة | O(1) |
| حلقة بسيطة | O(n) |
| حلقتين متتاليتين | O(n) |
| حلقتين متداخلتين | O(n²) |
| حلقة بتقسم على 2 | O(log n) |
| حلقة + تقسيم | O(n log n) |

## تمارين

**سهل:** إيه تعقيد حلقة من 1 لـ n، وجواها حلقة من 1 لـ 10؟

**متوسط:** إيه تعقيد حلقتين متداخلتين، التانية بتبدأ من `i+1` (مثلث)؟

**تحدي:** دالة بتبحث عن زوج مجموعه صفر في مصفوفة مرتبة. اكتب حل O(n²) وحل O(n)، وقارن بالقياس.

## جرّب بنفسك

{{< game name="big-o" title="قارن النمو بعينك" >}}
كبّر n وشوف المنحنيات بتفترق إزاي. O(n) و O(n²) بيفرقوا بسرعة أكتر مما تتخيل.
{{< /game >}}

## بنستخدمه فين في الشغل

- اختيار خوارزمية قبل الكتابة.
- مراجعة الكود: هل فيه حلقة متداخلة ممكن تتشال؟
- فهم أعطال الإنتاج: ليه النظام بطيء مع البيانات الكبيرة؟
- تصميم الـ APIs: تحديد أقصى حجم مسموح.
- المقابلات: أول سؤال تقريباً.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه بنقول O(n log n) لـ Merge Sort مش O(n)؟ لأن كل مستوى بيعمل O(n) شغل، وفيه O(log n) مستوى. الضرب بيدي n log n. لو نسيت المستويات، هتفتكر إنه خطي، وده غلط بفرق كبير على البيانات الكبيرة.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">حلقة بسيطة على n عنصر، تعقيدها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bo1" value="1"><span>O(1)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bo1" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bo1" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">كل عنصر مرة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">حلقتين متداخلتين على n، تعقيدهم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bo2" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bo2" value="2"><span>O(2n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bo2" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">n × n.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`O(3n + 7)` بتتكتب إزاي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bo3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bo3" value="2"><span>O(3n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bo3" value="3"><span>O(n + 7)</span></label>
</div>
<p class="quiz__explain">الثوابت بتتشال.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">حلقة بتقسم n على 2 كل مرة، تعقيدها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bo4" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bo4" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bo4" value="3"><span>O(n/2)</span></label>
</div>
<p class="quiz__explain">عدد الخطوات = اللوغاريتم.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`O(n² + n)` بتتكتب إزاي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bo5" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bo5" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bo5" value="3"><span>O(n³)</span></label>
</div>
<p class="quiz__explain">الحد الأكبر بس.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: معمل قياس" >}}
اعمل برنامج بيقيس 4 دوال بتعقيدات مختلفة، ويطبع جدول.

**معايير النجاح:**
- دوال: O(1), O(n), O(n log n), O(n²).
- قياس على 4 أحجام مختلفة (500 لحد 4000، وكل مرة بتضاعف).
- بيطبع الوقت مقسوم على `n` و`n²` لكل حجم، ويحدد التعقيد من ثبات العمود.
- بيرسم (نصياً) العلاقة.

**تحدي إضافي:** ضيف خوارزمية O(2ⁿ) وحجم صغير (20-25)، وقارن.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين O وΘ (Theta)؟

**الإجابة:** O حد أعلى، Θ حد ضيق (أعلى وأدنى). لما نقول البحث الثنائي O(log n)، ده صح، لكن الدقيق Θ(log n) لأنه دايماً كده.

اللي بيفرّقك: إنك تذكر إن O هي اللي بنستخدمها في الكلام اليومي، والفرق مش بيأثر على القرار العملي غالباً.
{{< /interview >}}

{{< summary >}}
- Big O بتوصف النمو، مش الزمن.
- الحلقات المتداخلة بتضرب، المتتالية بتجمع.
- الثوابت والحدود الصغيرة بتتشال.
- O(n²) تنهار على البيانات الكبيرة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتطبع دعوات. لو بتطبع لكل مدعو دعوة واحدة، التكلفة بتزيد بعدد المدعوين. لو بتطبع لكل مدعو دعوة لكل مدعو تاني (علشان يعرفوا بعض)، التكلفة بتبقى تربيع. نفس الفكرة: شكل النمو.
{{< /again >}}

{{< grandma >}}
زي ما تعزم ناس على العشا. لو كل واحد عايز طبق، التكلفة بتزيد مع العدد. لو كل واحد عايز ياكل مع كل واحد تاني، التكلفة بتزيد بشكل مرعب. أول ما العدد يكبر، الحسبة التانية بتفلسك.
{{< /grandma >}}
