---
title: "المتغيرات والأنواع"
level: "L1"
weight: 1
date: 2026-12-27
tags: ["python"]
description: "المتغير مش صندوق، ده اسم بيلزق على قيمة. والفرق بين الأنواع مش تفصيلة، ده سبب نص الأخطاء اللي هتشوفها."
reviewed: false
---

{{< learn >}}
- تعرّف متغير وتستخدمه.
- تفرّق بين int وfloat وstr وbool.
- تفهم إن المتغير اسم مش صندوق.
- تعرف إمتى تحتاج تحوّل بين الأنواع.
{{< /learn >}}

{{< prereq >}}
كل دروس L0. محتاج تكون كتبت برنامج بياخد input.
{{< /prereq >}}

## المشكلة

عندك طالب، عايز تخزن اسمه وسنه ودرجته. كتبت:

```python
name = "أحمد"
age = 20
grade = 87.5
passed = True
```

وبعدها حاولت `age + " سنة"`، وطلعلك خطأ. مش فاهم: `age` فيه 20، و`" سنة"` نص، إيه المشكلة؟

المشكلة إن `20` و`"20"` مش نفس الحاجة، رغم إنهم بيبانوا زي بعض على الشاشة.

## محاولتك الأولى

أغلب الناس بتفتكر إن المتغير «صندوق» بيتشال فيه أي حاجة. لو ده صح، كان زمان `age = "أحمد"` بعد `age = 20` بيمسح الرقم. في بايثون ده بيشتغل عادي، والسبب إن المتغير مش صندوق.

المتغير **اسم** بيشاور على قيمة. لما بتعمل `age = 20`، الاسم `age` بيبقى بيشاور على الرقم 20. لما تعمل `age = "أحمد"`، الاسم بقى بيشاور على نص تاني. الرقم 20 لسه موجود في الذاكرة لو حد تاني بيشاور عليه.

## التشبيه

المتغير زي اسم دلع على شنطة. الشنطة هي القيمة، والاسم هو اللي بتستخدمه عشان توصلها.

لو غيّرت الاسم لشنطة تانية، الشنطة القديمة مابتتمسحش، إنت بس بقيت بتشاور على حاجة تانية.

**فين التشبيه بيقف؟** الشنطة ممكن تتغير من جوه (تحط فيها حاجة). بعض قيم بايثون ثابتة ومينفعش تتغير، زي النصوص والأرقام. عشان كده التعديل بيبقى بإنشاء قيمة جديدة، مش بتغيير القديمة.

## الرسمة

```
name  ----> "أحمد"     (str)
age   ----> 20         (int)
grade ----> 87.5       (float)
passed----> True       (bool)
```

## التتبع بالإيد

| السطر | الاسم | النوع | القيمة |
|---|---|---|---|
| `x = 5` | x | int | 5 |
| `x = 5 / 2` | x | float | 2.5 |
| `x = 5 // 2` | x | int | 2 |
| `x = "5"` | x | str | "5" |
| `x = 5 > 3` | x | bool | True |

لاحظ `5 / 2` = 2.5 (قسمة عادية بترجع float دايماً)، و`5 // 2` = 2 (قسمة صحيحة بتشيل الكسر).

```python
print(type(5))
print(type(5.0))
print(type("5"))
print(type(True))
print(5 + 5)
print("5" + "5")
```

`"5" + "5"` بيطلع `"55"`، مش 10. ده مش خطأ، ده جمع نصوص.

## المعنى العلمي

بايثون لغة **dynamically typed**: النوع مرتبط بالقيمة، مش بالمتغير. عشان كده مش محتاج تكتب `int x`. وده مريح، بس معناه إن الأخطاء بتبان وقت التشغيل مش وقت الكتابة.

الأنواع الأساسية:

| النوع | معناه | مثال |
|---|---|---|
| `int` | عدد صحيح | `42`, `-7` |
| `float` | عدد عشري | `3.14`, `2.0` |
| `str` | نص | `"أحمد"` |
| `bool` | صحيح أو غلط | `True`, `False` |
| `NoneType` | لا شيء | `None` |

`True` و`False` بيبدأوا بحرف كبير. `true` مش موجود في بايثون.

{{< warning title="غلطة شائعة: float ودقته" >}}
```python
print(0.1 + 0.2)
```

الناتج `0.30000000000000004`، مش `0.3`.

السبب إن الكمبيوتر بيمثل الأعداد العشرية بنظام ثنائي، وبعض الكسور مالهاش تمثيل دقيق (زي ما 1/3 مش ليها تمثيل عشري دقيق).

الحل للمقارنة: `abs(a - b) < 1e-9`. وللفلوس: استخدم `decimal.Decimal` أو خزّن بالقروش كأعداد صحيحة.
{{< /warning >}}

## كود

```python
name = "أحمد"
age = 20
grade = 87.5
passed = grade >= 50

print(name, age, grade, passed)
print(type(age).__name__)

next_year = age + 1
print("السنة الجاية:", next_year)

text_age = str(age)
print("السن كنص:", text_age + " سنة")
```

`type(x).__name__` بترجع اسم النوع كنص. `str(age)` بتحوّل الرقم لنص عشان تقدر تجمعه مع نص تاني.

{{< trace name="variables" />}}

## التعقيد

تخزين متغير **O(1)**: عملية واحدة.

لكن النص **O(n)** في طوله، لأن النص نفسه بيتخزن في الذاكرة بحجمه.

## تمارين

**سهل:** عرّف 5 متغيرات من أنواع مختلفة واطبع نوع كل واحد.

**متوسط:** برنامج بياخد اسم وسن، ويطبع جملة واحدة فيها الاتنين، من غير أخطاء نوع.

**تحدي:** خد رقم عشري، واطبع الجزء الصحيح والكسر منفصلين، بعدين أعد تجميعهم وقارن بالأصل.

{{< solution >}}

**سهل:**

```python
name = "أحمد"
age = 25
height = 1.75
is_student = True
grades = [90, 85, 88]

for value in [name, age, height, is_student, grades]:
    print(value, type(value).__name__)
```

الناتج:
```text
أحمد str
25 int
1.75 float
True bool
[90, 85, 88] list
```

`type(value).__name__` بترجع اسم النوع كنص، وده أنضف من `type(value)` اللي بيطبع `<class 'str'>`.

لاحظ إن `bool` نوع لوحده رغم إنه في الأصل `int` (`True == 1` و`False == 0`). ده بيفيد في بعض الحالات وبيلخبط في حالات تانية، زي لما تجمع قائمة فيها `True` مع أرقام.

**متوسط:**

```python
name = input("الاسم: ")
age_text = input("السن: ")

age = int(age_text)
message = "أهلاً " + name + "، عندك " + str(age) + " سنة"
print(message)

another = f"أهلاً {name}، عندك {age} سنة"
print(another)
```

المدخل من `input` دايماً نص، حتى لو المستخدم كتب أرقام. عشان كده لازم `int(age_text)` قبل أي حساب، أو `str(age)` لو هتلزقها في نص.

`f"..."` بتحول أي حاجة لنص تلقائياً، فمش محتاج `str()` معاها. لو نسيت التحويل في الطريقة الأولى (`"..." + age`)، هتطلع:

```text
TypeError: can only concatenate str (not "int") to str
```

ده أشهر خطأ للمبتدئين. `f-string` بتتجنبه لأنه بيحول لوحده.

**تحدي:**

```python
value = float(input("اكتب رقم عشري: "))

integer_part = int(value)
fraction_part = value - integer_part

print("الصحيح:", integer_part)
print("الكسر:", round(fraction_part, 10))
print("المجموع:", integer_part + fraction_part)
print("يساوي الأصل؟", (integer_part + fraction_part) == value)
```

جربت بـ `12.75`، والناتج:
```text
الصحيح: 12
الكسر: 0.75
المجموع: 12.75
يساوي الأصل؟ True
```

`int(value)` بتقصّ الكسر مش بتقرّب. `int(12.9)` = `12` مش `13`. لو عايز تقريب، استخدم `round`.

`round(fraction_part, 10)` مش ضرورية للحساب، بس بتمنع طباعة أرقام غريبة زي `0.7499999999999996` بسبب تخزين الـ float.

مقارنة الـ float بـ `==` نجحت هنا بالصدفة، لأن `12.75` رقم بيمثل نفسه بالظبط في الثنائي (`12 + 3/4`، و3/4 كسر ثنائي دقيق). لو جربت `0.1 + 0.2 == 0.3` هتطلع `False`، لأن الناتج الحقيقي `0.30000000000000004`.

ده مش باج في بايثون، ده نتيجة إن أغلب الكسور العشرية مالهاش تمثيل ثنائي دقيق، بنفس منطق إن 1/3 مالهاش تمثيل عشري دقيق. القاعدة: متقارنش float بـ `==`، استخدم فرق صغير:

```python
print(abs((integer_part + fraction_part) - value) < 1e-9)
```

{{< /solution >}}

## بنستخدمه فين في الشغل

- كل بياناتك في أي برنامج هي أنواع.
- قواعد البيانات ليها أنواع كمان (INTEGER, TEXT, REAL).
- أي API بيرجع JSON فيه أنواع.
- الأخطاء اللي هتشوفها في الشغل 40% منها نوع غلط.

{{< bit state="normal" >}}
لو حصلتك حيرة، اطبع `type(x)` و`print(x)`. الاتنين بيفضّحوا 90% من المشاكل.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">نوع `5 / 2` في بايثون 3؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c1q1" value="1"><span>int ويساوي 2</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c1q1" value="2"><span>float ويساوي 2.5</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c1q1" value="3"><span>str</span></label>
</div>
<p class="quiz__explain">القسمة العادية بترجع float دايماً. للقسمة الصحيحة استخدم //.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`"5" + "5"` بيساوي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c1q2" value="1"><span>10</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c1q2" value="2"><span>خطأ</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c1q2" value="3"><span>"55"</span></label>
</div>
<p class="quiz__explain">جمع نصين بيلزقهم.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه `0.1 + 0.2` مش بيساوي `0.3` بالظبط؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c1q3" value="1"><span>لأن بعض الكسور العشرية مالهاش تمثيل ثنائي دقيق</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c1q3" value="2"><span>لأن بايثون فيه خطأ</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c1q3" value="3"><span>لأن الأرقام كبيرة</span></label>
</div>
<p class="quiz__explain">نفس المشكلة موجودة في كل اللغات اللي بتستخدم IEEE 754.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">المتغير في بايثون هو إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c1q4" value="1"><span>صندوق بيتشال فيه القيمة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c1q4" value="2"><span>اسم بيشاور على قيمة في الذاكرة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c1q4" value="3"><span>نوع بيانات</span></label>
</div>
<p class="quiz__explain">عشان كده ممكن الاسم يشاور على نوع مختلف بعدين.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`type(True)` بيرجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c1q5" value="1"><span>bool</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c1q5" value="2"><span>int</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c1q5" value="3"><span>str</span></label>
</div>
<p class="quiz__explain">bool نوع مستقل، رغم إنه بيشتغل كـ 1 و0 في الحسابات.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: بطاقة بيانات" >}}
اعمل برنامج بيستقبل بيانات شخص ويحولها لأنواع صح، ويطبع بطاقة منظمة.

**معايير النجاح:**
- الاسم str، السن int، الطول float، الحالة bool.
- بيطبع نوع كل قيمة جنبها.
- بيحسب السن بعد 5 سنين.
- لو السن مش رقم، بيرفض برسالة واضحة.

**تحدي إضافي:** خليه يطبع البطاقة في جدول نصي مرتب.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `==` و`is`؟

**الإجابة:** `==` بتقارن القيم. `is` بتقارن هوية الكائن (نفس المكان في الذاكرة).

```python
a = [1, 2]
b = [1, 2]
print(a == b)
print(a is b)
```

الأول `True` والتاني `False`. الصح تستخدم `is` مع `None` بس: `if x is None`.
{{< /interview >}}

{{< summary >}}
- المتغير اسم، مش صندوق.
- `int`, `float`, `str`, `bool`, `None` هي الأساسيات.
- `5/2` float، `5//2` int.
- float مالوش دقة مطلقة، فما تقارنوش بـ `==` على طول.
{{< /summary >}}

{{< again >}}
خدها من ناحية تانية: لو الأرقام دي أسماء لأشخاص، `20` هو شخص، و`"20"` هو صورة الشخص. الصورة بتوريك نفس الشكل، بس مش هو.

لما بتجمع شخص بشخص تاني، بتحصل حاجة. لما بتجمع صورة بصورة، بتحصل حاجة تانية خالص. نفس الشكل، نتيجة مختلفة.
{{< /again >}}

{{< grandma >}}
المتغير زي كارت مكتوب عليه اسم. الكارت نفسه مش بيحمل حاجة، هو بيقولك تروح فين. لو غيّرت الكارت، إنت بس بقيت بتشاور على مكان تاني.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [CS50 — Harvard](https://cs50.harvard.edu/x/) — مقدمة البرمجة والخوارزميات
