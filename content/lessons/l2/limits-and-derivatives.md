---
title: "النهايات والمشتقات"
level: "L2"
weight: 17
date: 2026-03-22
tags: ["math", "calculus"]
description: "المشتقة هي «التغير بسرعة قد إيه؟». ودي مش حاجة أكاديمية: هي اللي بتخلي الموديلات تتعلم من غلطها."
---

{{< learn >}}
- تفهم النهاية بشكل عملي.
- تحسب المشتقة بقواعد بسيطة.
- تفهم معنى المشتقة هندسياً وفي الكود.
- تعرف ليه المشتقة أساس Gradient Descent.
{{< /learn >}}

{{< prereq >}}
درس العلاقات والدوال، ودرس المصفوفات.
{{< /prereq >}}

## المشكلة

عندك دالة بتقيس الخطأ في موديل توقع. عايز تقلل الخطأ. بس إزاي؟ بتغيّر الأوزان. لكن بأي اتجاه وبكام؟

المشتقة هي اللي بتقولك: «لو زوّدت الوزن شوية، الخطأ هيزيد ولا يقل، وبكام؟»

## محاولتك الأولى

بتجرّب قيم عشوائية لحد ما تلاقي حاجة كويسة. ده بيشتغل في بعدين، وبيفشل في مليون بعد.

المشتقة بتعطيك الاتجاه بشكل رياضي بدون تجربة.

## التشبيه

إنت على جبل في الضباب، وعايز تنزل. مش شايف الحواليك، لكن حاسس بميل الأرض تحت رجلك.

المشتقة هي الميل. لو الميل طالع قدامك، انزل ورا. لو نازل، انزل قدام. كرر، وهتوصل للوادي.

**فين التشبيه بيقف؟** الجبل ليه وديان كتير. Gradient Descent بيوصل لوادي، مش بالضرورة أعمق واحد. ده اسمه Local Minimum، وهو مشكلة حقيقية في التعلم.

## الرسمة

```text
f(x) = x²

المشتقة f'(x) = 2x

عند x=3: الميل = 6 (بيزيد بسرعة)
عند x=0: الميل = 0 (قاع)
عند x=-3: الميل = -6 (بيقل)
```

## التتبع بالإيد

**النهاية** هي القيمة اللي الدالة بتقرب منها. `lim(x→2) x² = 4`. مش مهم قيمة الدالة عند 2 بالظبط، المهم الاتجاه.

**المشتقة** هي: `f'(x) = lim(h→0) [f(x+h) − f(x)] / h`.

يعني «التغير في f مقسوم على التغير في x، لما التغير يقرب من صفر».

**قواعد أساسية:**

| الدالة | المشتقة |
|---|---|
| `c` (ثابت) | 0 |
| `x` | 1 |
| `xⁿ` | `n·xⁿ⁻¹` |
| `eˣ` | `eˣ` |
| `ln(x)` | `1/x` |
| `sin(x)` | `cos(x)` |
| `cos(x)` | `−sin(x)` |

**قواعد مركبة:**

| القاعدة | الصيغة |
|---|---|
| الجمع | `(f+g)' = f' + g'` |
| الضرب | `(fg)' = f'g + fg'` |
| القسمة | `(f/g)' = (f'g − fg')/g²` |
| السلسلة | `(f(g(x)))' = f'(g(x))·g'(x)` |

**مثال: `f(x) = 3x² + 2x + 1`.**

- `f'(x) = 6x + 2`.
- عند x=1: الميل = 8.
- عند x=0: الميل = 2.
- عند x=-1: الميل = -4.

**مثال بقاعدة السلسلة: `f(x) = (2x+1)²`.**

`f'(x) = 2(2x+1) × 2 = 8x + 4`.

## المعنى العلمي

المشتقة بتقيس **معدل التغير اللحظي**. في الفيزياء، مشتقة المسافة = السرعة، ومشتقة السرعة = التسارع.

**النقاط الحرجة:** لما `f'(x) = 0`، الدالة عندها قمة أو قاع. التحقق: المشتقة التانية.
- `f''(x) > 0`: قاع (Minimum).
- `f''(x) < 0`: قمة (Maximum).

**في التعلم الآلي:**

الخطأ `L(w)` بيعتمد على الأوزان. عايز أقل قيمة.

```text
w_جديد = w_قديم − α × dL/dw
```

`α` هو معدل التعلم (Learning Rate). المشتقة بتقول الاتجاه، وα بتقول الخطوة.

لو α كبيرة، بتقفز فوق القاع ومش بتوصل. لو صغيرة، بتوصل ببطء شديد.

{{< warning title="غلطة شائعة: المشتقة = الميل الثابت" >}}
المشتقة مش رقم ثابت، هي **دالة**. `f'(x) = 2x` بيدي ميل مختلف في كل نقطة.

لو حسبت الميل عند نقطة واحدة واستخدمته لكل الأماكن، هتكون بتفترض إن الدالة خط مستقيم. ده غلط لأي دالة منحنية.

في الكود، لو بتحسب المشتقة عدديًا، لازم خطوة صغيرة، لكن مش صغيرة لدرجة إنها تبقى ضوضاء الفاصلة العائمة.
{{< /warning >}}

## كود

```python
def numerical_derivative(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def f(x):
    return x * x

for x in [-3, -1, 0, 1, 3]:
    print(x, "f:", f(x), "f':", round(numerical_derivative(f, x), 4))

def gradient_descent(start, lr=0.1, steps=20):
    x = start
    history = [x]
    for _ in range(steps):
        grad = numerical_derivative(f, x)
        x = x - lr * grad
        history.append(round(x, 4))
    return history


print(gradient_descent(8.0))
```

`numerical_derivative` بتستخدم الفرق المركزي، وده أدق من الفرق الأمامي. لاحظ إن `h` صغير جداً لكن مش صفر.

`gradient_descent` بتكرر التحديث، وهتلاقي x بيقرب من 0، وده القاع.

## التعقيد

حساب المشتقة عدديًا: **O(1)** لكل نقطة، لكن بيحتاج تقييمين للدالة.

حساب المشتقة تحليليًا: **O(1)** للدوال البسيطة.

في الشبكات العصبية، الـ Backpropagation بيحسب مشتقات كل الأوزان في **O(عدد الأوزان)** لكل مثال. ده اللي بيخلي التدريب ممكن.

## تمارين

**سهل:** احسب مشتقة `f(x) = 5x³ + 2x`.

**متوسط:** اكتب دالة بتحسب المشتقة عدديًا، وقارنها بالمشتقة التحليلية لـ `x³` في 5 نقاط.

**تحدي:** نفّذ Gradient Descent على `f(x) = (x−3)²` واطبع مسار الوصول. جرّب α كبير وشوف إيه اللي بيحصل.

## بنستخدمه فين في الشغل

- تدريب أي موديل تعلم آلي.
- تحسين الأداء (Optimization).
- الفيزياء والمحاكاة.
- الرسومات (المتجهات العمودية).
- تحليل معدلات النمو.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه محتاجين معدل تعلم صغير؟ لأن المشتقة بتقول الاتجاه عند النقطة الحالية. لو الخطوة كبيرة، النقطة الجديدة بعيدة، والميل هناك مختلف. الخطوة الكبيرة بتستخدم معلومة قديمة. الصغيرة بتستخدم أحدث معلومة، لكن بتبطأ.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">مشتقة `x³`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cl1" value="1"><span>3x</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cl1" value="2"><span>3x²</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cl1" value="3"><span>x²</span></label>
</div>
<p class="quiz__explain">n·xⁿ⁻¹.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">لما `f'(x)=0` في مشتقة تانية موجبة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cl2" value="1"><span>قاع (Minimum)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cl2" value="2"><span>قمة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cl2" value="3"><span>نقطة انعطاف</span></label>
</div>
<p class="quiz__explain">منحنية لأعلى.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Gradient Descent بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cl3" value="1"><span>بيزيد الدالة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cl3" value="2"><span>بيوقف عند أول نقطة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cl3" value="3"><span>بيتحرك عكس اتجاه المشتقة لتقليل الدالة</span></label>
</div>
<p class="quiz__explain">الاتجاه المعاكس للميل.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">معدل تعلم كبير جداً بيسبب؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cl4" value="1"><span>وصول أسرع للقاع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cl4" value="2"><span>تجاوز القاع وعدم الاستقرار</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cl4" value="3"><span>مفيش تأثير</span></label>
</div>
<p class="quiz__explain">بيتخطى القاع.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">مشتقة الثابت؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cl5" value="1"><span>صفر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cl5" value="2"><span>الثابت نفسه</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cl5" value="3"><span>واحد</span></label>
</div>
<p class="quiz__explain">الثابت مبيتغيرش.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مختبر مشتقات" >}}
اعمل برنامج بيحسب المشتقة عدديًا وتحليليًا، ويقارن.

**معايير النجاح:**
- 5 دوال مختلفة.
- مقارنة في 5 نقاط لكل دالة.
- بيطبع الفرق النسبي.
- بيرفض h = 0.

**تحدي إضافي:** نفّذ Gradient Descent على دالة لها قاعين، واشرح إزاي نقطة البداية بتحدد القاع.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** ليه محتاجين المشتقة في التعلم الآلي؟

**الإجابة:** لأن التدريب هو تحسين: بنقلل الخطأ. المشتقة بتقول في أي اتجاه وكام الخطأ بيتغير مع كل وزن. من غيرها، التدريب بيبقى تخمين عشوائي.

اللي بيفرّقك: إنك تذكر العكس: `w = w − α·grad`، وإن المشتق العكسي (Backpropagation) بيحسبها لكل الأوزان بكفاءة.
{{< /interview >}}

{{< summary >}}
- المشتقة = معدل التغير اللحظي.
- `f'(x)=0` مع `f''>0` = قاع.
- Gradient Descent = نتحرك عكس المشتقة.
- α بيحدد حجم الخطوة.
{{< /summary >}}

{{< again >}}
تخيل إنك ماشي في نفق مظلم، وبتحس بميل الأرض. لو الميل بيطلع، إنت غالباً في اتجاه القمة، فارجع. لو نازل، كمّل. المشتقة هي إحساس الميل، والـ Gradient Descent هو طريقة المشي.
{{< /again >}}

{{< grandma >}}
زي ما بتقلل مصاريفك: لو لقيت إن صرفك زاد، بتقلل الحاجة اللي زادت. المشتقة بتقولك الحاجة اللي زادت، والـ Gradient Descent بيمشي في اتجاه التقليل.
{{< /grandma >}}
