---
title: "الاحتمال"
level: "L2"
weight: 10
date: 2026-03-08
tags: ["math", "probability"]
description: "الاحتمال مش تخمين، هو عدّ. بتعدّ الحالات اللي بتهمك، وتقسم على كل الحالات. المشكلة كلها في العدّ الصح."
---

{{< learn >}}
- تحسب احتمال حدث بسيط ومركب.
- تستخدم قاعدة الجمع والضرب.
- تفرّق بين الأحداث المستقلة وغير المستقلة.
- تفهم الاحتمال المكمّل وتستخدمه للتبسيط.
{{< /learn >}}

{{< prereq >}}
درس العدّ والتوافيق.
{{< /prereq >}}

## المشكلة

لعبة: ترمي حجرين نرد. إيه احتمال إن المجموع 7؟

أغلب الناس بتقول «المجموعات اللي بتدي 7 هي 6، يبقى 6/12 = نصف». غلط. لأن عدد الحالات الكلي 36، والقسمة على 12 مش مبررة.

المشكلة إن العدّ محتاج يكون على الحالات **المتساوية في الاحتمال**.

## محاولتك الأولى

بتعدّ الحالات اللي بتهمك وتحاول تخمّن المقام. ده أصل معظم الأخطاء.

الطريقة الصح: عدّ كل الحالات الممكنة أولاً (بشكل متساوي الاحتمال)، وبعدين عدّ اللي بتهمك.

## التشبيه

الاحتمال زي ما تقسم كيكة على عدد الأجزاء المتساوية. لو عندك 6 أجزاء متساوية، وأخدت 2، يبقى نصيبك 2/6.

لو الأجزاء مش متساوية، القسمة على 6 غلط. لازم توزن كل جزء بحجمه.

**فين التشبيه بيقف؟** الكيكة ملموسة وممكن تتقطع بشكل غير متساوي. الحالات في الاحتمال لازم تكون متساوية، وده بيفرض عليك تختار «الحالة الأولية» صح.

## الرسمة

```text
حجرين نرد: 6 × 6 = 36 حالة متساوية

المجموع = 7:
(1,6) (2,5) (3,4) (4,3) (5,2) (6,1)
= 6 حالات

P(7) = 6/36 = 1/6
```

## التتبع بالإيد

**تعريف الاحتمال:**

```text
P(A) = عدد الحالات اللي A بيحصل فيها / عدد كل الحالات
```

الشرط: كل الحالات متساوية في الاحتمال.

**المكمّل:** `P(A) + P(not A) = 1`.

مفيد جداً لما «مش A» أسهل في العدّ.

مثال: احتمال إن مجموع حجرين 7 على الأقل مرة في 3 رميات.

- مباشر: صعب (ممكن مرة، مرتين، تلاتة، مع تداخل).
- مكمّل: مفيش 7 خالص في التلاتة.
  - `P(مفيش 7) = (5/6)³ = 125/216`
  - `P(مرة على الأقل) = 1 - 125/216 = 91/216 ≈ 0.42`

**قاعدة الجمع:** لو A وB متنافيين (مش ممكن يحصلوا مع بعض):

```text
P(A or B) = P(A) + P(B)
```

**قاعدة الضرب:** لو A وB مستقلين:

```text
P(A and B) = P(A) × P(B)
```

مثال: رمي عملتين، احتمال الاتنين صورة = `0.5 × 0.5 = 0.25`.

**لو مش مستقلين:** `P(A and B) = P(A) × P(B|A)`.

## المعنى العلمي

الاحتمال في الرياضيات هو **دالة** من مجموعة الأحداث لـ [0,1]، بتحقق:

1. `P(Ω) = 1` (الحدث الأكيد).
2. `P(∅) = 0`.
3. لو A وB متنافيين، `P(A ∪ B) = P(A) + P(B)`.

الاحتمال **التكراري** (Frequentist) معناه نسبة الحدوث على المدى الطويل.

الاحتمال **الذاتي** (Bayesian) معناه درجة الاعتقاد، وبيتحدّث بالبيانات.

في الكود، `random.random()` بيرجع رقم بين 0 و1. محاكاة (Simulation) بترمي الحدث ملايين مرة وتشوف النسبة — دي طريقة **Monte Carlo**.

```python
import random

def estimate_p_seven(trials):
    hits = 0
    for _ in range(trials):
        a = random.randint(1, 6)
        b = random.randint(1, 6)
        if a + b == 7:
            hits += 1
    return hits / trials
```

لو شغّلتها على مليون، هتلاقي حوالي 0.1667.

{{< warning title="غلطة شائعة: احتمال الاتحاد" >}}
`P(A or B) = P(A) + P(B)` بس لو متنافيين.

لو مش متنافيين:
```text
P(A ∪ B) = P(A) + P(B) − P(A ∩ B)
```

مثال: احتمال إن رقم في نرد زوجي أو أكبر من 4.
- زوجي: 2,4,6 (3/6)
- أكبر من 4: 5,6 (2/6)
- مشترك: 6 (1/6)
- الصح: 3/6 + 2/6 − 1/6 = 4/6

لو جمعت على طول، هتطلع 5/6، وده غلط.
{{< /warning >}}

## كود

```python
import random
from itertools import product

def exact_probability(predicate):
    outcomes = list(product(range(1, 7), repeat=2))
    hits = [o for o in outcomes if predicate(*o)]
    return len(hits) / len(outcomes)


print("P(sum=7):", exact_probability(lambda a, b: a + b == 7))
print("P(sum>=10):", exact_probability(lambda a, b: a + b >= 10))
print("P(doubles):", exact_probability(lambda a, b: a == b))


def simulate(predicate, trials=100_000):
    hits = 0
    for _ in range(trials):
        a = random.randint(1, 6)
        b = random.randint(1, 6)
        if predicate(a, b):
            hits += 1
    return hits / trials


print("محاكاة:", simulate(lambda a, b: a + b == 7))
```

`exact_probability` بتمدّ كل الحالات. `simulate` بتجرّب عشوائي. الاتنين لازم يقربوا من بعض.

## التعقيد

الحساب النظري **O(عدد الحالات)** لو بتعدّ، وأسرع لو عندك صيغة.

المحاكاة **O(trials)**، ودقتها بتزيد بـ `1/√trials`. عشان تضاعف الدقة، محتاج 4 أضعاف المحاولات.

## تمارين

**سهل:** احتمال إن رقم في نرد يطلع أكبر من 4.

**متوسط:** ترمي 3 عملات. احتمال إن فيه صورة واحدة على الأقل.

**تحدي:** في مجموعة 30 شخص، احتمال إن فيه شخصين نفس تاريخ الميلاد. احسبها نظرياً وبالمحاكاة، وقارن بالحدس.

## بنستخدمه فين في الشغل

- تحليل البيانات والتنبؤ.
- الألعاب: احتمالات المكافآت.
- الأمن: تقدير احتمالية هجوم.
- Machine Learning: كل الموديلات بتتعلّم احتمالات.
- اختبار البرمجيات: Property-Based Testing بيولّد مدخلات عشوائية.

{{< bit state="thinking" >}}
حاجة بتصدم الناس: في غرفة 23 شخص، احتمال إن اتنين نفس تاريخ الميلاد أكبر من 50%. مش لأن الأرقام غريبة، لأن عدد الأزواج = C(23,2) = 253، وكل زوج احتمال 1/365. الحساب بيغلب الحدس.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">احتمال مجموع 7 بحجرين نرد؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pr1" value="1"><span>6/12 = 1/2</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pr1" value="2"><span>1/12</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pr1" value="3"><span>6/36 = 1/6</span></label>
</div>
<p class="quiz__explain">36 حالة، 6 منها بتدي 7.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">احتمال صورة في عملتين مرتين متتاليتين؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pr2" value="1"><span>1/4</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pr2" value="2"><span>1/2</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pr2" value="3"><span>3/4</span></label>
</div>
<p class="quiz__explain">0.5 × 0.5 = 0.25.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`P(A) + P(not A)` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pr3" value="1"><span>0</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pr3" value="2"><span>1</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pr3" value="3"><span>0.5</span></label>
</div>
<p class="quiz__explain">واحد بيكمل التاني.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`P(A or B)` لو مش متنافيين؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pr4" value="1"><span>P(A)+P(B)−P(A∩B)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pr4" value="2"><span>P(A)+P(B)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pr4" value="3"><span>P(A)×P(B)</span></label>
</div>
<p class="quiz__explain">لازم تطرح الجزء المشترك.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">المحاكاة بـ 1 مليون محاولة، دقتها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pr5" value="1"><span>تقريباً 0</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pr5" value="2"><span>بتزيد خطياً مع المحاولات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pr5" value="3"><span>بتزيد بـ 1/√n</span></label>
</div>
<p class="quiz__explain">عشان كده تضاعف الدقة محتاج 4 أضعاف المحاولات.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: محاكي نرد" >}}
اعمل برنامج بيحسب احتمالات مختلفة لحجرين نرد، نظرياً وبالمحاكاة.

**معايير النجاح:**
- بيحسب 5 أحداث مختلفة.
- بيطبع النتيجة النظرية والمحاكاة والفرق.
- بيطبع عدد المحاولات المستخدمة.
- الفرق أقل من 0.01 مع مليون محاولة.

**تحدي إضافي:** زوّد المحاولات تدريجياً (1000، 10000، 100000، مليون) وارسم الفرق.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين Independent وMutually Exclusive؟

**الإجابة:** مستقلين معناها إن حدوث واحد مابيغيّرش احتمال التاني: `P(A|B) = P(A)`. متنافيين معناها إنهم مابيحصلوش مع بعض: `P(A ∩ B) = 0`.

اللي بيفرّقك: إنك توضح إن الحاجتين مختلفين تماماً: رمي عملتين مستقلين، لكن مش متنافيين. طلوع صورة وطلوع نقش في نفس الرمية متنافيين، لكن مش مستقلين.
{{< /interview >}}

{{< summary >}}
- الاحتمال = الحالات اللي بتهمك / كل الحالات المتساوية.
- المكمّل بيبسّط كتير من المسائل.
- `P(A∪B) = P(A)+P(B)−P(A∩B)`.
- المستقلين بيتضاربوا، غير المستقلين محتاجين شرطي.
{{< /summary >}}

{{< again >}}
تخيل إنك بتخمّن إيه اللي هيطلع من الشنطة. لو الشنطة فيها 10 كرات، 3 فيهم حمرة، احتمال الأحمر 3/10. مش لأنك بتشوف، لأنك بتعدّ. الاحتمال عدّ بلبس تخمين.
{{< /again >}}

{{< grandma >}}
زي ما تقول «احتمال المطر النهاردة 70%». معناه إن من كل 10 أيام شبه النهاردة، 7 بيمطروا. مش معناه إن فيه 7 سحابات.
{{< /grandma >}}
