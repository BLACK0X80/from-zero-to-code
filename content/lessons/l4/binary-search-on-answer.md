---
title: "Binary Search on Answer"
level: "L4"
weight: 3
date: 2026-04-23
tags: ["algorithms", "search"]
description: "أقوى استخدام للبحث الثنائي مش على مصفوفة. هو على الإجابة نفسها: لما تقدر تجرب قيمة وتقول «دي كفاية ولا لأ»."
---

{{< learn >}}
- تفرّق بين البحث على مصفوفة والبحث على إجابة.
- تحدد الخاصية الرتيبة (Monotonic) اللي بتسمح بالبحث.
- تحل مسائل «أصغر قيمة تكفي» و«أكبر قيمة تكفي».
- تتجنب الأخطاء الشائعة في الحدود.
{{< /learn >}}

{{< prereq >}}
درس البحث الخطي والثنائي.
{{< /prereq >}}

## المشكلة

عندك n شاحنة، وكل واحدة بتشيل كمية. عندك d يوم. عايز أقل سعة للشاحنة تسمح بتوصيل كل الطلبات في d يوم.

مفيش مصفوفة مرتبة تبحث فيها. فيه سؤال: «لو السعة X، نقدر نخلص في d يوم؟» والجواب أيوه/لأ.

لو السعة كفاية، أي سعة أكبر منها كفاية برضه. وده اللي بيسمح بالبحث الثنائي.

## محاولتك الأولى

بتجرب كل سعة من 1 لحد المجموع. صح، بس بطيء جداً. والتحقق نفسه O(n)، فالمجموع O(n × sum).

البحث الثنائي بيقلل عدد التجارب من sum لـ log(sum).

## التشبيه

تخيل إنك بتظبط حرارة الدش. بتفتح المية، لو سخنة أوي بتقلل، لو باردة بتزود. مش بتجرب كل درجة من 0 لـ 100.

الحرارة مرتبة: كل ما تزود، تبقى أسخن. عشان كده بتوصل بسرعة.

**فين التشبيه بيقف؟** الدش بيدي إحساس فوري. في المسائل، التحقق ممكن يكون مكلف، فمحتاج تحسبه في التكلفة الكلية.

## الرسمة

```text
الأجوبة الممكنة:  [1, 2, 3, ..., 10, 11, ...]

التحقق(5)  = false
التحقق(8)  = false
التحقق(9)  = true
التحقق(10) = true
التحقق(11) = true

كل اللي بعد 9 كفاية. عايز أصغر واحد كفاية → 9.
```

## التتبع بالإيد

**المسألة:** شاحنة بتشيل `capacity`، وعندك `weights = [3, 2, 2, 4, 1, 4]`، ومطلوب `days = 3`.

**التحقق:**

```python
def can_finish(capacity):
    days_needed = 1
    current = 0
    for weight in weights:
        if current + weight > capacity:
            days_needed += 1
            current = 0
        current += weight
    return days_needed <= days
```

**البحث:**

```text
low = max(weights) = 4
high = sum(weights) = 16
target: أصغر capacity بحيث can_finish(capacity) صحيح

mid = 10 → can_finish(10) = true  (3,2,2 | 4,1 | 4 = 3 أيام)
high = 10
mid = 7  → can_finish(7)  = true  (3,2 | 2,4 | 1,4 = 3 أيام)
high = 7
mid = 5  → can_finish(5)  = true  (3,2 | 2 | 4,1) = 4 أيام → false
low = 6
mid = 6  → can_finish(6)  = true  (3,2 | 2,4 | 1,4) → true
high = 6
low = 6، high = 6 → النتيجة 6
```

**القالب:**

```python
def binary_search_answer(lo, hi, ok):
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

ده قالب «أصغر قيمة كفاية». للعكس (أكبر قيمة كفاية):

```python
def binary_search_answer_max(lo, hi, ok):
    while lo < hi:
        mid = lo + (hi - lo + 1) // 2
        if ok(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo
```

`+ 1` في الـ mid ضرورية عشان ما تعملش حلقة لانهائية.

## المعنى العلمي

البحث الثنائي على الإجابة بيتطلب 3 شروط:

1. **فضاء البحث مرتب**: الأجوبة أرقام أو قيم مرتبة.
2. **التحقق رتيب**: لو X كفاية، كل Y > X كفاية (أو العكس).
3. **التحقق ممكن**: دالة `ok(x)` ترجع True/False.

لو الشروط دي متحققة، أي مسألة تحسين ممكن تتحول لبحث.

**أمثلة مشهورة:**

| المسألة | الفضاء | التحقق |
|---|---|---|
| أقل سعة شاحنة | [max, sum] | نقدر نخلص في d يوم |
| أسرع وقت لطباعة k ورقة | [1, sum] | نقدر نطبع في t وقت |
| أقل مسافة بين بقرتين | [0, max-min] | نعرف نحط k بقرات |
| أقل عدد فيبوناتشي أكبر من n | [1, n] | fib(x) ≥ n |
| Square root | [0, x] | mid² ≤ x |

**الفرق عن البحث على المصفوفة:** هنا مفيش مصفوفة. إنت بتولّد القيمة الوسطى، وبتختبر خاصية. النتيجة إنك بتوصل للحد الفاصل بين False وTrue.

**الأساس:** البحث الثنائي هو طريقة لإيجاد **نقطة الانتقال** في دالة رتيبة. لما تلاقي الخاصية دي، المسألة بتبقى بحث ثنائي.

{{< warning title="غلطة شائعة: hi = mid - 1" >}}
في قالب «أصغر قيمة كفاية»، لو `ok(mid)` صح، لازم `hi = mid` مش `hi = mid - 1`. السبب: القيمة `mid` نفسها ممكن تكون الإجابة.

ولو عملت `hi = mid - 1`، ممكن تفوّت الإجابة، وترجع قيمة أصغر مش كفاية.

وفي الاتجاه التاني: `lo = mid` مع `mid = (lo + hi) // 2` بتعمل حلقة لانهائية لما `hi = lo + 1`. عشان كده القالب بيستخدم `lo = mid + 1` أو `mid = (lo + hi + 1) // 2`.
{{< /warning >}}

## كود

```python
def min_capacity(weights, days):
    def can_finish(capacity):
        needed = 1
        current = 0
        for weight in weights:
            if current + weight > capacity:
                needed += 1
                current = 0
            current += weight
        return needed <= days

    lo = max(weights)
    hi = sum(weights)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if can_finish(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def koko_eat_bananas(piles, hours):
    def can_finish(speed):
        total = 0
        for pile in piles:
            total += -(-pile // speed)
        return total <= hours

    lo = 1
    hi = max(piles)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if can_finish(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def min_distance(stalls, cows):
    stalls = sorted(stalls)

    def can_place(distance):
        count = 1
        last = stalls[0]
        for position in stalls[1:]:
            if position - last >= distance:
                count += 1
                last = position
                if count >= cows:
                    return True
        return False

    lo = 1
    hi = stalls[-1] - stalls[0]
    best = 0
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if can_place(mid):
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return best


print(min_capacity([3, 2, 2, 4, 1, 4], 3))
print(koko_eat_bananas([3, 6, 7, 11], 8))
print(min_distance([1, 2, 4, 8, 9], 3))
```

`-(-pile // speed)` هي قسمة بتقرّب لأعلى في بايثون. بتستخدم في حساب عدد الساعات لكل كومة.

## التعقيد

| الجزء | التعقيد |
|---|---|
| التحقق `ok(x)` | O(n) |
| البحث | O(log(range)) |
| الإجمالي | O(n log(range)) |

`range` هو الفرق بين `hi` و`lo`. في مسألة الشاحنة، `range = sum(weights)`، فالتعقيد O(n log(sum)). مع 10 آلاف شاحنة ومجموع مليون، ده تقريباً `10⁴ × 20` = 200 ألف عملية، بدل 10⁹.

## تمارين

**سهل:** لاقي الجذر التربيعي الصحيح لعدد، بالبحث الثنائي على الإجابة.

**متوسط:** عندك شوكولاتة بحجم `n×m`، وعايز تقسمها لمربعات بحجم `k×k` أكبر حجم ممكن، بحيث تاخد منها `k²` مربع على الأقل.

**تحدي:** لاقي أقل سرعة تحميل تخلي كل الملفات تتنزّل في وقت معين، مع اختلاف أحجام الملفات.

## بنستخدمه فين في الشغل

- ضبط الموارد: أقل رام تكفي لتشغيل خدمة.
- تحديد حدود الـ Rate Limit.
- تحسين أداء الشبكة (أقل bandwidth).
- تحديد أولوية توزيع المهام.
- أي مسألة «أقل حد يشتغل» أو «أكبر حد ينفع».

{{< bit state="thinking" >}}
سؤال يفرّقك: إزاي تعرف إن مسألة فيها بحث ثنائي على الإجابة؟ اسأل: «لو قيمة اشتغلت، هل الأكبر منها يشتغل برضه؟» لو الجواب أيوه (أو العكس بانتظام)، يبقى فيه بحث ثنائي. لو لأ، يبقى محتاج طريقة تانية. الخاصية دي هي كل الحكاية.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">شرط البحث الثنائي على الإجابة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bsa1" value="1"><span>الإجابة مصفوفة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bsa1" value="2"><span>التحقق رتيب (لو X كفاية، الأكبر كفاية)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bsa1" value="3"><span>الإجابة صغيرة</span></label>
</div>
<p class="quiz__explain">الرتابة هي اللي بتسمح بالبحث.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">في قالب «أصغر قيمة كفاية»، لما `ok(mid)` صح، بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bsa2" value="1"><span>hi = mid</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bsa2" value="2"><span>hi = mid - 1</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bsa2" value="3"><span>lo = mid + 1</span></label>
</div>
<p class="quiz__explain">عشان mid نفسه ممكن يكون الإجابة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">تعقيد البحث الثنائي على الإجابة (بتحقق O(n))؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bsa3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bsa3" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bsa3" value="3"><span>O(n log range)</span></label>
</div>
<p class="quiz__explain">كل تحقق O(n)، وفيه log(range) تحقق.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">مسألة «أكبر مسافة بين بقرتين»، بتعمل بحث على إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bsa4" value="1"><span>أماكن البقر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bsa4" value="2"><span>المسافة نفسها</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bsa4" value="3"><span>عدد البقر</span></label>
</div>
<p class="quiz__explain">المسافة هي الإجابة اللي بنبحث عليها.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه `mid = (lo + hi + 1) // 2` في قالب «أكبر قيمة كفاية»؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bsa5" value="1"><span>عشان ما تعملش حلقة لانهائية لما hi = lo + 1</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bsa5" value="2"><span>عشان أسرع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bsa5" value="3"><span>عشان دقة الأرقام</span></label>
</div>
<p class="quiz__explain">لو lo = mid، محتاج mid يقرّب لفوق.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: محسّن الشحن" >}}
اعمل برنامج بيحسب أقل سعة شاحنة لتوصيل طلبات في وقت معين.

**معايير النجاح:**
- بياخد أوزان الطلبات وعدد الأيام.
- بيطبع السعة المطلوبة والتوزيع على الأيام.
- بيشتغل على 10 آلاف طلب بسرعة (أقل من ثانية).
- بيتحقق إن التوزيع فعلاً في عدد الأيام المطلوب.

**تحدي إضافي:** ضيف قيد إن الشاحنة لازم ترجع لنقطة البداية كل يوم، واحسب تكلفة الرجوع.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تلاقي الجذر التربيعي لعدد بدون `sqrt`؟

**الإجابة:** بحث ثنائي على الإجابة في النطاق `[0, x]`. في كل خطوة، تحقق `mid² ≤ x`، ولو صح، الإجابة ممكن تكون أكبر، فتروح يمين.

اللي بيفرّقك: إنك تذكر إن النطاق ممكن يكون `[0, x]` أو `[0, x/2]` للأعداد الكبيرة، وإن دقة النتيجة بتحتاج شرط توقف (زي `abs(guess² - x) < 0.001`).
{{< /interview >}}

{{< summary >}}
- البحث الثنائي على الإجابة = بحث على قيمة، مش على فهرس.
- الشرط: التحقق رتيب.
- قالبان: أصغر كفاية، وأكبر كفاية.
- التعقيد O(n log range).
{{< /summary >}}

{{< again >}}
تخيل إنك بتظبط صوت الراديو. مش بتجرب كل تردد، بتلف العجلة، ولو الصوت وحش بتلف في اتجاه تاني. الإشارة بتبقى أوضح في اتجاه معين، فالطريقة بتشتغل. البحث على الإجابة كده: بتختبر قيمة، والنتيجة بتقولك تروح فين.
{{< /again >}}

{{< grandma >}}
زي ما تظبط كمية الملح في الأكل. لو قليل، تزود شوية. لو كتير، تقلل. مش بتجرب كل حبة ملح في المطبخ، بتوصل للكمية الصح بتجارب قليلة.
{{< /grandma >}}
