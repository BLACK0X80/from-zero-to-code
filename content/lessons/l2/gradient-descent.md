---
title: "Gradient Descent بالإيد"
level: "L2"
weight: 18
date: 2026-12-09
tags: ["math", "ai", "calculus"]
description: "أشهر خوارزمية في التعلم الآلي، مبنية على فكرة واحدة: امشي عكس الميل. هنا بتنفذها بنفسك من غير مكتبة."
reviewed: false
---

{{< learn >}}
- تنفذ Gradient Descent لبعد واحد.
- تفهم Learning Rate ومشاكلها.
- تفرّق بين Batch وStochastic.
- تفهم Local Minimum وPlateau.
{{< /learn >}}

{{< prereq >}}
درس النهايات والمشتقات، ودرس المصفوفات.
{{< /prereq >}}

## المشكلة

عندك بيانات: ساعات المذاكرة والدرجة. عايز خط مستقيم يتوقع الدرجة من الساعات.

الخط هو `y = w·x + b`. المشكلة: إيه أحسن w وb؟

«أحسن» معناها أقل خطأ. والخطأ بيتقاس بمتوسط مربعات الفروق (MSE).

## محاولتك الأولى

بتجرب قيم w وb عشوائية. لو عندك بعدين، ممكن. لكن موديل حقيقي ممكن يكون فيه ملايين بارامتر. التجربة العشوائية مستحيلة.

Gradient Descent بيحل ده: بيبدأ من أي نقطة، وبيمشي في اتجاه التقليل.

## التشبيه

إنت على جبل في الضباب. مش شايف، لكن حاسس بميل الأرض. بتنزل في اتجاه الميل، خطوة صغيرة، وتكرر.

لو الخطوة كبيرة، ممكن تقع في وادي تاني أو متوصلش. لو صغيرة، بتوصل بس ببطء.

**فين التشبيه بيقف؟** الجبل ليه وديان كتير. الخوارزمية بتوصل لوادي، مش بالضرورة أعمق واحد. ده Local Minimum.

## الرسمة

```text
Loss(w) = (w·x + b − y)²  متوسط

                  \
                   \      ← الميل موجب: نقلل w
                    \
        _____        \____
       /     \            ← الميل سالب: نزيد w
      /       \____
     القاع (w المناسب)
```

## التتبع بالإيد

**البعد الواحد:** `f(w) = (w − 3)²`.

المشتقة: `f'(w) = 2(w − 3)`.

نبدأ من w = 10، α = 0.1:

| الخطوة | w | المشتقة | w الجديد |
|---|---|---|---|
| 0 | 10 | 14 | 10 − 1.4 = 8.6 |
| 1 | 8.6 | 11.2 | 8.6 − 1.12 = 7.48 |
| 2 | 7.48 | 8.96 | 6.58 |
| 3 | 6.58 | 7.16 | 5.87 |
| 4 | 5.87 | 5.74 | 5.29 |
| 5 | 5.29 | 4.58 | 4.83 |

لاحظ إن الخطوات بتصغر. السبب إن المشتقة بتصغر لما نقرب من القاع. عند القاع، المشتقة صفر، فالتحديث بيقف. ده بالظبط اللي عايزينه.

**الانحدار الخطي:** `loss = (1/n) Σ(wx_i + b − y_i)²`.

المشتقات:
- `dL/dw = (2/n) Σ x_i(wx_i + b − y_i)`
- `dL/db = (2/n) Σ (wx_i + b − y_i)`

التحديث:
```text
w = w − α × dL/dw
b = b − α × dL/db
```

## المعنى العلمي

**Learning Rate (α):**
- صغير: وصول بطيء، لكن مستقر.
- كبير: قفزات، ممكن يتجاوز القاع، وممكن يتفرقع.
- متكيف (Adaptive): يبدأ كبير ويصغر.

**أنواع:**

| النوع | بيستخدم كام مثال في كل خطوة |
|---|---|
| Batch GD | كل البيانات |
| Stochastic GD | مثال واحد |
| Mini-batch GD | دفعة صغيرة (32-256) |

Mini-batch هو الأكثر استخداماً: توازن بين السرعة والاستقرار، وممكن يستفيد من GPU.

**مشاكل:**
- **Local Minimum:** قاع مش أعمق قاع.
- **Plateau:** منطقة شبه مستوية، التعلم بيبطأ.
- **Saddle Point:** مش قاع ولا قمة، المشتقة صفر لكن الاتجاه مش واضح.
- **Vanishing Gradient:** المشتقة بتصغر جداً، التحديث بيبقى مهمل.

{{< warning title="غلطة شائعة: α كبيرة" >}}
لو α كبيرة، التحديث ممكن يقفز فوق القاع. جرب:

```python
w = 10
for _ in range(10):
    w = w - 2.0 * 2 * (w - 3)
```

ده هيطلع قيمة بتتأرجح أو بتكبر. الحل: قلل α، أو استخدم Rate Decay.

في الممارسة، ابدأ بـ 0.01 أو 0.001، وزوّد/قلل حسب الـ Loss.
{{< /warning >}}

## كود

```python
def gradient_descent_1d(start, lr=0.1, steps=30):
    w = start
    history = []
    for _ in range(steps):
        grad = 2 * (w - 3)
        w = w - lr * grad
        history.append(round(w, 4))
    return history


print(gradient_descent_1d(10))


def linear_regression(xs, ys, lr=0.01, epochs=1000):
    w, b = 0.0, 0.0
    n = len(xs)
    for epoch in range(epochs):
        dw = 0.0
        db = 0.0
        for x, y in zip(xs, ys):
            pred = w * x + b
            error = pred - y
            dw += 2 * error * x / n
            db += 2 * error / n
        w -= lr * dw
        b -= lr * db
        if epoch % 200 == 0:
            loss = sum((w*x + b - y)**2 for x, y in zip(xs, ys)) / n
            print(epoch, "w:", round(w, 3), "b:", round(b, 3), "loss:", round(loss, 3))
    return w, b


xs = [1, 2, 3, 4, 5]
ys = [2, 4, 6, 8, 10]
print(linear_regression(xs, ys))
```

البيانات هنا من خط `y = 2x` بالظبط. بعد التدريب، المفروض `w ≈ 2` و`b ≈ 0`.

## التعقيد

كل Epoch على n مثال وd خاصية:
- Batch: **O(n × d)**.
- Stochastic: **O(d)** لكل مثال.
- Mini-batch: **O(b × d)** لكل دفعة.

عدد الـ Epochs بيتحدد بالتجربة، ومفيش رقم سحري.

## تمارين

**سهل:** نفّذ Gradient Descent على `f(x) = (x+2)²`، وقارن بـ α = 0.01 و0.5.

**متوسط:** اعمل Linear Regression على بيانات فيها ضجيج، واطبع الـ Loss كل 100 خطوة.

**تحدي:** نفّذ Gradient Descent على دالة لها قاعين، وجرب نقطتين بداية مختلفتين، واشرح النتيجة.

{{< solution >}}

**سهل:** `f(x) = (x+2)²`، مشتقته `f'(x) = 2(x+2)`. القاع عند `x = -2`، لأن المربع مش سالب.

```python
def gradient_descent(start, alpha, steps=500):
    x = start
    for _ in range(steps):
        x = x - alpha * 2 * (x + 2)
    return x


for alpha in [0.001, 0.01, 0.1, 0.5]:
    print(alpha, round(gradient_descent(10, alpha), 6))
```

الناتج:
```text
0.001 2.410135
0.01 -1.999508
0.1 -2.0
0.5 -2.0
```

قارن: `α = 0.001` بطيء جداً، وبعد 500 خطوة لسه في `2.41` مش `-2`. `α = 0.01` وصل `-1.9995`، قريب جداً. `α = 0.1` و`0.5` وصلوا `-2.0` بالظبط.

ليه `0.5` شغال والحد النظري للنزول على دالة تربيعية حدود `α < 1` (هنا `2α < 1` يعني `α < 0.5`)؟ لأن القيمة اللي طلعت `-2.0` بعد التقريب، مش بالظبط. جرّب `α = 0.51` وهتلاقي الرقم بيبعد بدل ما يقرب. حد الاستقرار مش نظري بس، وبيتحسب من شكل الدالة.

`α` صغير = خطوات كتير. `α` كبير = ممكن يتجاوز القاع ويفضل يتأرجح أو يبعد. الاختيار العملي بيبدأ صغير ويزيد تدريجياً.

**متوسط:** Linear Regression بـ Gradient Descent، مع تطبيع المدخلات.

```python
import random


def make_data():
    random.seed(1)
    xs = list(range(20))
    ys = [3 * x + 5 + random.uniform(-2, 2) for x in xs]
    return xs, ys


xs, ys = make_data()
mean_x = sum(xs) / len(xs)
span_x = max(xs) - min(xs)
scaled = [(x - mean_x) / span_x for x in xs]

weight = 0.0
bias = 0.0
learning_rate = 0.1

for epoch in range(2001):
    grad_w = sum(-2 * sx * (y - (weight * sx + bias)) for sx, y in zip(scaled, ys)) / len(scaled)
    grad_b = sum(-2 * (y - (weight * sx + bias)) for sx, y in zip(scaled, ys)) / len(scaled)
    weight -= learning_rate * grad_w
    bias -= learning_rate * grad_b

    if epoch % 500 == 0:
        loss = sum((y - (weight * sx + bias)) ** 2 for sx, y in zip(scaled, ys)) / len(scaled)
        print(epoch, round(weight, 3), round(bias, 3), round(loss, 3))
```

الناتج:
```text
0 1.051 6.693 1007.12
500 57.048 33.463 1.614
1000 57.053 33.463 1.614
1500 57.053 33.463 1.614
2000 57.053 33.463 1.614
```

الـ Loss نزل من `1007` لـ `1.614` وثبت. القيمة الحقيقية للبيانات دي `w = 3` و`b = 5` تقريباً مع الضجيج.

الوزن طلع `57` مش `3`؟ لأن المقياس اتغير. `weight` محسوب على المدخلات المطبّعة، فرجّعه للمقياس الأصلي:

```text
w_original = weight / span_x = 57.05 / 19 ≈ 3.003
b_original = bias - (weight * mean_x / span_x) ≈ 4.936
```

وطلعوا قريبين من `3` و`5` جداً.

**أهم درس هنا:** من غير التطبيع، `x` بيوصل 19 و`x²` بتوصل 361، فالـ gradient بيبقى ضخم والتدريب بينفجر (جربتها وطلعت `OverflowError`). التطبيع بيخلي التدريب مستقر.

**تحدي:** دالة بقاعين: `f(x) = x⁴ - 4x² + x`. مشتقتها `f'(x) = 4x³ - 8x + 1`.

```python
def f_dash(x):
    return 4 * x ** 3 - 8 * x + 1


def descend(start, alpha=0.01, steps=2000):
    x = start
    for _ in range(steps):
        x = x - alpha * f_dash(x)
    return x


for start in [-2.5, 2.5, 0.1]:
    print(start, "->", round(descend(start), 4))
```

الناتج:
```text
-2.5 -> -1.473
2.5 -> 1.347
0.1 -> -1.473
```

القاعين مش متساويين في الارتفاع لأن الحد `+x` بيكسر التماثل. `start = 2.5` وقع في القاع اليمين (1.347)، و`start = -2.5` و`0.1` وقعوا في القاع الشمال (`-1.473`).

النتيجة المهمة: **نقطة البداية بتحدد أي قاع توصل له**. Gradient Descent مضمونة توصل لقاع **محلي**، مش القاع العام. لو بدأت في منطقة جذب القاع الشمال، مش هتخرج منها ولو القاع التاني أعمق.

دي مشكلة حقيقية في تدريب الشبكات العصبية، والسبب إن دالة الخطأ فيها ملايين القيعان المحلية. الحلول العملية (momentum، بدايات مختلفة، learning rate متغير) كلها مشكلات محاولة للخروج من القاع المحلي.

ملاحظة: عند `x = 0` المشتقة `1` مش صفر، فالنقطة دي مش قاع ولا قمة. حللت `4x³ - 8x + 1 = 0` عددياً، وطلعت نقطة حرجة عند `x ≈ 0.126`، والمشتقة التانية `f''(x) = 12x² - 8` سالبة عندها، فدي **قمة** فصلت بين القاعين.

تحذير من تجربة حقيقية: لو بدأت من `x = 10` بـ `α = 0.01`، التدريب بينفجر ويطلع `OverflowError`، لأن المشتقة عند 10 كبيرة جداً (`4×1000 - 80 + 1 ≈ 3921`)، والخطوة بتقفز لرقم أكبر، وبعدها المشتقة بتكبر أكتر. الدالة من الدرجة الرابعة مش مستقرة على كل نقاط البداية، وده بيفرّق عن الحالة التربيعية اللي كانت بتتحمل `α` كبير.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تدريب أي موديل تعلم آلي.
- تحسين المعاملات في المحاكاة.
- ضبط الأوزان في الشبكات العصبية.
- حل مشاكل التحسين في العمليات.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه بنستخدم Mini-batch بدل كل البيانات؟ لأن كل البيانات بطيئة والذاكرة محدودة. ومثال واحد فيه ضجيج كتير. الـ Mini-batch بيدي تقدير كويس للمشتقة بتكلفة أقل، وكمان الضجيج بيساعد في الهروب من Local Minimum.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Gradient Descent بيتحرك في أنهي اتجاه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd1" value="1"><span>نفس اتجاه المشتقة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd1" value="2"><span>عكس اتجاه المشتقة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd1" value="3"><span>عشوائي</span></label>
</div>
<p class="quiz__explain">عشان نقلل الدالة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">α كبيرة جداً بتسبب؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd2" value="1"><span>وصول أسرع دايماً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd2" value="2"><span>مفيش تأثير</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd2" value="3"><span>تأرجح أو عدم استقرار</span></label>
</div>
<p class="quiz__explain">بتتجاوز القاع.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Stochastic GD بتستخدم كام مثال؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd3" value="1"><span>واحد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd3" value="2"><span>كل البيانات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd3" value="3"><span>32-256</span></label>
</div>
<p class="quiz__explain">التالت هو Mini-batch.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">عند القاع، المشتقة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd4" value="1"><span>كبيرة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd4" value="2"><span>صفر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd4" value="3"><span>سالبة</span></label>
</div>
<p class="quiz__explain">فالتحديث بيقف.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه Mini-batch شائع؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd5" value="1"><span>لأنه أبطأ</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd5" value="2"><span>لأنه بيستخدم كل البيانات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd5" value="3"><span>توازن بين السرعة والاستقرار</span></label>
</div>
<p class="quiz__explain">وأيضاً بيستفيد من GPU.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: تعلم خط" >}}
اعمل برنامج بيدرّب Linear Regression على بيانات حقيقية.

**معايير النجاح:**
- بيقرا البيانات من ملف.
- بيطبع الـ Loss كل 200 خطوة.
- بيوقف لو الـ Loss مش بيتحسن.
- بيرسم الخط النهائي مقابل البيانات (نصياً).

**تحدي إضافي:** ضيف تطبيع (Normalization) للبيانات، وشوف أثره على سرعة التعلم.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين Batch وStochastic وMini-batch؟

**الإجابة:** Batch بيحسب المشتقة على كل البيانات: مستقر لكن بطيء. Stochastic على مثال واحد: سريع لكن ضجيج عالي. Mini-batch وسط: بيدي تقدير كويس بتكلفة أقل، وبيستخدم الـ GPU.

اللي بيفرّقك: إنك تذكر إن الـ Mini-batch هو الافتراضي في الممارسة، وإن حجم الدفعة بيعتمد على الذاكرة.
{{< /interview >}}

{{< summary >}}
- Gradient Descent: `w = w − α·grad`.
- α بتحدد حجم الخطوة، كبيرة = عدم استقرار.
- Batch / Stochastic / Mini-batch.
- Local Minimum وPlateau مشاكل حقيقية.
{{< /summary >}}

{{< again >}}
تخيل إنك بتظبط درجة حرارة التكييف. لو الجو حر، بتنزّلها. لو بردت، بترفعها. بتفضل تعدّل لحد ما توصل للدرجة المريحة. الـ Loss هو إحساسك بالجو، والمشتقة هي اتجاه التعديل.
{{< /again >}}

{{< grandma >}}
زي ما بتظبط ماء الشاي: لو تقيل زوّد ماء، لو خفيف زوّد شاي. كل مرة بتعدّل شوية، لحد ما يبقى مظبوط. مش بتحط كل السكر مرة واحدة.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [3Blue1Brown — Calculus](https://www.3blue1brown.com/topics/calculus) — المشتقات بالرسم
- [3Blue1Brown — Neural Networks](https://www.3blue1brown.com/topics/neural-networks) — الشبكات العصبية بالرسم
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) — تطبيق عملي للـ ML
