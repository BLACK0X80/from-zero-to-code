---
title: "Divide and Conquer"
level: "L4"
weight: 9
date: 2026-12-09
tags: ["algorithms"]
description: "قسّم المسألة لنصين، حل كل نص، وادمج. الفكرة دي ورا Merge Sort والبحث الثنائي وFast Exponentiation."
---

{{< learn >}}
- تفهم الخطوات الثلاثة: قسّم، حُل، ادمج.
- تكتب recurrence وتحلها بـ Master Theorem.
- تعرف الفرق بين Divide and Conquer والـ DP.
- تنفذ Fast Exponentiation وMaximum Subarray.
{{< /learn >}}

{{< prereq >}}
درس المعادلات التكرارية ودرس Merge Sort.
{{< /prereq >}}

## المشكلة

عندك مسألة كبيرة، وحلها المباشر O(n²) أو أسوأ. عايز تقسمها لأجزاء أصغر، كل جزء أسهل، وبعدين تجمع النتايج.

المشكلة إن التقسيم مش دايماً بسيط، والدمج ممكن يبقى أغلى من الحل المباشر. لو الدمج غالي أوي، التقسيم مابيفيدش.

## محاولتك الأولى

بتقسّم بشكل عشوائي، وبعدين بتدمج بلفّة على كل الأجزاء. الدمج بقى O(n²)، فمفيش تحسن.

التقسيم لازم يكون متوازن (نص ونص)، والدمج لازم يكون رخيص (O(n) أو O(log n)).

## التشبيه

تخيل إنك بتعدّ جمهور في استاد كبير. مش هتعدّ واحد واحد. بتقسم الاستاد لأربع مدرجات، وكل مسؤول يعدّ مدرج، وتجمع الأرقام في الآخر.

لو مدرج فيه 90% من الجمهور، التقسيم مش متوازن، ومسؤول واحد هيشيل الشغل كله.

**فين التشبيه بيقف؟** الجمهور ثابت. في المسائل، الأجزاء ممكن تكون مترابطة، والدمج بيبقى فيه شغل حقيقي.

## الرسمة

```text
Divide and Conquer:

        المسألة n
        /        \
     n/2        n/2
     / \         / \
   n/4 n/4     n/4 n/4
   ...          ...

الارتفاع: log n مستوى
الشغل في كل مستوى: O(n)
الإجمالي: O(n log n)
```

## التتبع بالإيد

**الخطوات الثلاثة:**

1. **قسّم (Divide):** المسألة لمسألتين أصغر.
2. **حُل (Conquer):** حل كل مسألة بـ recursion.
3. **ادمج (Combine):** جمع النتايج.

**مثال: Maximum Subarray.**

عايز أكبر مجموع لجزء متصل. الحل المباشر O(n²). بالـ Divide and Conquer:

- قسّم المصفوفة لنصين.
- أكبر جزء إما في الشمال، أو في اليمين، أو **بينهم** (بيقطع النص).
- الجزء اللي بيقطع النص: أكبر مجموع من النص لليسار + أكبر من النص لليمين.

```text
[2, -1, 4, -3, 5, -2]

نص = 2، يعني الشمال [2, -1, 4] واليمين [-3, 5, -2]

أكبر في الشمال: 5   (2 + (-1) + 4)
أكبر في اليمين: 5   (5 لوحدها)

أكبر جزء بيقطع النص:
  من النص لليسار: 4، وبعدها 3، وبعدها 5  → أكبر 5
  من النص لليمين: -3، وبعدها 2           → أكبر 2
  بينهم = 5 + 2 = 7

الأكبر من التلاتة: 7   (العناصر من 0 لـ 4: 2 -1 +4 -3 +5 = 7)
```

**مثال تاني: Fast Exponentiation.**

عايز `a^n`. الطريقة الساذجة: n ضرب، O(n).

```text
a^n = (a^(n/2))²           لو n زوجي
a^n = a * (a^((n-1)/2))²   لو n فردي
```

كل خطوة بتقسّم n على 2، فالتعقيد **O(log n)**.

```text
2^10 = (2^5)²
2^5 = 2 * (2^2)²
2^2 = (2^1)²
2^1 = 2 * (2^0)²
2^0 = 1

بترجع لفوق: 2^1 = 2، 2^2 = 4، 2^5 = 32، 2^10 = 1024
```

بدل 10 ضربات، 4 خطوات تربية.

**Master Theorem (باختصار):**

لـ `T(n) = a·T(n/b) + f(n)`:

| الحالة | الشرط | النتيجة |
|---|---|---|
| 1 | f(n) أبطأ من n^log_b(a) | T(n) = Θ(n^log_b(a)) |
| 2 | f(n) = n^log_b(a) | T(n) = Θ(n^log_b(a) · log n) |
| 3 | f(n) أسرع من n^log_b(a) | T(n) = Θ(f(n)) |

مثال Merge Sort: `T(n) = 2T(n/2) + O(n)`. `a=2, b=2`، فـ `log_2(2) = 1`، و`f(n) = n`. الحالة 2 → **O(n log n)**.

مثال البحث الثنائي: `T(n) = T(n/2) + O(1)`. `a=1, b=2`، `log_2(1) = 0`، `f(n) = 1`. الحالة 2 → **O(log n)**.

## المعنى العلمي

Divide and Conquer هو نمط تصميم، مش خوارزمية واحدة. بيشتغل لما:

1. المسألة تنقسم لأجزاء **مستقلة**.
2. كل جزء أصغر بشكل حقيقي (n/b).
3. الدمج رخيص نسبياً.

**الفرق عن DP:** في DP، الأجزاء **مش مستقلة** (بتتقاطع)، فبتحفظ النتايج عشان ما تحسبهاش مرتين. في D&C، الأجزاء مستقلة، فمفيش تكرار. ده الفرق الأساسي، وهو اللي بيحدد اختيارك.

**أمثلة مشهورة:**

| الخوارزمية | التقسيم | الدمج | التعقيد |
|---|---|---|---|
| Merge Sort | نصين | دمج مرتب | O(n log n) |
| Quick Sort | حول محور | مفيش (في المكان) | O(n log n) متوسط |
| Binary Search | نص | مفيش | O(log n) |
| Fast Exponentiation | n/2 | تربية | O(log n) |
| Karatsuba (ضرب) | 3 أجزاء | جمع | O(n^1.58) |
| FFT | نصين | حساب أطوار | O(n log n) |
| Closest Pair | نصين | فحص الشريط | O(n log n) |

**Karatsuba** مثال جميل: ضرب رقمين كبيرين بـ 3 ضربات بدل 4، فالتعقيد بيقل من O(n²) لـ O(n^1.58). الفكرة إنك بتوفّر ضربة واحدة بحسابات جمع.

{{< warning title="غلطة شائعة: التقسيم غير المتوازن" >}}
لو بتقسّم المسألة لـ 1 و n-1 (زي Quick Sort بمحور سيء)، الارتفاع بيبقى n، والتعقيد بيرجع O(n²).

التوازن هو اللي بيدي log n مستوى. مش التقسيم نفسه.

ونفس الحكاية في الدمج: لو الدمج O(n²)، التقسيم مش هينقذك. لازم الدمج يكون أرخص من الحل المباشر.
{{< /warning >}}

## كود

```python
def max_crossing_sum(items, low, mid, high):
    left_sum = float("-inf")
    current = 0
    for i in range(mid, low - 1, -1):
        current += items[i]
        left_sum = max(left_sum, current)

    right_sum = float("-inf")
    current = 0
    for i in range(mid + 1, high + 1):
        current += items[i]
        right_sum = max(right_sum, current)

    return left_sum + right_sum


def max_subarray(items, low, high):
    if low == high:
        return items[low]

    mid = (low + high) // 2
    left_best = max_subarray(items, low, mid)
    right_best = max_subarray(items, mid + 1, high)
    cross_best = max_crossing_sum(items, low, mid, high)

    return max(left_best, right_best, cross_best)


def fast_power(base, exponent, mod=None):
    if exponent == 0:
        return 1
    half = fast_power(base, exponent // 2, mod)
    result = half * half
    if mod is not None:
        result %= mod
    if exponent % 2 == 1:
        result *= base
        if mod is not None:
            result %= mod
    return result


def count_inversions(items):
    def sort_and_count(data):
        if len(data) <= 1:
            return data, 0
        mid = len(data) // 2
        left, left_count = sort_and_count(data[:mid])
        right, right_count = sort_and_count(data[mid:])
        merged = []
        inversions = left_count + right_count
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                inversions += len(left) - i
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, inversions

    _, total = sort_and_count(list(items))
    return total


values = [2, -1, 4, -3, 5, -2]
print(max_subarray(values, 0, len(values) - 1))
print(fast_power(2, 10))
print(fast_power(2, 100, 1000000007))
print(count_inversions([5, 4, 3, 2, 1]))
```

`count_inversions` بتحسب عدد الأزواج اللي ترتيبها مقلوب، وهي نفس فكرة Merge Sort بس بتزوّد العدّاد وقت الدمج. مفيدة في قياس «مدى ترتيب» البيانات.

`fast_power` مع `mod` هي اللي بتستخدم في التشفير (RSA، Diffie-Hellman)، لأن الأس بيبقى رقم ضخم، والـ mod بيمنع الأرقام من الانفجار.

## التعقيد

| المسألة | Recurrence | التعقيد |
|---|---|---|
| Merge Sort | 2T(n/2) + O(n) | O(n log n) |
| Binary Search | T(n/2) + O(1) | O(log n) |
| Fast Power | T(n/2) + O(1) | O(log n) |
| Max Subarray | 2T(n/2) + O(n) | O(n log n) |
| Strassen | 7T(n/2) + O(n²) | O(n^2.81) |
| Karatsuba | 3T(n/2) + O(n) | O(n^1.58) |

## تمارين

**سهل:** نفّذ Fast Power بالـ recursion، وقارنه بالحل الساذج على أس 10 آلاف.

**متوسط:** نفّذ `count_inversions` باستخدام Merge Sort، وتأكد من النتيجة باختبار على مصفوفة معروفة.

**تحدي:** نفّذ Karatsuba لضرب رقمين كبيرين، وقارنه بالطريقة العادية على أرقام 1000 خانة.

## بنستخدمه فين في الشغل

- الترتيب والبحث (Merge، Quick، Binary).
- التشفير: Fast Exponentiation مع Mod.
- معالجة الإشارات: FFT.
- الرسومات: تقسيم المساحات (Quadtree).
- حساب أقرب نقطتين في خرائط.
- ضرب الأعداد الكبيرة (مكتبات الحساب الدقيق).
- MapReduce: نفس الفكرة على بيانات موزعة.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه FFT بتحوّل O(n²) لـ O(n log n)؟ لأنها بتقسّم الترددات لنصين (زوجي وفردي)، وبتستخدم خاصية الجذور التكعيبية العكسية. نفس فكرة Divide and Conquer بس على أرقام مركبة. ودي اللي بتخلي الصوت والفيديو والـ WiFi ممكنين.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">الخطوات الثلاثة في Divide and Conquer؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dc1" value="1"><span>ابدأ، كرر، وقف</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dc1" value="2"><span>قسّم، حُل، ادمج</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dc1" value="3"><span>اقرا، عدّل، احفظ</span></label>
</div>
<p class="quiz__explain">Divide, Conquer, Combine.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">تعقيد Fast Exponentiation؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dc2" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dc2" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dc2" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">الأس بيتقسم على 2.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">الفرق الأساسي بين D&C وDP؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dc3" value="1"><span>في D&C الأجزاء مستقلة، وفي DP بتتقاطع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dc3" value="2"><span>DP أسرع دايماً</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dc3" value="3"><span>D&C مش بيستخدم recursion</span></label>
</div>
<p class="quiz__explain">الاستقلال هو اللي بيفرق.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`T(n) = 2T(n/2) + O(n)` بتدي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dc4" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dc4" value="2"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dc4" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">دي معادلة Merge Sort.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه Quick Sort ممكن يرجع O(n²)؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dc5" value="1"><span>لأنه مش D&C</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dc5" value="2"><span>لأن الدمج غالي</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dc5" value="3"><span>لأن التقسيم غير متوازن بمحور سيء</span></label>
</div>
<p class="quiz__explain">التوازن مهم للارتفاع.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مكتبة D&C" >}}
اعمل ملف فيه 4 دوال بـ Divide and Conquer.

**معايير النجاح:**
- Merge Sort، Binary Search، Fast Power، Max Subarray.
- كل واحدة مكتوبة recursion واضح.
- اختبار على أحجام: 100، 1000، 10 آلاف.
- جدول بالتعقيد النظري مقابل الوقت المقاس.

**تحدي إضافي:** نفّذ Karatsuba، وقارنه بالضرب العادي على أرقام 500 خانة.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تحسب `a^n` بكفاءة لو n كبير جداً؟

**الإجابة:** بـ Fast Exponentiation: لو n زوجي، `a^n = (a^(n/2))²`. لو فردي، `a^n = a·(a^(n/2))²`. مع `mod` في كل خطوة لو الأرقام كبيرة. التعقيد O(log n).

اللي بيفرّقك: إنك تذكر إن الطريقة دي أساس التشفير (RSA)، وإن الـ mod مش تفصيلة، هو اللي بيمنع الأرقام من إنها تنفجر.
{{< /interview >}}

{{< summary >}}
- قسّم، حُل، ادمج.
- التوازن بيدي log n مستوى.
- الدمج لازم يبقى رخيص.
- D&C للأجزاء المستقلة، DP للمتقاطعة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتعدّ جمهور في استاد. بتقسمه لأجزاء، كل مسؤول يعدّ جزءه، وتجمع في الآخر. لو الأجزاء متساوية، الشغل بيخلص بسرعة. لو جزء واحد فيه الكل، التقسيم مالوش لازمة.
{{< /again >}}

{{< grandma >}}
زي ما تقسّم شغل البيت على الولاد. كل واحد ياخد حاجة، وكل واحد يخلصها، وبعدها تجمعوا. لو واحد أخد كل حاجة، مفيش فايدة من التقسيم.
{{< /grandma >}}
