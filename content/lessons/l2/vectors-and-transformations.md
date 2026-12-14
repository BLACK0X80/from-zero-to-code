---
title: "المتجهات والتحويلات"
level: "L2"
weight: 15
date: 2026-12-09
tags: ["math", "linear-algebra"]
description: "المتجه مش سهم في الفراغ، هو قائمة أرقام ليها معنى. والضرب النقطي هو السؤال «قد إيه الاتنين في نفس الاتجاه؟»"
reviewed: false
---

{{< learn >}}
- تجمع وتطرح وتضرب متجهات.
- تحسب الطول والاتجاه.
- تفهم الضرب النقطي (Dot Product) والزاوية.
- تستخدم المتجهات في التشابه والبحث الدلالي.
{{< /learn >}}

{{< prereq >}}
درس المصفوفات.
{{< /prereq >}}

## المشكلة

عندك نظام توصية، وعايز تعرف إذا كان فيلمين متشابهين. كل فيلم متوصف بأرقام: أكشن، دراما، كوميديا، رعب.

فيلمين متشابهين لازم يكونوا متقاربين في الأرقام. لكن إزاي تقيس «قرب» في 4 أبعاد؟

المتجه هو اللغة اللي بتخليك تعمل ده.

## محاولتك الأولى

بتقارن كل خاصية لوحدها. ده بيشتغل لو عندك خاصيتين، لكن مع 100 خاصية مش هتعرف تجمعهم في رقم واحد بيقول «قد إيه متشابهين».

الضرب النقطي بيديك رقم واحد، والـ Cosine Similarity بيديك نسبة من -1 لـ 1.

## التشبيه

المتجه زي تعليمات وصول: «امشي 3 شمال، وبعدين 4 فوق». فيه طول وفيه اتجاه.

لو جمعت تعليمتين، بتبني مسار. لو ضربت في رقم، بتطوّل أو تقصّر المسار.

**فين التشبيه بيقف؟** المسافات الحقيقية ليها 3 أبعاد. المتجه ممكن يكون في 768 بعد (زي موديلات النصوص)، ومفيش تصور بصري، لكن الحساب شغال.

## الرسمة

```text
v = (3, 4)

الطول = √(3² + 4²) = 5

u = (1, 0)
v · u = 3×1 + 4×0 = 3
الزاوية: cos(θ) = 3/(5×1) = 0.6 → θ ≈ 53°
```

## التتبع بالإيد

**الجمع:** `(1,2) + (3,4) = (4,6)`.

**الطرح:** `(3,4) − (1,2) = (2,2)`.

**الضرب في رقم:** `3 × (1,2) = (3,6)`.

**الضرب النقطي:** `(1,2) · (3,4) = 1×3 + 2×4 = 11`.

**الطول:** `√(1²+2²) = √5 ≈ 2.24`.

**Cosine Similarity:**

```text
cos(θ) = (a · b) / (|a| × |b|)
```

مثال: `a=(1,2)`, `b=(2,4)`. الاتنين في نفس الاتجاه، `cos = 1`.

مثال: `a=(1,0)`, `b=(0,1)`. متعامدين، `cos = 0`.

مثال: `a=(1,0)`, `b=(-1,0)`. متعاكسين، `cos = -1`.

| القيمة | المعنى |
|---|---|
| 1 | نفس الاتجاه تماماً |
| 0 | متعامدين (مفيش تشابه) |
| -1 | اتجاهين متعاكسين |

**الإسقاط:** `proj_b(a) = (a·b / b·b) × b`. بيديك مركبة a في اتجاه b.

## المعنى العلمي

المتجه في الرياضيات عنصر في فضاء متجهات: بيقبل الجمع والضرب في عدد، وبيحقق قوانين معينة.

**الضرب النقطي** بيربط الجبر بالهندسة: `a·b = |a||b|cos(θ)`. عشان كده بيقيس التشابه الاتجاهي، مش الحجم.

في **التعلم الآلي**، كل حاجة تقريباً متجهات:

- صورة = متجه بكسلات.
- جملة = متجه Embedding (768 رقم).
- مستخدم = متجه سلوك.

**البحث الدلالي** بيستخدم Cosine Similarity: سؤال المستخدم بيتحول لمتجه، وكل وثيقة متجه، والنتايج هي الأقرب.

**مشكلة الأبعاد:** في 768 بعد، كل النقاط بتبقى متقاربة في المسافة، وده اسمه **Curse of Dimensionality**. عشان كده في تقنيات تقليل أبعاد زي PCA.

{{< warning title="غلطة شائعة: Cosine وEuclidean مش نفس الحاجة" >}}
Cosine بيقيس الاتجاه، Euclidean بيقيس المسافة.

`(1,1)` و`(100,100)` لهم Cosine = 1 (نفس الاتجاه)، لكن Euclidean مسافة كبيرة.

في البحث النصي، Cosine أنسب لأن طول النص مش مهم، المهم المحتوى. في المقارنة بين قيم مطلقة، Euclidean أنسب.

اختار حسب السؤال، مش حسب اللي أسهل في الكود.
{{< /warning >}}

## كود

```python
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norm(v):
    return math.sqrt(sum(x * x for x in v))


def cosine(a, b):
    denom = norm(a) * norm(b)
    if denom == 0:
        return 0.0
    return dot(a, b) / denom


def euclidean(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


movies = {
    "فيلم A": (5, 1, 1, 0),
    "فيلم B": (4, 2, 1, 0),
    "فيلم C": (0, 5, 5, 1),
}

target = (5, 1, 1, 0)
scores = {}
for name, vec in movies.items():
    scores[name] = round(cosine(target, vec), 3)

for name, score in sorted(scores.items(), key=lambda x: -x[1]):
    print(name, score)
```

`zip` بتلف على العناصر جنب بعض. `sum` مع generator بتجمع بدون بناء قائمة.

جرب تشيل `norm` وتستخدم `dot` لوحدها — هتلاقي الأفلام الطويلة بتاخد درجات أعلى، وده مش دقيق.

## التعقيد

| العملية | التعقيد |
|---|---|
| جمع/طرح | O(n) |
| ضرب نقطي | O(n) |
| Cosine | O(n) |
| بحث في مليون متجه (brute) | O(n × d) |

البحث في ملايين المتجهات بيكلف كتير. عشان كده في مكتبات **ANN** (Approximate Nearest Neighbors) زي FAISS بتستخدم هيكل بيقلل البحث لـ O(log n) تقريباً.

## تمارين

**سهل:** احسب الطول والضرب النقطي لـ (3,4) و(1,0).

**متوسط:** عندك 5 جمل متوصفة بأرقام، احسب أقرب جملة لسؤال معين بـ Cosine.

**تحدي:** اكتب دالة بتعمل تصويت (Recommendation) بناءً على متوسط متجهات الأفلام اللي المستخدم عجبته.

{{< solution >}}

**سهل:** الطول بـ Pythagorean: `√(3² + 4²) = √25 = 5`. والضرب النقطي `(∂, ∂) = 3×1 + 4×0 = 3`.

```python
import math


def length(vector):
    return math.sqrt(sum(component ** 2 for component in vector))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


first = (3, 4)
second = (1, 0)

print(length(first))
print(length(second))
print(dot(first, second))
```

الناتج `5.0` و`1.0` و`3`.

تحقق يدوي: `(3,4)` طوله 5 (مثلث 3-4-5 الشهير)، و`(1,0)` طوله 1 (متجه وحدة)، والضرب النقطي `3×1 + 4×0 = 3`.

الضرب النقطي بمعنى هندسي: طول الأول × طول التاني × جيب تمام الزاوية بينهم. هنا `5 × 1 × cos(θ) = 3`، يعني `cos(θ) = 0.6`، والزاوية حوالي 53 درجة.

**متوسط:** التشابه بـ Cosine بيقيس الزاوية بين المتجهات، مش المسافة بينهم.

```python
import math


def cosine_similarity(first, second):
    dot_product = sum(a * b for a, b in zip(first, second))
    norm_first = math.sqrt(sum(a ** 2 for a in first))
    norm_second = math.sqrt(sum(b ** 2 for b in second))
    return dot_product / (norm_first * norm_second)


sentences = {
    "s1": [1, 0, 0, 0],
    "s2": [0.9, 0.1, 0, 0],
    "s3": [0, 1, 0, 0],
    "s4": [0.4, 0.4, 0.2, 0],
    "s5": [0, 0, 1, 0],
}

query = [1, 0, 0, 0]

for name, vector in sentences.items():
    print(name, round(cosine_similarity(query, vector), 4))
```

الناتج:
```text
s1 1.0
s2 0.9939
s3 0.0
s4 0.6667
s5 0.0
```

الترتيب المنطقي: `s1` مطابقة تامة (1.0)، بعدها `s2` قريبة جداً (0.99)، بعدها `s4` متوسطة (0.67)، و`s3` و`s5` مالهمش علاقة (0).

الفرق المهم بين Cosine وEuclidean: لو `s2` طوله أصغر بكتير (`[0.09, 0.01, 0, 0]`)، الـ Cosine هيفضل `0.9939`، لأن الزاوية هي هي. لكن المسافة Euclidean هتبقى كبيرة. Cosine بتقيس **الاتجاه** مش **المقدار**، وده اللي بيخليها مناسبة للنصوص، لأن النص الطويل والقصير بنفس الموضوع لازم يتشابهوا.

**تحدي:** التوصية بمتوسط متجهات الأفلام اللي عجبته.

```python
movies = {
    "action_1": [0.9, 0.1, 0.0, 0.0],
    "action_2": [0.8, 0.2, 0.0, 0.0],
    "comedy_1": [0.0, 0.1, 0.9, 0.0],
    "drama_1": [0.0, 0.2, 0.0, 0.9],
    "action_comedy": [0.5, 0.1, 0.5, 0.0],
}

liked = ["action_1", "action_2"]

profile = [0.0] * 4
for name in liked:
    for index, value in enumerate(movies[name]):
        profile[index] += value
profile = [value / len(liked) for value in profile]


def cosine_similarity(first, second):
    dot_product = sum(a * b for a, b in zip(first, second))
    norm_first = math.sqrt(sum(a ** 2 for a in first))
    norm_second = math.sqrt(sum(b ** 2 for b in second))
    if norm_first == 0 or norm_second == 0:
        return 0.0
    return dot_product / (norm_first * norm_second)


scores = []
for name, vector in movies.items():
    if name in liked:
        continue
    scores.append((round(cosine_similarity(profile, vector), 4), name))

for score, name in sorted(scores, reverse=True):
    print(name, score)
```

الناتج:
```text
action_comedy 0.7138
drama_1 0.0377
comedy_1 0.0192
```

البروفايل اتحسب كمتوسط `action_1` و`action_2` = `[0.85, 0.15, 0.0, 0.0]`. الأفلام المشابهة لده هي اللي فيها نسبة أكشن عالية. `action_comedy` فيها `[0.5, 0.1, 0.5, 0]`، فبتشبه البروفايل في بعد الأكشن، فطلعت الأول بـ 0.71.

فيه تفصيلة مهمة: `action_comedy` فيها كوميدي 0.5، والبروفايل مالوش كوميدي خالص. ده بيخفّض التشابه من حوالي 0.96 (لو كانت أكشن خالص) لـ 0.71، قارنت: لو الفيلم كان `[0.9, 0.1, 0, 0]` (أكشن خالص)، التشابه بيطلع `0.998` مش `0.71`. البعد الزيادة في الكوميدي لوحده هو اللي نزّل الرقم.

فيه مشكلة في الطريقة دي: لو المستخدم عجبته فيلم واحد بس، البروفايل بيبقى هو نفس الفيلم، والتوصيات هتبقى شبهه بشكل مبالغ فيه. ومفيش تنويع. الحلول الحقيقية بتضيف عوامل زي الشعبية والتنوع، ومابتستخدمش متوسط بسيط.

كمان، لو المستخدم عنده أذواق متعارضة (أكشن ودراما في نفس الوقت)، المتوسط بيطلع متجه في النص مابيشبه حاجة، والتوصيات هتبقى ضعيفة. عشان كده الأنظمة الحقيقية بتستخدم عوامل متعددة (matrix factorization) مش متوسط واحد.

{{< /solution >}}

## بنستخدمه فين في الشغل

- أنظمة التوصية.
- البحث الدلالي وRAG.
- تحليل المشاعر.
- رؤية الكمبيوتر: تشابه الصور.
- كشف الشذوذ: المسافة عن المتوسط.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه موديلات النصوص بتطلع متجهات 768 بعد؟ مش لأن الرقم سحري، لكن لأنه توازن بين التعبير والدقة والتكلفة. أبعاد أكتر = تمثيل أدق لكن حساب أثقل وذاكرة أكبر. 768 رقم لكل نص هو رقم عملي.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`(1,2)·(3,4)` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="vt1" value="1"><span>(3,8)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="vt1" value="2"><span>11</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="vt1" value="3"><span>5</span></label>
</div>
<p class="quiz__explain">1×3 + 2×4 = 11.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">طول (3,4)؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="vt2" value="1"><span>5</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="vt2" value="2"><span>7</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="vt2" value="3"><span>12</span></label>
</div>
<p class="quiz__explain">√(9+16) = 5.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Cosine = 0 معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="vt3" value="1"><span>نفس الاتجاه</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="vt3" value="2"><span>متعاكسين</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="vt3" value="3"><span>متعامدين</span></label>
</div>
<p class="quiz__explain">الزاوية 90 درجة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Cosine بين (1,1) و(100,100)؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="vt4" value="1"><span>0</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="vt4" value="2"><span>1</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="vt4" value="3"><span>0.5</span></label>
</div>
<p class="quiz__explain">نفس الاتجاه بالظبط.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه Cosine أنسب من Euclidean في البحث النصي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="vt5" value="1"><span>لأنه بيتجاهل طول النص ويركز على الاتجاه</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="vt5" value="2"><span>لأنه أسرع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="vt5" value="3"><span>لأنه أدق رياضياً</span></label>
</div>
<p class="quiz__explain">طول الوثيقة مش مهم، المحتوى هو المهم.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: محرك توصية" >}}
اعمل نظام توصية أفلام بسيط بالمتجهات.

**معايير النجاح:**
- 10 أفلام متوصفين بـ 4 خصائص.
- المستخدم يختار فيلم، والنظام يقترح 3.
- بيطبع درجة التشابه لكل اقتراح.
- بيرفض فيلم مش موجود.

**تحدي إضافي:** خليه يبني ملف المستخدم من متوسط أفلامه المفضلة، ويقترح على أساسه.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين Dot Product وCosine Similarity؟

**الإجابة:** الـ Dot بيتأثر بالحجم والاتجاه. الـ Cosine بيقسم على طول المتجهين، فبيبقى اتجاهي فقط، ونطاقه [-1,1].

اللي بيفرّقك: إنك تذكر إن Cosine أنسب لما الحجم مش مهم (نصوص بأطوال مختلفة)، وإن Dot أنسب لما الحجم نفسه معلومة (تقييمات).
{{< /interview >}}

{{< summary >}}
- المتجه: اتجاه + طول.
- Dot = مجموع حاصل ضرب العناصر.
- Cosine = التشابه الاتجاهي في [-1,1].
- Embeddings بتحول كل حاجة لمتجهات للمقارنة.
{{< /summary >}}

{{< again >}}
تخيل إن كل فيلم نقطة على خريطة، والمحاور هي الأنواع. فيلمين قريبين معناها متشابهين. المتجه هو العنوان، والمسافة بتقول القرب. Cosine بيبص على الاتجاه من المركز، مش على المسافة.
{{< /again >}}

{{< grandma >}}
زي ما تقول «الطريق ده شمال شوية وجنوب شوية». المتجه بيوصف الاتجاه والمسافة. لو طريقين في نفس الاتجاه، هما متشابهين حتى لو واحد أطول.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [3Blue1Brown — Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra) — المتجهات والمصفوفات بالرسم
- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
