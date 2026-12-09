---
title: "الكسور والنسب والمعادلات"
level: "L2"
weight: 1
date: 2026-02-18
tags: ["math"]
description: "أكتر حاجة هتوقفك في الكود مش الخوارزمية، هي معادلة بسيطة مش عارف تعزلها. هنا بنراجعها بشكل عملي."
---

{{< learn >}}
- تحل معادلة من الدرجة الأولى والثانية بإيدك.
- تحوّل بين كسر وعشري ونسبة مئوية.
- تعزل متغير في معادلة فيها كسور.
- تعرف ليه القسمة على صفر ممنوعة رياضياً.
{{< /learn >}}

{{< prereq >}}
مفيش. الدرس ده بداية L2. محتاج بس الهدوء والحساب.
{{< /prereq >}}

## المشكلة

بتكتب كود لحساب سعر بعد خصم، وبتطلع النتيجة غلط. بتبص على المعادلة:

```text
السعر النهائي = السعر × (1 - الخصم)
```

لو الخصم 20%، كتبت `1 - 20` بدل `1 - 0.20`، وطلع سعر سالب.

المشكلة مش في الكود. المشكلة إن النسبة المئوية والكسر والعشري بيتلخبطوا في الدماغ.

## محاولتك الأولى

بتقول «هحفظ القانون». الحفظ بيشتغل في الامتحان، وبيفشل في الشغل لأن كل مسألة بتتقنع بشكل مختلف.

اللي هينفع: تفهم إن المعادلة ميزان. أي حاجة تعملها في ناحية، لازم تعملها في التانية.

## التشبيه

المعادلة زي **ميزان**. الناحية الشمال والناحية اليمين متساويين.

لو ضفت كيلو على الشمال، لازم تضيف كيلو على اليمين عشان الميزان يفضل متوازن. نفس الفكرة مع الجمع والضرب والقسمة.

**فين التشبيه بيقف؟** الميزان بيقيس وزن. المعادلة بتعبّر عن علاقة، وممكن يكون ليها أكتر من حل (زي المعادلة التربيعية).

## الرسمة

```text
2x + 6 = 14
   -6      -6        اطرح 6 من الناحيتين
2x     = 8
  ÷2      ÷2        اقسم على 2
x      = 4
```

## التتبع بالإيد

**مثال 1: معادلة فيها كسور.**

```text
x/3 + 2 = 5
x/3 = 3            اطرح 2
x = 9              اضرب في 3
```

**مثال 2: معادلة من الدرجة الثانية.**

```text
x² - 5x + 6 = 0
```

الحل بالقانون: `x = (-b ± √(b²-4ac)) / 2a`

| الرمز | القيمة |
|---|---|
| a | 1 |
| b | -5 |
| c | 6 |
| b²-4ac | 25 - 24 = 1 |
| √1 | 1 |
| x₁ | (5+1)/2 = 3 |
| x₂ | (5-1)/2 = 2 |

الحلين 2 و3. تحقق: `2+3=5` (معامل b بالسالب) و`2×3=6`. ده اسمه **Vieta's formulas**، ومفيد للتحقق السريع.

**المميز (Discriminant):**

| b²-4ac | عدد الحلول الحقيقية |
|---|---|
| أكبر من 0 | حلين |
| يساوي 0 | حل واحد مكرر |
| أصغر من 0 | مفيش حل حقيقي |

**النسب:**

| الشكل | المعنى |
|---|---|
| 20% | 20/100 = 0.20 |
| 1/4 | 0.25 = 25% |
| 3:2 | 3 أجزاء لكل جزئين |

النسبة `3:2` معناها إن المجموع 5 أجزاء. لو المجموع 50، الجزء 10، فالكميتين 30 و20.

## المعنى العلمي

**الكسور:** أي كسر `a/b` معناه قسمة. لو b=0، العملية غير معرّفة، لأن السؤال «كام مرة الصفر يدخل في a؟» مالوش إجابة.

عشان كده بايثون بيرمي `ZeroDivisionError`، و`0.0` في float بيدي `inf` (لانهائي) أو `nan` (مش رقم).

**المعادلة الخطية** `ax + b = 0` ليها حل واحد لو `a ≠ 0`. لو `a = 0`:
- و `b = 0`: كل قيمة حل (حلول لا نهائية).
- و `b ≠ 0`: مفيش حل.

ده مش تفصيل نظري. في الكود، لو بتقسم على `a` وممكن يكون صفر، لازم تتحقق قبلها.

{{< warning title="غلطة شائعة: النسبة المئوية" >}}
الخصم 20% معناه تضرب في `0.8`، مش تطرح `20`.

```python
price = 200
discount = 20
final = price * (1 - discount / 100)
print(final)
```

لو نسيت `/100`، الناتج `200 × (1-20) = -3800`. البرنامج مش هيرمي خطأ، هيعطيك رقم غلط بهدوء. ده أخطر نوع أخطاء.
{{< /warning >}}

## كود

```python
import math


def solve_linear(a, b):
    if a == 0:
        if b == 0:
            return "حلول لا نهائية"
        return "مفيش حل"
    return -b / a


def solve_quadratic(a, b, c):
    if a == 0:
        return solve_linear(b, c)
    delta = b * b - 4 * a * c
    if delta < 0:
        return "مفيش حل حقيقي"
    root = math.sqrt(delta)
    return ((-b + root) / (2 * a), (-b - root) / (2 * a))


print(solve_linear(2, -8))
print(solve_quadratic(1, -5, 6))
print(solve_quadratic(0, 2, -8))
```

لاحظ إننا بنتعامل مع `a == 0` قبل القسمة. ده اللي بيفرق بين كود بيشتغل وكود بيقع في الإنتاج.

## التعقيد

حل المعادلة الخطية **O(1)**. التربيعية **O(1)**، بس فيها `sqrt` وده عملية عائمة.

في الكود المالي، ما تستخدمش float للفلوس. `0.1 + 0.2 != 0.3`. استخدم `decimal.Decimal` أو خزّن بالقروش كأعداد صحيحة.

## تمارين

**سهل:** حل `3x + 7 = 22` بإيدك، وبعدين بالكود.

**متوسط:** سعر 500، عليه خصم 15%، وبعدين ضريبة 14% على السعر بعد الخصم. احسب النهائي.

**تحدي:** اكتب دالة بتاخد نسبة وتطلع أبسط صورة للكسر (مثلاً 25% → 1/4). استخدم القاسم المشترك الأكبر.

## بنستخدمه فين في الشغل

- حساب الخصومات والضرائب.
- تحويل الوحدات (ثواني لدقايق، بايت لميجا).
- معايرة الرسوم البيانية (Scaling).
- أي معادلة في تحليل بيانات أو رسم بياني.

{{< bit state="thinking" >}}
سؤال يستحق تفكير: ليه بنكتب `1 - discount/100` بدل `1 - discount`? لأن النسبة أصلاً «لكل 100». لما تحول النسبة لكسر، بتبقى جاهزة للضرب. أي نسبة في الكود لازم تتحول لكسر قبل أي عملية.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">خصم 25% على 80. الناتج؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fr1" value="1"><span>55</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fr1" value="2"><span>20</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fr1" value="3"><span>60</span></label>
</div>
<p class="quiz__explain">80 × 0.75 = 60.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`x² - 4 = 0` حلولها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fr2" value="1"><span>2 بس</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fr2" value="2"><span>2 و -2</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fr2" value="3"><span>4 و -4</span></label>
</div>
<p class="quiz__explain">x² = 4، فالحل ±2.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">لو المميز (b²-4ac) أصغر من صفر؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fr3" value="1"><span>مفيش حل حقيقي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fr3" value="2"><span>حل واحد</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fr3" value="3"><span>حلين</span></label>
</div>
<p class="quiz__explain">الجذر التربيعي لعدد سالب مش حقيقي.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">النسبة 3:2 ومجموع الكميتين 50. الكميتين؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fr4" value="1"><span>3 و2</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fr4" value="2"><span>30 و20</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fr4" value="3"><span>25 و25</span></label>
</div>
<p class="quiz__explain">5 أجزاء، كل جزء 10.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">المعادلة `0x + 5 = 0`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fr5" value="1"><span>x = 0</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fr5" value="2"><span>حلول لا نهائية</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fr5" value="3"><span>مفيش حل</span></label>
</div>
<p class="quiz__explain">5 = 0 مستحيل.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: حاسبة أسعار" >}}
اعمل دالة بتحسب السعر النهائي بعد خصم وضريبة، وبترفض النسب غير المنطقية.

**معايير النجاح:**
- بتاخد السعر، الخصم %، الضريبة %.
- بترفض خصم أكبر من 100 أو سالب.
- بتطبع تفصيل الحساب خطوة خطوة.
- بتستخدم `Decimal` للفلوس.

**تحدي إضافي:** خليها تجيب نسبة الخصم اللي توصل لسعر هدف معين.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** ليه 0.1 + 0.2 مختلفة عن 0.3 في الكود؟

**الإجابة:** لأن الأعداد العشرية بتتخزن بنظام IEEE 754 الثنائي، وبعض الكسور زي 0.1 مالهاش تمثيل ثنائي دقيق. الفرق الصغير بيتجمع ويظهر في المقارنة.

اللي بيفرّقك: إنك تذكر إن الحل `Decimal` أو مقارنة بفارق صغير `abs(a-b) < 1e-9`، وإن المشكلة في التمثيل مش في اللغة.
{{< /interview >}}

{{< summary >}}
- المعادلة ميزان: كل عملية على الناحيتين.
- النسبة المئوية كسر: ÷ 100 قبل أي حساب.
- المميز بيحدد عدد الحلول.
- الفلوس بـ Decimal مش float.
{{< /summary >}}

{{< again >}}
تخيل إن المعادلة زي ميزان في سوق. لو عايز تعرف وزن حاجة، بتوازنها بحاجات معروفة. كل ما تشيل من ناحية، تشيل من التانية. الحل هو الوزن اللي بيوازن.
{{< /again >}}

{{< grandma >}}
زي ما بتقسم كيكة على ولادك: لو عايز نصيب كل واحد، بتقسم العدد على عدد الولاد. لو عدد الولاد صفر، مفيش حد تدي له، والسؤال مالوش معنى.
{{< /grandma >}}
