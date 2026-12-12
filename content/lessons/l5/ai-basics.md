---
title: "أساسيات الـ AI"
level: "L5"
weight: 11
date: 2026-12-09
tags: ["ai"]
description: "الـ AI مش سحر. هو رياضيات: بتدّي الموديل أمثلة، وهو بيلاقي نمط. اللي بيفرق بين موديل شغال وموديل بيهلّس هو البيانات والتدريب."
---

{{< learn >}}
- تفهم الفرق بين AI وMachine Learning وDeep Learning.
- تعرف دورة التدريب: بيانات، موديل، خسارة، تحسين.
- تفهم يعني إيه Overfitting.
- تعرف حدود الموديلات وإمتى تثق فيها.
{{< /learn >}}

{{< prereq >}}
درس Big O وأي أساس رياضيات (مشتقات، متوسطات).
{{< /prereq >}}

## المشكلة

عايز برنامج يعرف لو الصورة فيها قطة. بتكتب قواعد: لو فيه وبر، لو فيه عينين مدورين... مفيش قاعدة بتشتغل مع كل الصور. القطط بتتقافى، والزوايا مختلفة، والإضاءة متغيرة.

المشكلة إنك بتحاول تكتب قاعدة لحاجة إنت عارف تعملها بشكل حدسي، بس مش عارف توصفها بكلمات.

## محاولتك الأولى

بتجمع 1000 صورة قطة، و1000 صورة مش قطة، وبتحاول تلاقي معادلة. كل ما تزوّد قاعدة، بتكسر حالة تانية.

الحل: خلي الكمبيوتر يلاقي المعادلة بنفسه. إنت بتدّيه أمثلة، وهو بيحسّن الأرقام لحد ما يشتغل.

## التشبيه

تخيل إنك بتعلم طفل يعرف القطة. مش بتدّيه تعريف. بتوريه قطط، وتقول «دي قطة». بعد شوية، هو بيعرف.

الطفل مش بيحفظ الصور. هو بيبني فكرة عامة (شكل، وبر، أذن). الموديل كده: بيبني أرقام تمثل الفكرة.

**فين التشبيه بيقف؟** الطفل بيفهم المعنى. الموديل بيلاقي نمط إحصائي، وممكن ينخدع بحاجة بسيطة (خلفية الصورة مش القطة).

## الرسمة

```text
دورة التدريب:

  بيانات → موديل → توقع → خسارة → تحديث الأرقام
     ↑                                    |
     └────────────────────────────────────┘

مثال بسيط جداً (خط مستقيم):
  نعرف x، وعايزين نتوقع y
  الموديل: y = w * x + b
  التدريب: نلاقي w وb اللي يقللوا الخطأ

  لو w=2، b=1، والبيانات (1,3) (2,5) (3,7):
  التوقع صح تماماً، الخسارة = 0
```

```text
الشبكة العصبية:

  Input → [Layer 1] → [Layer 2] → ... → Output
             ↑
        أوزان (أرقام) بتتعدل في التدريب

كل طبقة: ضرب في أوزان + جمع + دالة تنشيط
```

## التتبع بالإيد

**انحدار خطي بسيط (Gradient Descent):**

```text
البيانات: (1,3)، (2,5)، (3,7)، (4,9)
الموديل: y = w * x

1. ابدأ بـ w = 0
2. احسب التوقع: 0, 0, 0, 0
3. الخسارة (MSE): متوسط (التوقع - الحقيقي)²
4. احسب المشتقة: في أي اتجاه نقلل الخسارة؟
5. حدّث: w = w - learning_rate × المشتقة
6. كرر لحد ما الخسارة تقل
```

```text
بعد خطوات:
  w = 0.0  → خسارة كبيرة
  w = 1.5  → خسارة أقل
  w = 2.0  → خسارة ≈ 0

النتيجة: w ≈ 2، والموديل بقى y = 2x
```

**الـ Overfitting:**

```text
موديل بسيط (خط):
  بيمشي مع الاتجاه العام
  بيغلط شوية في التدريب
  بس بيشتغل مع بيانات جديدة

موديل معقد (خط متعرج):
  بيعدي على كل نقطة تدريب بالظبط
  خسارة = 0 في التدريب
  بس بيغلط جداً مع بيانات جديدة
```

الحل: بيانات أكتر، تنظيم (Regularization)، أو موديل أبسط.

## المعنى العلمي

**المصطلحات:**

| المصطلح | المعنى |
|---|---|
| AI | أي نظام بيعمل حاجة ذكية |
| Machine Learning | نظام بيتعلم من البيانات |
| Deep Learning | شبكات عصبية عميقة |
| LLM | موديل لغوي كبير (زي ChatGPT) |

**أنواع التعلم:**

- **Supervised:** بيانات مع إجابات (تصنيف، توقع رقم).
- **Unsupervised:** بيانات بدون إجابات (تجميع، تقليل أبعاد).
- **Reinforcement:** وكيل بيتعلم من المكافأة (ألعاب، روبوتات).

**الخسارة (Loss):** رقم بيقيس غلط الموديل. التدريب = تقليل الرقم ده. أشهرها MSE (للتوقع) وCross-Entropy (للتصنيف).

**Gradient Descent:** بتحسب اتجاه التغيير اللي بيقلل الخسارة، وتتحرك خطوة صغيرة. الـ Learning Rate بيحدد حجم الخطوة. كبيرة = بتتخطى الحل، صغيرة = بطيء.

**تقسيم البيانات:**

```text
Training:   70-80%  → الموديل بيتعلم منها
Validation: 10-15%  → بختار بيها الإعدادات
Test:       10-15%  → بقيّم بيها الأخير
```

لو قيّمت على نفس بيانات التدريب، النتيجة مضللة.

**حدود الموديلات:**

- بتكرر أنماط، مش بتفهم.
- بتخترع بثقة (Hallucination).
- بتعكس تحيزات البيانات.
- بتتأثر بالصياغة (Prompt).
- مش بتعرف اللي مش موجود في بياناتها.

{{< warning title="غلطة شائعة: ثقة كاملة في الموديل" >}}
موديل بيتكلم بثقة مش معناه إنه صح. الـ LLM بيتوقع الكلمة الجاية، وممكن يخترع اسم كتاب أو رقم أو مرجع كامل، بصياغة مقنعة.

في الشغل: أي مخرج من موديل لازم يتراجع. لو الكود بيتولد، لازم يتعمل له اختبار. لو المعلومات بتتولد، لازم مصدر.

القاعدة: استخدم الموديل كمساعد، مش كمرجع. ودايماً اسأل: إيه اللي بيتحقق منه؟
{{< /warning >}}

## كود

```python
import random


def mean_squared_error(pairs, weight):
    total = 0.0
    for x, y in pairs:
        prediction = weight * x
        total += (prediction - y) ** 2
    return total / len(pairs)


def train_linear(pairs, learning_rate=0.01, epochs=200):
    weight = 0.0
    history = []
    for _ in range(epochs):
        gradient = 0.0
        for x, y in pairs:
            prediction = weight * x
            gradient += 2 * (prediction - y) * x
        gradient /= len(pairs)
        weight -= learning_rate * gradient
        history.append(mean_squared_error(pairs, weight))
    return weight, history


def train_with_bias(pairs, learning_rate=0.01, epochs=300):
    weight = 0.0
    bias = 0.0
    for _ in range(epochs):
        grad_w = 0.0
        grad_b = 0.0
        for x, y in pairs:
            error = weight * x + bias - y
            grad_w += 2 * error * x
            grad_b += 2 * error
        grad_w /= len(pairs)
        grad_b /= len(pairs)
        weight -= learning_rate * grad_w
        bias -= learning_rate * grad_b
    return weight, bias


def split_data(pairs, ratio=0.8):
    random.seed(42)
    shuffled = pairs[:]
    random.shuffle(shuffled)
    cut = int(len(shuffled) * ratio)
    return shuffled[:cut], shuffled[cut:]


def nearest_centroid(points, k=2, iterations=10):
    centroids = points[:k]
    for _ in range(iterations):
        groups = [[] for _ in range(k)]
        for point in points:
            distances = [abs(point - c) for c in centroids]
            index = distances.index(min(distances))
            groups[index].append(point)
        centroids = [
            sum(group) / len(group) if group else centroids[index]
            for index, group in enumerate(groups)
        ]
    return centroids, groups


pairs = [(1, 3), (2, 5), (3, 7), (4, 9), (5, 11)]
weight, history = train_linear(pairs)
print("الوزن:", round(weight, 3))
print("الخسارة الأولى:", round(history[0], 3))
print("الخسارة الأخيرة:", round(history[-1], 5))

weight, bias = train_with_bias(pairs)
print("مع الانحياز:", round(weight, 3), round(bias, 3))

train, test = split_data(pairs)
learned, _ = train_linear(train)
print("تدريب:", round(mean_squared_error(train, learned), 4))
print("اختبار:", round(mean_squared_error(test, learned), 4))

centroids, groups = nearest_centroid([1, 2, 3, 10, 11, 12], k=2)
print("المراكز:", [round(c, 1) for c in centroids])
print("المجموعات:", groups)
```

`train_linear` بيبدأ من صفر، وكل خطوة بتحسب المشتقة وتتحرك عكسها. `history` بيوضح الخسارة بتنزل إزاي.

`train_with_bias` بيضيف `b`، فالموديل بيقدر يمثل `y = 2x + 1`، مش بس خط بيعدي من الصفر.

`nearest_centroid` هي K-Means مبسطة: كل نقطة بتروح لأقرب مركز، والمراكز بتتحرك لمتوسط مجموعتها.

## التعقيد

| العملية | التعقيد |
|---|---|
| تدريب خطي (epoch) | O(n) |
| تدريب خطي (كل الـ epochs) | O(n × epochs) |
| K-Means (تكرار) | O(n × k) |
| شبكة عصبية (forward) | O(parameters) |
| تدريب LLM | أسابيع على آلاف الـ GPUs |

## تمارين

**سهل:** شغّل `train_linear` بـ learning rate 0.1، وشوف الخسارة.

**متوسط:** غيّر البيانات لتكون فيها ضوضاء (زي (3, 6.8))، وقيس الفرق بين التدريب والاختبار.

**تحدي:** نفّذ تصنيف بسيط (خط بيقسم نقطتين لمجموعتين)، وارسم حدود القرار.

## بنستخدمه فين في الشغل

- توصيات المنتجات والأفلام.
- كشف الاحتيال في المدفوعات.
- تحليل صور (طبي، صناعي).
- معالجة اللغة (ترجمة، تلخيص، شات).
- توقع الطلب والمخزون.
- تصنيف التذاكر تلقائياً.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه موديل بيدي 99% دقة في التدريب و60% في الاختبار؟ ده Overfitting. الموديل حفظ بيانات التدريب بدل ما يتعلم النمط العام. الحل مش موديل أكبر، الحل بيانات أكتر، أو تنظيم، أو موديل أبسط. وممكن يكون فيه تسريب (Data Leakage): معلومة من المستقبل دخلت في التدريب.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Overfitting يعني؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ai1" value="1"><span>الموديل بطيء</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ai1" value="2"><span>الموديل حفظ التدريب وفشل في الجديد</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ai1" value="3"><span>البيانات قليلة دايماً</span></label>
</div>
<p class="quiz__explain">دقة تدريب عالية، اختبار واطي.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Gradient Descent بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ai2" value="1"><span>بيقلل الخسارة خطوة بخطوة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ai2" value="2"><span>بيزوّد البيانات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ai2" value="3"><span>بيحفظ الأمثلة</span></label>
</div>
<p class="quiz__explain">باتجاه المشتقة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه بنقسّم البيانات لتدريب واختبار؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ai3" value="1"><span>عشان السرعة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ai3" value="2"><span>عشان المساحة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ai3" value="3"><span>عشان نقيّم على بيانات مشافهاش</span></label>
</div>
<p class="quiz__explain">التقييم لازم يكون عادل.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">LLM بيعمل إيه أساساً؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ai4" value="1"><span>بيفهم ويحكم</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ai4" value="2"><span>بيتوقع الكلمة الجاية</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ai4" value="3"><span>بيدور في الإنترنت دايماً</span></label>
</div>
<p class="quiz__explain">عشان كده بيخترع.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">دقة 99% في التدريب و60% في الاختبار معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ai5" value="1"><span>Overfitting</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ai5" value="2"><span>Underfitting</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ai5" value="3"><span>موديل ممتاز</span></label>
</div>
<p class="quiz__explain">فيه فرق كبير بين الاتنين.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: موديل توقع" >}}
اعمل موديل توقع بسيط من الصفر.

**معايير النجاح:**
- بيانات 100 نقطة (زي سعر شقة حسب المساحة).
- تدريب انحدار خطي بـ Gradient Descent.
- رسم الخسارة مع كل epoch.
- تقسيم تدريب/اختبار، وطباعة الخطأ في كل واحد.
- تجربة 3 learning rates، ومقارنة.

**تحدي إضافي:** ضيف خاصية تانية (عدد الغرف)، وقارن دقة الموديل.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين AI وMachine Learning؟

**الإجابة:** AI هو المجال العام لأي نظام بيعمل حاجة ذكية. Machine Learning فرع منه، بيعتمد على التعلم من البيانات بدل قواعد مكتوبة. Deep Learning فرع من ML بيستخدم شبكات عصبية عميقة.

اللي بيفرّقك: إنك تذكر إن ML مش دايماً الأفضل. لو المسألة ليها قواعد واضحة (زي حساب الضريبة)، كود عادي أدق وأرخص. ولو البيانات قليلة، Mوديل هيفشل.
{{< /interview >}}

{{< summary >}}
- AI = نظام ذكي، ML = بيتعلم من بيانات.
- التدريب = تقليل الخسارة بتحديث الأرقام.
- Overfitting = حفظ بدل تعلم.
- الموديل بيتوقع، مش بيفهم، فتحقق دايماً.
{{< /summary >}}

{{< again >}}
تخيل إنك بتعلم طفل يميز التفاح. مش بتوصف له كل تفاحة. بتوريه كتير، وهو بيلاقي الشكل العام. لو وريته تفاح أحمر بس، هيغلط في الأخضر. الموديل كده: بيتعلم من اللي شافه، وبس.
{{< /again >}}

{{< grandma >}}
زي ما تعلم حد يطبخ بالمشاهدة. بيتفرج عليك مرة واتنين، وبعدها بيحاول. لو غلط، بتصحح. لو نجح، بيكرر. التعلم كده: تجربة وتصحيح.
{{< /grandma >}}
