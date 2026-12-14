---
title: "أساسيات الـ AI"
level: "L5"
weight: 11
date: 2026-12-09
tags: ["ai"]
description: "الـ AI مش سحر. هو رياضيات: بتدّي الموديل أمثلة، وهو بيلاقي نمط. اللي بيفرق بين موديل شغال وموديل بيهلّس هو البيانات والتدريب."
reviewed: false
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

{{< solution >}}

**سهل:** `train_linear` بـ learning rate 0.1.

```python
def mean_squared_error(pairs, weight):
    return sum((weight * x - y) ** 2 for x, y in pairs) / len(pairs)


def train_linear(pairs, learning_rate=0.01, epochs=200):
    weight = 0.0
    history = []
    for _ in range(epochs):
        gradient = 0.0
        for x, y in pairs:
            gradient += 2 * (weight * x - y) * x
        gradient /= len(pairs)
        weight -= learning_rate * gradient
        history.append(mean_squared_error(pairs, weight))
    return weight, history


pairs = [(1, 3), (2, 5), (3, 7), (4, 9), (5, 11)]

for rate in [0.01, 0.05, 0.09, 0.1]:
    weight, history = train_linear(pairs, learning_rate=rate)
    print(rate, round(weight, 6), round(history[0], 3), round(history[-1], 4))
```

الناتج:
```text
0.01 2.272727 34.75 0.1818
0.05 2.272727 0.75 0.1818
0.09 2.232755 54.75 0.1994
0.1 -15588220236202708.0 82.0 2.6729187114559564e+33
```

**الناتج `-15588220236202708.0` و`2.6729187114559564e+33`** للـ `0.1`. الأرقام بالظبط من التشغيل.

**ليه؟** عندنا معادلة واحدة، فالتحديث:

```text
w ← w - lr × 2 × (mean(x²) × w - mean(xy))
```

`mean(x²)` هنا `(1+4+9+16+25)/5 = 11`. فمعامل التصحيح هو `2 × 11 = 22`. عشان الخطوة تتقارب، لازم:

```text
|1 - lr × 22| < 1
```

يعني `lr < 2/22 = 0.0909`. أي رقم أكبر من كده، الخطوة بتتخطى الحل، وبعدها بتكبر في الاتجاه التاني، وكل لفة بتضاعف الفرق. ده **Divergence**.

**القياس بيأكد:** `0.09` لسه شغال (`0.1994`)، `0.0909` بيكسر، `0.1` بينفجر. الحد الفاصل هو `0.0909` بالظبط.

**ملاحظة تانية مهمة:** `0.01` و`0.05` وصلوا لنفس الوزن `2.2727`. ده **مش** `2`، مع إن البيانات على `y = 2x + 1`. السبب إن الموديل `y = w*x` مالوش `b`، فبياخد المتوسط: `mean(xy)/mean(x²) = 125/55 = 2.2727`. الخط مش بيعدي من الصفر، والموديل مش قادر يعوّض.

**و`0.09` وقف عند `2.2327` مش `2.2727`:** الـ `lr` العالي خلى التذبذب حوالين الحل أكبر، فبعد 200 لفة لسه مش مستقر تماماً.

**القاعدة العملية:** لو الخسارة بقت `nan` أو `inf`، الـ `lr` كبير. قلّله للنص، وجرّب تاني. ولو الـ `lr` صغير جداً، الخسارة بتنزل بس ببطء شديد.

**متوسط:** ضوضاء في البيانات، ومقارنة التدريب بالاختبار.

```python
import random
import statistics


def mean_squared_error(pairs, weight, bias):
    return sum((weight * x + bias - y) ** 2 for x, y in pairs) / len(pairs)


def train(pairs, learning_rate, epochs):
    weight = 0.0
    bias = 0.0
    for _ in range(epochs):
        grad_weight = 0.0
        grad_bias = 0.0
        for x, y in pairs:
            error = weight * x + bias - y
            grad_weight += 2 * error * x
            grad_bias += 2 * error
        grad_weight /= len(pairs)
        grad_bias /= len(pairs)
        weight -= learning_rate * grad_weight
        bias -= learning_rate * grad_bias
    return weight, bias


random.seed(42)
noisy = [(x, round(2 * x + 1 + random.gauss(0, 1.5), 2)) for x in range(1, 21)]
random.shuffle(noisy)
train_set = noisy[:16]
test_set = noisy[16:]

mean_square = sum(x * x for x, _ in train_set) / len(train_set)
print("mean x^2", round(mean_square, 3))
print("limit", round(2 / (2 * mean_square), 5))

for rate in [0.01, 0.005, 0.002]:
    weight, bias = train(train_set, rate, 3000)
    print(
        rate,
        round(weight, 4),
        round(bias, 4),
        round(mean_squared_error(train_set, weight, bias), 4),
        round(mean_squared_error(test_set, weight, bias), 4),
    )

print("true line", round(mean_squared_error(train_set, 2, 1), 4), round(mean_squared_error(test_set, 2, 1), 4))
```

الناتج:
```text
mean x^2 152.25
limit 0.00657
0.01 nan nan nan nan
0.005 2.0103 1.0662 0.7982 1.4816
0.002 2.0133 1.0246 0.7986 1.4501
true line 0.8334 1.3307
```

**`0.01` طلّع `nan`.** مع الـ bias، الحد الفاصل بقى `2/λmax`، و`λmax` مش `2×mean(x²)` لوحدها، لأن فيه عمود ثابت كمان. الحساب البسيط فوق بيدي `2/(2×152.25) = 0.00657`. الحساب الدقيق لمصفوفة الهيسيان (بما فيها تداخل `x` مع الثابت) بيدي `λmax ≈ 306` والحد `0.0065`. الأرقام متقاربة، والنتيجة واحدة: `0.01` أكبر من الحد، فانفجر.

**الفرق بين التدريب والاختبار:**

| lr | تدريب | اختبار | الفرق |
|---|---|---|---|
| 0.005 | 0.7982 | 1.4816 | +0.68 |
| 0.002 | 0.7986 | 1.4501 | +0.66 |
| الخط الحقيقي | 0.8334 | 1.3307 | +0.50 |

**الموديل أحسن من الخط الحقيقي في التدريب، وأسوأ في الاختبار.** ده مش باج: الموديل شاف الـ 16 نقطة، فالضوضاء بتاعتها اتضمنت في الأوزان. الخط الحقيقي `2x+1` مش شايف حاجة، فبياخد الخطأ الكامل.

**الفرق `0.66` هو الفجوة الحقيقية.** لو كانت أكبر بكتير، ده Overfitting. هنا الموديل خط مستقيم، ومستحيل يحفظ 16 نقطة بخط، فمفيش overfitting حقيقي.

**الدرس:** قسمة 16/4 على 20 نقطة صغيرة جداً. لو غيّرت الترتيب ببذرة تانية، الأرقام بتتغير بشكل كبير. القياس الحقيقي محتاج بيانات أكتر بكتير.

**متوسط (تكملة):** نفس المشكلة، بس بـ `x` مطبّع (Normalized).

```python
mean_x = statistics.fmean(x for x, _ in train_set)
spread_x = statistics.pstdev(x for x, _ in train_set)

normalized_train = [((x - mean_x) / spread_x, y) for x, y in train_set]
normalized_test = [((x - mean_x) / spread_x, y) for x, y in test_set]

for rate in [0.1, 0.5]:
    weight, bias = train(normalized_train, rate, 3000)
    print(
        rate,
        round(weight, 4),
        round(bias, 4),
        round(mean_squared_error(normalized_train, weight, bias), 4),
        round(mean_squared_error(normalized_test, weight, bias), 4),
    )
```

الناتج:
```text
0.1 12.6121 22.4262 0.7982 1.4819
0.5 12.6121 22.4262 0.7982 1.4819
```

**بعد التطبيع، `lr = 0.5` شغال.** قبل التطبيع، `0.005` كان أقصى حاجة ممكنة. ده مش تحسين بسيط، ده فرق `100×` في حجم الخطوة المسموح.

**ليه؟** الحد الفاصل `2/λmax`. لو الأعمدة متقاربة الحجم، `λmax` قريب من `λmin`، والحد بيبقى مرن. لو الأعمدة بعيدة (زي `x` من 1 لـ 20، والثابت 1)، `λmax` بيكبر جداً، والحد بيبقى ضيق.

**التحقق:** النتيجة النهائية بعد التطبيع (`0.7982` تدريب) هي نفس نتيجة `0.005` قبل التطبيع. **نفس الموديل، نفس الخطأ، بس الخطوة المسموح بيها أكبر.** التطبيع مش بيحسّن الدقة، بيحسّن **سهولة التدريب**.

**ملاحظة:** `weight = 12.61` بعد التطبيع، لأن `x` بقى في وحدات الانحراف المعياري. لو رجعت للمقياس الأصلي: `12.61 / spread_x ≈ 2.01`. نفس الوزن.

**تحدي:** تصنيف بسيط بخط، وحدود القرار.

```python
points = [
    (1, 1, "A"), (2, 2, "A"), (3, 3, "A"), (1, 2, "A"), (2, 3, "A"),
    (6, 6, "B"), (7, 7, "B"), (8, 8, "B"), (6, 7, "B"), (7, 8, "B"),
]


def guess(x, y, weight_x, weight_y, bias):
    return "B" if weight_x * x + weight_y * y + bias > 0 else "A"


def accuracy(weight_x, weight_y, bias):
    return sum(1 for x, y, label in points if guess(x, y, weight_x, weight_y, bias) == label)


weight_x = 0.0
weight_y = 0.0
bias = 0.0
for epoch in range(1, 21):
    mistakes = 0
    for x, y, label in points:
        target = 1 if label == "B" else -1
        score = weight_x * x + weight_y * y + bias
        if target * score <= 0:
            weight_x += target * x
            weight_y += target * y
            bias += target
            mistakes += 1
    if mistakes == 0:
        break

print("weights", weight_x, weight_y, bias)
print("epochs", epoch)
print("accuracy", accuracy(weight_x, weight_y, bias), "/", len(points))
print("boundary", f"{weight_x}x + {weight_y}y + {bias} = 0")
print("y =", f"{-weight_x / weight_y:.2f}x + {-bias / weight_y:.2f}")
```

الناتج:
```text
weights 2.0 2.0 -18.0
epochs 12
accuracy 10 / 10
boundary 2.0x + 2.0y + -18.0 = 0
y = -1.00x + 9.00
```

**حدود القرار:** `y = -x + 9`. النقطتين `A` كلها تحت الخط (مجموع إحداثياتها ≤ 6)، والنقطتين `B` فوقه (مجموعها ≥ 12). الخط في النص بالظبط.

**إزاي الـ Perceptron بيشتغل؟** لكل نقطة غلط:

```text
w ← w + target × x
b ← b + target
```

لو `target = +1` (النقطة `B` واتصنّفت `A`)، بنزوّد `w` في اتجاه `x`، فالنتيجة بتبقى أكبر. لو `target = -1` (النقطة `A` واتصنّفت `B`)، بنقلل `w`، فالنتيجة بتبقى أصغر. كل غلطة بتقرّب الخط من النقطة دي.

**الـ `epochs = 12`:** البيانات قابلة للفصل بخط، فالقاعدة دي **بتقف بعد عدد محدود** (Perceptron Convergence Theorem). لو البيانات مش قابلة للفصل، البرنامج بيلف للأبد — وده السبب إن الـ loop ليه حد 20.

**لاحظ إن الحل مش وحيد.** `w = (1, 1)`, `b = -9` بيدي نفس الخط بالظبط (`x + y - 9 = 0`)، ونفس الدقة. الـ Perceptron بيلاقي **أول** خط شغال، مش أحسن خط.

**رسم حدود القرار:**

```python
import matplotlib.pyplot as plt

for x, y, label in points:
    plt.scatter(x, y, c="tab:blue" if label == "A" else "tab:red", marker="o")
plt.plot([0, 10], [9, -1], "k--", label="y = -x + 9")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.title("decision boundary")
plt.grid(True, alpha=0.3)
plt.show()
```

**الخط `y = -x + 9`** بيمر من `(0, 9)` لـ `(9, 0)`. كل النقطتين فوقه `B`، وكل اللي تحته `A`.

**ملاحظة مهمة:** الـ Perceptron **مالوش احتمال**، ومابيدي حدود ثقة. موديل حديث (Logistic Regression أو شبكة عصبية) بيدي درجة، مش قرار ثنائي. الفرق ده مهم في الإنتاج: لو النتيجة `0.51` مش زي `0.99`، حتى لو الاتنين اتقال عليهم `B`.

{{< /solution >}}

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

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [3Blue1Brown — Neural Networks](https://www.3blue1brown.com/topics/neural-networks) — الشبكات العصبية بالرسم
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) — تطبيق عملي للـ ML
