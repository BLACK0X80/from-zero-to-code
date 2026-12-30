---
title: "الشروط: خلي البرنامج يقرر"
level: "L1"
weight: 3
date: 2026-12-30
tags: ["python"]
description: "البرنامج من غير شروط بيبقى خط واحد. الشروط هي اللي بتخليه يفتكر ويتصرف."
reviewed: false
---

{{< learn >}}
- تكتب `if` و`elif` و`else` صح.
- تفرّق بين الشروط المتسلسلة والمستقلة.
- تفهم `and` و`or` و`not` وإزاي بيقفلوا.
- تتجنب أشهر غلطة في المقارنات.
{{< /learn >}}

{{< prereq >}}
درس العمليات والمدخلات.
{{< /prereq >}}

## المشكلة

برنامجك بيسأل عن السن ويطبع «بالغ» أو «قاصر». كتبت:

```python
age = int(input("السن: "))
if age >= 18:
    print("بالغ")
if age < 18:
    print("قاصر")
```

بيشتغل. بس لو عايز تضيف «مراهق» (13-17)، هتكتب شرط تالت وتعيد المقارنات. ولو الشرط الأول اتحقق، الشرط التاني بيتنفذ كمان لو الشروط مش متنافية.

المشكلة إن `if` مستقلة: كل واحدة بتتحاسب لوحدها. محتاج تربطهم.

## محاولتك الأولى

بتكتب `if` ورا بعض وتفتكر إنهم متصلين. مش متصلين. بايثون بيقيّم كل واحدة من أول وجديد.

الحل: `elif` بمعنى «وإلا لو». لو شرط قبلها اتحقق، الباقي بيتخطى.

## التشبيه

`if` زي ما تسأل خمس بوابين نفس السؤال، وكل واحد يرد لوحده.

`elif` زي بواب واحد عنده قائمة: «لو الحالة دي، اعمل كذا. لو لأ، شوف اللي بعدها». أول حالة تنطبق بتتنفذ، والباقي بيتخطى.

**فين التشبيه بيقف؟** البواب البشري ممكن يغلط ويوقفك مرتين. `elif` مضمونة إن واحدة بس تتنفذ.

## الرسمة

```
if age >= 18:
    "بالغ"
elif age >= 13:
    "مراهق"
elif age >= 6:
    "طفل"
else:
    "رضيع"
```

الترتيب مهم. لو بدأت بـ `age >= 6` الأول، كل واحد فوق 6 هيدخل هناك، ومش هيوصل للبالغ.

## التتبع بالإيد

| السن | أول شرط | تاني شرط | تالت شرط | else | الناتج |
|---|---|---|---|---|---|
| 20 | صح | - | - | - | بالغ |
| 15 | غلط | صح | - | - | مراهق |
| 8 | غلط | غلط | صح | - | طفل |
| 2 | غلط | غلط | غلط | صح | رضيع |

لاحظ إن شرط 15 «صح» في التاني، وبالتالي التالت مبيتقيّمش أصلاً.

**عمليات المقارنة:**

| العملية | معناها |
|---|---|
| `==` | يساوي |
| `!=` | لا يساوي |
| `>` | أكبر |
| `<` | أصغر |
| `>=` | أكبر أو يساوي |
| `<=` | أصغر أو يساوي |

**الربط:**

| العملية | بترجع True لو |
|---|---|
| `a and b` | الاتنين صح |
| `a or b` | واحد على الأقل صح |
| `not a` | a غلط |

## المعنى العلمي

بايثون بيقيّم الشرط لـ bool. أي قيمة تقدر تتقيّم كـ bool: الصفر والنص الفاضي والقوائم الفاضية و`None` كلهم **falsy**، وأي حاجة تانية **truthy**.

```python
if []:
    print("هيطبع")
else:
    print("مش هيطبع")
```

`[]` falsy، فالـ else هي اللي بتتنفذ.

`and` و`or` في بايثون بترجع **قيمة**، مش bool. `a or b` بترجع `a` لو `a` truthy، وإلا `b`. ده اسمه **short-circuit**: `b` مش بيتقيّم لو مش محتاجه.

{{< warning title="غلطة شائعة: = بدل ==" >}}
```python
if x = 5:
```

ده `SyntaxError`. `=` تعيين، `==` مقارنة.

وفي لغات تانية زي C، ده بيشتغل وبيعمل مشكلة صامتة. بايثون ألطف، بيرفض.
{{< /warning >}}

## كود

```python
grade = float(input("الدرجة: "))

if grade >= 90:
    print("امتياز")
elif grade >= 80:
    print("جيد جداً")
elif grade >= 70:
    print("جيد")
elif grade >= 60:
    print("مقبول")
elif grade >= 50:
    print("ضعيف")
else:
    print("راسب")

if 0 <= grade <= 100:
    print("الدرجة في النطاق")
else:
    print("درجة غير صحيحة")
```

لاحظ `0 <= grade <= 100`: بايثون بيسمح بسلسلة مقارنات زي الرياضة. ده مش موجود في كل اللغات.

{{< playground title="جرّب الشرط بنفسك" >}}
age = 17

if age >= 18:
    print("بالغ")
elif age >= 13:
    print("مراهق")
else:
    print("طفل")
{{< /playground >}}

## التعقيد

الشرط **O(1)**، بس سلسلة `elif` بتقيّم بالترتيب. لو عندك 100 حالة، في المتوسط بتقيّم 50، يعني **O(n)**.

لو الحالات كتير ومتقسمة، استخدم قاموس أو `match`:

```python
actions = {"زائد": add, "ناقص": sub}
actions.get(op, unknown)()
```

ده **O(1)** في المتوسط.

{{< parsons name="l1-conditions-grade" />}}

{{< parsons name="l1-conditions-max3" />}}

## تمارين

**سهل:** برنامج بيقول لو الرقم موجب أو سالب أو صفر.

**متوسط:** برنامج بيقول لو السنة كبيسة.

**تحدي:** برنامج بيصنّف مثلث حسب أطوال أضلاعه، وبيرفض الأطوال اللي مش بتكوّن مثلث.

{{< solution >}}

**سهل:** بتقارن بالتلات حالات بالترتيب. الأهم إنك تسأل عن الموجب الأول، لأن لو سألت عن السالب الأول هتغلط في حالة الصفر.

```python
number = float(input("اكتب رقم: "))

if number > 0:
    print("موجب")
elif number < 0:
    print("سالب")
else:
    print("صفر")
```

جربت بـ `5` و`-3` و`0`، والناتج "موجب" و"سالب" و"صفر".

**متوسط:** قاعدة السنة الكبيسة: بتقبل القسمة على 4، إلا لو بتقبل القسمة على 100، إلا لو بتقبل القسمة على 400.

```python
year = int(input("اكتب السنة: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("سنة كبيسة")
else:
    print("سنة عادية")
```

جربت: `2000` كبيسة، `1900` عادية، `2024` كبيسة، `2023` عادية، `2100` عادية، `2400` كبيسة.

الحالة اللي بتلخبط الناس هي `1900`: بتتقسم على 4، بس بتتقسم على 100، ومش على 400، فبتطلع عادية. و`2000` بتتقسم على 400، فبتطلع كبيسة. ده السبب إن الاستثناء `% 400` لازم يكون موجود، ومن غيره `1900` هتطلع كبيسة غلط.

**تحدي:**

```python
def classify_triangle(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return "أطوال مش صالحة"
    if a + b <= c or a + c <= b or b + c <= a:
        return "مش بتكوّن مثلث"
    if a == b == c:
        return "متساوي الأضلاع"
    if a == b or b == c or a == c:
        return "متساوي الساقين"
    return "مختلف الأضلاع"


for sides in [(3, 3, 3), (3, 3, 4), (3, 4, 5), (1, 2, 10), (0, 4, 5), (5, 5, 10)]:
    print(sides, classify_triangle(*sides))
```

الناتج:
```text
(3, 3, 3) متساوي الأضلاع
(3, 3, 4) متساوي الساقين
(3, 4, 5) مختلف الأضلاع
(1, 2, 10) مش بتكوّن مثلث
(0, 4, 5) أطوال مش صالحة
(5, 5, 10) مش بتكوّن مثلث
```

شرط المثلث هو إن مجموع أي ضلعين أكبر من التالت، مش أكبر أو يساوي. عشان كده `(5, 5, 10)` مرفوضة: `5 + 5 = 10`، والمثلث بيتحول لخط مستقيم.

الترتيب مهم: بنتحقق من الأطوال الصالحة الأول، بعدين شرط المثلث، بعدين التصنيف. لو بدأت بالتصنيف، `(5,5,10)` هتطلع "متساوي الساقين" وهي مش مثلث أصلاً.

{{< /solution >}}

## بنستخدمه فين في الشغل

- التحقق من المدخلات (Validation).
- الصلاحيات: لو المستخدم أدمن، اعرض.
- منطق الأعمال: لو الطلب أكبر من 100، اعمل خصم.
- كل مكان فيه «لو» في الكلام، فيه `if` في الكود.

{{< bit state="thinking" >}}
سؤال يفرّقك: لو الشرط الأول والتاني الاتنين ممكن يتحققوا (زي age >= 13 و age >= 6)، ليه بنحط الأكبر الأول؟ عشان نضمن إن التصنيف الأدق بياخد الأولوية. لو بدأت بالأصغر، كل واحد هيبقى «طفل».
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">إيه الفرق بين `if` و`elif`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c3q1" value="1"><span>مفيش فرق</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c3q1" value="2"><span>elif بتتقيّم بس لو اللي قبلها غلط</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c3q1" value="3"><span>if أسرع</span></label>
</div>
<p class="quiz__explain">elif مربوطة بسلسلة واحدة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`not (5 > 3)` بيساوي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c3q2" value="1"><span>True</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c3q2" value="2"><span>5</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c3q2" value="3"><span>False</span></label>
</div>
<p class="quiz__explain">5>3 صح، والنفي بيخليها غلط.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`if []:` هيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c3q3" value="1"><span>هيدخل else لأن القائمة الفاضية falsy</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c3q3" value="2"><span>هيرمي خطأ</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c3q3" value="3"><span>هيدخل if</span></label>
</div>
<p class="quiz__explain">القائمة الفاضية falsy في بايثون.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`0 <= x <= 100` في بايثون معناه إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c3q4" value="1"><span>خطأ، لازم شرطين بـ and</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c3q4" value="2"><span>x بين 0 و100</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c3q4" value="3"><span>x أصغر من صفر أو أكبر من 100</span></label>
</div>
<p class="quiz__explain">بايثون بيدعم سلسلة المقارنات زي الرياضة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`a or b` بترجع إيه لو `a` قيمة truthy؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c3q5" value="1"><span>a نفسها</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c3q5" value="2"><span>True</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c3q5" value="3"><span>b</span></label>
</div>
<p class="quiz__explain">or بترجع أول قيمة truthy، وبتوقف عندها.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: تصنيف الدرجات" >}}
اعمل برنامج بياخد درجة ويعطي تقدير، وبيتحقق من صحة الدرجة الأول.

**معايير النجاح:**
- بيرفض أي درجة أقل من 0 أو أكبر من 100.
- التقديرات: A, B, C, D, F.
- بيطبع النسبة المئوية.
- بيطبع رسالة تشجيع مختلفة حسب التقدير.

**تحدي إضافي:** خليه يقرا درجات 5 مواد ويطبع التقدير النهائي حسب المتوسط.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي ترتب الشروط في سلسلة `elif` عشان تكون صح؟

**الإجابة:** من الأضيق للأوسع، أو من الأكبر للأصغر لو الشروط متداخلة. القاعدة: أول شرط يتحقق بياخد الحالة، فلو حطيت العام قبل الخاص، الخاص مش هيوصل.

اللي بيفرّقك: إنك تدي مثال (سن 20، لو بدأت بـ >= 6 هيطلع «طفل»).
{{< /interview >}}

{{< summary >}}
- `if/elif/else` سلسلة واحدة، واحدة بس تتنفذ.
- `==` مقارنة، `=` تعيين.
- الفاضي و`0` و`None` falsy.
- `and`/`or` بيقفلوا بدري ويرجعوا قيمة مش bool.
{{< /summary >}}

{{< again >}}
فكر فيها زي ما بتنظم يومك: «لو الدنيا مطرت، خد الشمسية. وإلا لو الشمس قوية، خد الكاب. وإلا خد حاجة خفيفة». إنت مش بتقرر التلاتة مع بعض، بتقرر واحد بس. ده `elif`.
{{< /again >}}

{{< grandma >}}
زي ما الدكتور بيقولك: لو الحرارة عالية، خد دوا. وإلا لو عادية، ارتاح. وإلا لو واطية، غطي نفسك. مش هيقولك خد الدوا وارتاح في نفس الوقت.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [CS50 — Harvard](https://cs50.harvard.edu/x/) — مقدمة البرمجة والخوارزميات
