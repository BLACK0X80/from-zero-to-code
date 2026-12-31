---
title: "العدّ والتوافيق"
level: "L2"
weight: 9
date: 2026-12-09
tags: ["math"]
description: "كام طريقة تقدر ترتب بيها حاجة؟ كام مجموعة تقدر تختارها من حاجة؟ الحساب ده بيحدد إذا كان الحل ممكن أصلاً أو مستحيل."
reviewed: false
---

{{< learn >}}
- تفرّق بين الترتيب (Permutation) والاختيار (Combination).
- تستخدم قواعد الضرب والجمع.
- تحسب المضروب والتوافيق.
- تعرف ليه مشكلة الفحص الشامل بتفشل عملياً.
{{< /learn >}}

{{< prereq >}}
درس المجموعات.
{{< /prereq >}}

## المشكلة

عندك 5 طلاب، وعايز تعمل لجنة من 3. كام طريقة؟

سؤال تاني: عايز ترتب نفس الـ 5 في صف. كام طريقة؟

الأرقام مختلفة تماماً (10 مقابل 120)، والسبب هو الترتيب. اللي مش فاهم الفرق ده، بيحسب غلط في أغلب المسائل.

## محاولتك الأولى

بتستخدم القوة الغاشمة: تولّد كل الاحتمالات وتختار. ده بيفشل لأن عدد الاحتمالات بينمو أسّياً.

## التشبيه

**الترتيب** زي ما تصف 3 كتب على رف: الترتيب مهم. ABC مختلف عن CBA.

**الاختيار** زي ما تحط 3 كتب في شنطة: الترتيب مش مهم. نفس الشنطة سواء رتبت أو لأ.

**فين التشبيه بيقف؟** في الكتب بتقدر ترتب، وفي الشنطة ممكن برضه ترتب. الفرق في السؤال نفسه: إنت بتسأل عن ترتيب ولا عن محتوى؟

## الرسمة

```text
ترتيب 3 من 5:   P(5,3) = 5 × 4 × 3 = 60
اختيار 3 من 5:  C(5,3) = 60 / 3! = 10

الفرق: كل مجموعة في الاختيار بتتكرر 3! مرة في الترتيب
```

## التتبع بالإيد

**قاعدة الضرب:** لو عندك قرار أول بـ a طريقة، وقرار تاني بـ b طريقة، ومستقلين، الإجمالي `a × b`.

مثال: 3 قمصان و4 بناطيل = 12 لبسة.

**قاعدة الجمع:** لو عندك طريقتين مفيش بينهم تداخل، الإجمالي `a + b`.

**المضروب:**

```text
5! = 5 × 4 × 3 × 2 × 1 = 120
0! = 1
```

**الترتيب:** `P(n, r) = n! / (n-r)!`

```text
P(5, 3) = 5! / 2! = 120 / 2 = 60
```

**الاختيار:** `C(n, r) = n! / (r! × (n-r)!)`

```text
C(5, 3) = 120 / (6 × 2) = 10
```

| n | r | P(n,r) | C(n,r) |
|---|---|---|---|
| 5 | 3 | 60 | 10 |
| 10 | 3 | 720 | 120 |
| 10 | 5 | 30240 | 252 |
| 20 | 10 | كبير جداً | 184756 |

لاحظ إن `C(10,5) = 252` رقم صغير جداً مقابل `P(10,5) = 30240`. الترتيب بيكبر بسرعة رهيبة.

**خصائص التوافيق:**

| الخاصية | السبب |
|---|---|
| `C(n, 0) = 1` | اختيار صفر طريقة واحدة (متختارش) |
| `C(n, n) = 1` | اختيار الكل طريقة واحدة |
| `C(n, r) = C(n, n-r)` | اختيار اللي تختاره = اختيار اللي تسيبه |
| `C(n,r) = C(n-1,r) + C(n-1,r-1)` | مثلث باسكال |

{{< fade name="combinatorics-perm" />}}

## المعنى العلمي

**التوافيق** هي عدد المجموعات الجزئية بحجم r من مجموعة بحجم n. ودي نفسها اللي بتظهر في مفكوك ذات الحدين:

```text
(x + y)ⁿ = Σ C(n,k) xᵏ yⁿ⁻ᵏ
```

ومثلث باسكال بيولّد نفس الأرقام:

```text
        1
       1 1
      1 2 1
     1 3 3 1
    1 4 6 4 1
```

كل رقم هو مجموع اللي فوقه شمال ويمين. وده تطبيق مباشر لـ `C(n,r) = C(n-1,r) + C(n-1,r-1)`.

**عدد كل المجموعات الجزئية** من مجموعة n عنصر هو `2ⁿ`، لأن كل عنصر عنده خيارين: موجود أو لأ.

في الكود، عدد الاحتمالات بيحدد إمكانية الحل:

| n | 2ⁿ | 2ⁿ لو كل عملية نانوثانية |
|---|---|---|
| 10 | 1024 | فوري |
| 20 | مليون | مللي ثانية |
| 30 | مليار | ثانية |
| 40 | ترليون | 17 دقيقة |
| 50 | كوادريليون | 13 يوم |

عشان كده أي حل بيلف على كل المجموعات بيبقى مستحيل عند n=50. لازم حل أذكى.

{{< warning title="غلطة شائعة: الاختيار والترتيب" >}}
لو السؤال «كام لجنة من 3 من 5»، الجواب `C(5,3) = 10`.

لو السؤال «كام طريقة ترتب 3 من 5 في مناصب (رئيس، نائب، أمين)»، الجواب `P(5,3) = 60`.

الفرق إن المناصب مختلفة، فالترتيب مهم. في اللجنة، الأعضاء متساويين.

القاعدة: اسأل نفسك «هل ترتيب ABC مختلف عن CBA؟» لو أيوه، ترتيب. لو لأ، اختيار.
{{< /warning >}}

## كود

```python
from math import factorial, comb, perm

print(factorial(5))
print(comb(5, 3))
print(perm(5, 3))

def count_committees(n, r):
    if r > n or r < 0:
        return 0
    return comb(n, r)

def all_subsets(items):
    items = list(items)
    result = []
    for mask in range(1 << len(items)):
        result.append([items[i] for i in range(len(items)) if mask & (1 << i)])
    return result

subs = all_subsets([1, 2, 3])
print("عدد المجموعات الجزئية:", len(subs))
print("منها بحجم 2:", sum(1 for s in subs if len(s) == 2))
```

`comb` و`perm` من `math` في بايثون 3.8+. قبلها كنت بتستخدم `factorial`.

`all_subsets` بتستخدم Bitmask، وبتولّد `2ⁿ` مجموعة. جرب n = 20، هتلاقي مليون. جرب 25، هتحس بالبطء.

## التعقيد

| العملية | الوقت |
|---|---|
| `C(n,r)` بالقانون | O(min(r, n-r)) |
| توليد كل المجموعات | O(2ⁿ × n) |
| توليد كل الترتيبات | O(n! × n) |

`n!` بينمو أسرع من `2ⁿ`. عند n=12، `12!` = 479 مليون، و`2¹²` = 4096. الفرق هائل.

## تمارين

**سهل:** كام طريقة لاختيار 2 من 6؟ وكام طريقة لترتيبهم؟

**متوسط:** عندك 4 ألوان وعايز تلوّن 3 خانات. كام احتمال لو التكرار مسموح؟ وكام لو مش مسموح؟

**تحدي:** اكتب دالة بتحسب `C(n,r)` باستخدام مثلث باسكال بدون `factorial`، وقارن الأداء.

{{< solution >}}

**سهل:** الاختيار ترتيبه مش مهم، فالاختيار بـ `C(6,2)`. الترتيب مهم، فبالـ `P(6,2)`.

```text
C(6,2) = 6! / (2! × 4!) = 15
P(6,2) = 6! / 4! = 30
```

```python
from math import comb, perm

print(comb(6, 2))
print(perm(6, 2))
```

الناتج `15` و`30`. الفرق إن `C` بتحسب المجموعات (مجموعة {أ, ب} هي نفسها {ب, أ})، و`P` بتحسب الترتيبات (أ-ب مختلف عن ب-أ)، فـ `P` بتساوي `C × 2!`.

**متوسط:** التكرار مسموح: كل خانة ليها 4 اختيارات مستقلة، فـ `4³ = 64`. مش مسموح: أول خانة 4، التانية 3، التالتة 2، فـ `4×3×2 = 24`.

```python
from math import perm

print(4 ** 3)
print(perm(4, 3))
```

الناتج `64` و`24`.

سؤال يستحق التفكير: لو الألوان مكررة عندك (زي 4 كرات نفس اللون)، المعادلة بتتغير لـ "التوافيق مع التكرار" `C(n+r-1, r)`، والنتيجة `C(6,3) = 20`.

**تحدي:** مثلث باسكال: كل رقم هو مجموع اللي فوقه على الشمال واليمين.

```python
def build_triangle(rows):
    triangle = [[1]]
    for index in range(1, rows):
        previous = triangle[index - 1]
        row = [1]
        for position in range(1, index):
            row.append(previous[position - 1] + previous[position])
        row.append(1)
        triangle.append(row)
    return triangle


triangle = build_triangle(10)
print(triangle[6])
print(triangle[6][2])
```

`triangle[6][2]` = `15`، وهو نفس `C(6,2)`. العلاقة: `C(n,r) = C(n-1,r-1) + C(n-1,r)`، وده بالظبط قاعدة البناء.

لو عايز دالة مباشرة لمثلث كامل:

```python
def pascal_row(n):
    row = [1]
    for k in range(1, n + 1):
        row.append(row[-1] * (n - k + 1) // k)
    return row


print(pascal_row(6))
```

الناتج `[1, 6, 15, 20, 15, 6, 1]`.

المقارنة: `factorial` بيضرب أرقام كبيرة ويكوّن أرقام ضخمة في الذاكرة، بينما صيغة `row[-1] * (n-k+1) // k` بتقسم في كل خطوة فالأرقام بتفضل معقولة. الفرق مش كبير لـ 6، بس بيبقى ملموس على 1000.

مثلث باسكال بيحسب الصف كله في `O(n²)`، وده مقبول لو محتاج الصفوف كلها. لو محتاج `C(n,r)` واحدة بس، `comb` أسرع.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تحليل تعقيد الخوارزميات (Brute Force checker).
- حساب الاحتمالات في الإحصاء.
- توليد بيانات اختبار.
- كلمات السر: عدد التوليفات الممكنة بيحدد قوة التشفير.
- خوارزميات DP على المجموعات.

{{< bit state="thinking" >}}
حاجة عملية: لو لقيت نفسك بتفكر في حل بيلف على كل المجموعات، اسأل نفسك: كام عنصر؟ لو أكتر من 25، الحل ده مش هينفع. ده مش تشاؤم، ده تقدير سريع بيوفر عليك أسبوع كتابة كود مستحيل.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`C(6,2)` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cm1" value="1"><span>30</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cm1" value="2"><span>15</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cm1" value="3"><span>12</span></label>
</div>
<p class="quiz__explain">6×5/2 = 15.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`P(6,2)` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cm2" value="1"><span>30</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cm2" value="2"><span>15</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cm2" value="3"><span>36</span></label>
</div>
<p class="quiz__explain">6×5 = 30.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">عدد المجموعات الجزئية لمجموعة 6 عناصر؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cm3" value="1"><span>6</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cm3" value="2"><span>36</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cm3" value="3"><span>64</span></label>
</div>
<p class="quiz__explain">2⁶ = 64.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إمتى الترتيب مهم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cm4" value="1"><span>لو ABC مختلف عن CBA</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cm4" value="2"><span>دايماً</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cm4" value="3"><span>أبداً</span></label>
</div>
<p class="quiz__explain">ده الفرق بين P وC.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`C(n,r)` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cm5" value="1"><span>n! / r!</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cm5" value="2"><span>n! / (n-r)!</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cm5" value="3"><span>n! / (r! × (n-r)!)</span></label>
</div>
<p class="quiz__explain">ده القانون، ويساوي C(n, n-r).</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: حاسبة احتمالات" >}}
اعمل برنامج بيحسب عدد اللجان والترتيبات لحالات مختلفة.

**معايير النجاح:**
- بياخد n وr من المستخدم.
- بيطبع P(n,r) وC(n,r) وتوليد كل مجموعة جزئية.
- بيرفض r أكبر من n.
- بيطبع عدد التوليفات لتوليد كلمة سر بطول معين من مجموعة حروف.

**تحدي إضافي:** ضيف حساب عدد التوليفات مع تكرار مسموح.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** ليه O(2ⁿ) كارثية؟

**الإجابة:** لأن كل زيادة في n بتضاعف الشغل، مش بزيده. من 20 لـ 30 بتبقى من مليون لمليار.

اللي بيفرّقك: إنك تدي مثال عملي: خوارزمية على 20 عنصر بتاخد ثانية، وعلى 40 بتاخد 13 يوم. عشان كده Brute Force على المجموعات بيبقى مرفوض.
{{< /interview >}}

{{< summary >}}
- قاعدة الضرب: قرارات مستقلة بتتضارب.
- الترتيب P، الترتيب مش مهم. الاختيار C، الترتيب مش مهم.
- `C(n,r) = C(n,n-r)`.
- مجموع المجموعات الجزئية `2ⁿ`.
{{< /summary >}}

{{< again >}}
تخيل إنك بتختار 3 أصدقاء من 5 تسافروا معاك. مش مهم مين اتكلم الأول ومين اتكلم الأخير، المهم مين جاي. ده اختيار. لكن لو بتحجز 3 كراسي طيارة بأرقام، الترتيب مهم. ده ترتيب.
{{< /again >}}

{{< grandma >}}
زي ما تختار 3 فواكه من سلة فيها 5. السلة فيها كام طريقة تطلع 3؟ الفرق بين تفاحة وبرتقانة وموزة، وتفاحة وموزة وبرتقانة، مش فرق، هي نفس التلاتة.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
