---
title: "أول برنامج والـ Terminal"
level: "L0"
weight: 5
date: 2026-12-12
tags: ["tools", "python"]
description: "من أول سطر لبرنامج بياخد مدخل ويطلع ناتج، وإزاي تستخدم الـ Terminal من غير ما تخاف منه."
reviewed: false
---

{{< learn >}}
- تكتب وتشغّل أول برنامج كامل.
- تفرّق بين Print وInput.
- إزاي تتعامل مع الأخطاء البسيطة.
- 10 أوامر Terminal هتستخدمهم كل يوم.
{{< /learn >}}

{{< prereq >}}
درس تسطيب Python وVS Code. لازم تكون شغّلت `python hello.py` مرة على الأقل.
{{< /prereq >}}

## المشكلة

طبعت «أهلاً» وفرحت. بعدها عايز تعمل برنامج بياخد اسمك ويقولك أهلاً باسمك. بتكتب حاجة، مش بتشتغل، ومش عارف ليه.

المشكلة إن `print` بتطبع بس. مش بتسمع. محتاج أمر تاني للاستماع.

## محاولتك الأولى

أغلب الناس بتحاول تخزّن نتيجة `print` في متغير. `name = print("اسمك؟")` وده بيدي `None`، لأن `print` بترجع «لا شيء».

`print` بتطبع على الشاشة وبترجع `None`. `input` بتطبع السؤال وترجع اللي المستخدم كتبه **كنص**، دايماً نص.

## التشبيه

`print` زي إنت بتتكلم. `input` زي إنت بتسأل وتستنى رد.

لما بتسأل حد سؤال، بترد عليك بكلام. حتى لو سألته «عندك كام سنة؟» ورد «20»، هو قال كلمة «عشرين»، مش أعطاك رقم. لو عايز تحسب بيه، لازم تحوّله لرقم.

**فين التشبيه بيقف؟** في الحياة بتفهم من السياق إنه قصد رقم. بايثون مش بيفهم السياق، فمحتاج تحويل صريح بـ `int()`.

## الرسمة

```
input("اسمك؟")  →  "أحمد"  (نص)
                              |
                              v
                    print("أهلاً " + name)
                              |
                              v
                    "أهلاً أحمد"
```

## التتبع بالإيد

```python
name = input("اسمك إيه؟ ")
age = input("عندك كام سنة؟ ")
print("أهلاً " + name)
print("السنة الجاية عندك", int(age) + 1)
```

لو المدخلات كانت `أحمد` و`20`:

| السطر | اللي بيحصل | قيمة المتغير |
|---|---|---|
| 1 | بيسأل ويستنى | name = "أحمد" |
| 2 | بيسأل ويستنى | age = "20" (نص) |
| 3 | بيجمع نصين | بيطبع «أهلاً أحمد» |
| 4 | بيحوّل age لرقم ويضيف 1 | بيطبع «السنة الجاية عندك 21» |

لاحظ إن السطر 3 جمع نص + نص. لو حاولت `"أهلاً " + age` مع رقم، بايثون هيرفض.

## المعنى العلمي

الـ **Terminal** هو واجهة نصية لنظام التشغيل. كل أمر فيه بيعمل حاجة واحدة. في أدوات رسومية بتعمل نفس الحاجات، لكن الـ Terminal أسرع وأدق وبيشتغل على السيرفرات.

`input()` بترجع **string** دايماً. تحويلها بـ `int()` ممكن يفشل لو المستخدم كتب حروف. ده اسمه **ValueError**، ومش مشكلة، ده مدخل غلط محتاج معالجة.

{{< warning title="غلطة شائعة: input دايماً نص" >}}
```python
age = input("السن: ")
print(age + 1)
```

ده هيدي `TypeError` لأنك بتحاول تجمع نص ورقم.

الصح:
```python
age = int(input("السن: "))
print(age + 1)
```
{{< /warning >}}

## كود

```python
print("برنامج الترحيب")
name = input("اكتب اسمك: ")
age = int(input("اكتب سنك: "))

next_year = age + 1
print("أهلاً يا", name)
print("السنة الجاية هتبقى", next_year, "سنة")
```

أول سطر بيطبع عنوان. بعد كده بناخد اسم، وبعدها سن مع تحويل لرقم. بعدها بنحسب، وبعدها بنطبع. الترتيب مهم: مش ممكن تستخدم `next_year` قبل ما تحسبها.

{{< playground title="شغّل برنامج الترحيب" >}}
print("برنامج الترحيب")
name = input()
age = int(input())

next_year = age + 1
print("أهلاً يا", name)
print("السنة الجاية هتبقى", next_year, "سنة")
{{< /playground >}}

افتح «لو الكود بياخد مدخلات» واكتب اسمك في سطر وسنك في السطر اللي بعده. ده أول برنامج بايثون حقيقي بيشتغل تحت إيدك.

## التعقيد

البرنامج ده **O(1)** في عدد الخطوات: 5 خطوات ثابتة مهما كان المدخل.

المساحة كمان **O(1)**: متغيرين بس. حتى لو الاسم طويل، المساحة بتزيد بطول الاسم، وده **O(n)** في طول النص.

## تمارين

**سهل:** اعمل برنامج بياخد رقم ويطبع مربعه.

**متوسط:** برنامج بياخد ثلاثة أرقام ويطبع المتوسط.

**تحدي:** برنامج بياخد اسم وسن، ويقولك إنت في أنهي مرحلة دراسية بناءً على السن، ولو السن مش منطقي يطبع رسالة.

{{< solution >}}

**سهل:**

```python
number = int(input("اكتب رقم: "))
print(number * number)
```

لو كتبت `7` بيطبع `49`، ولو `-4` بيطبع `16`. الضرب في نفسه بيدي مربع موجب دايماً.

**متوسط:**

```python
a = float(input("الرقم الأول: "))
b = float(input("الرقم التاني: "))
c = float(input("الرقم التالت: "))
print((a + b + c) / 3)
```

جربت بـ `10` و`20` و`30`، والناتج `20.0`. جربت بـ `0` و`100` و`50` والناتج `50.0`. استخدمت `float` مش `int` عشان المتوسط ممكن يطلع كسر.

القسمة على عدد ثابت `3` آمنة هنا، لأن `input` بترجع 3 أرقام دايماً. لو كنت بتاخد قائمة متغيرة الطول، لازم تتأكد إنها مش فاضية قبل القسمة.

**تحدي:**

```python
name = input("الاسم: ")
age_text = input("السن: ")

try:
    age = int(age_text)
except ValueError:
    print("السن لازم يكون رقم صحيح")
else:
    if age < 0 or age > 120:
        print("السن مش منطقي")
    elif age < 6:
        print(name + " قبل المدرسة")
    elif age < 12:
        print(name + " في الابتدائي")
    elif age < 15:
        print(name + " في الإعدادي")
    elif age < 18:
        print(name + " في الثانوي")
    elif age < 23:
        print(name + " في الجامعة")
    else:
        print(name + " خلص الدراسة")
```

جربت الحدود كلها: `-1` و`200` طلعوا "السن مش منطقي"، و`5` قبل المدرسة، و`10` ابتدائي، و`13` إعدادي، و`17` ثانوي، و`20` جامعة، و`40` خلص الدراسة.

فيه أكتر من حل. ممكن تستخدم `if` متداخلة بدل `elif`، وممكن تتحقق من الرقم بـ `age_text.isdigit()` بدل `try`. الـ `try` أنضف لأنه بيغطي الحالات اللي `isdigit` بيفشل فيها زي `" 20"` أو `"-5"`.

{{< /solution >}}

## بنستخدمه فين في الشغل

- سكربتات بتشغّل من الـ Terminal على السيرفر.
- أدوات بيعملها الفريق لأتمتة المهام.
- أي أمر `git` أو `docker` أو `npm` هو برنامج بياخد مدخلات من الـ Terminal.

{{< bit state="happy" >}}
أول برنامج بياخد مدخل هو لحظة مهمة. من هنا بقيت بتعمل حاجة بتتفاعل مع المستخدم، مش بس بتطبع ثابت.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">input() بترجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b5q1" value="1"><span>رقم دايماً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b5q1" value="2"><span>نص دايماً</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b5q1" value="3"><span>حسب اللي المستخدم كتبه</span></label>
</div>
<p class="quiz__explain">input بترجع string دايماً، حتى لو المستخدم كتب أرقام.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`print` بترجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b5q2" value="1"><span>النص اللي طبعته</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b5q2" value="2"><span>رقم السطر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b5q2" value="3"><span>None</span></label>
</div>
<p class="quiz__explain">print بتطبع على الشاشة وبترجع None، ومش ينفع تخزّن نتيجتها.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`"أهلاً " + 5` هيدي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b5q3" value="1"><span>TypeError</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b5q3" value="2"><span>أهلاً 5</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b5q3" value="3"><span>أهلاً5</span></label>
</div>
<p class="quiz__explain">مش ممكن تجمع نص ورقم. محتاج str(5) أو f-string.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`int("20")` بترجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b5q4" value="1"><span>"20"</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b5q4" value="2"><span>20</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b5q4" value="3"><span>None</span></label>
</div>
<p class="quiz__explain">بتحوّل النص لرقم صحيح.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`int("عشرين")` هيدي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b5q5" value="1"><span>20</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b5q5" value="2"><span>0</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b5q5" value="3"><span>ValueError</span></label>
</div>
<p class="quiz__explain">int مش بيفهم الكلام، بيفهم أرقام فقط.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: بطاقة تعريف" >}}
اعمل برنامج بياخد الاسم والسن والمدينة، ويطبع بطاقة مرتبة.

**معايير النجاح:**
- البطاقة ليها عنوان وإطار.
- السن بيتحوّل لرقم، والبرنامج مايوقعش لو المستخدم كتب حروف.
- بيطبع السن بعد 10 سنين.
- لو الاسم فاضي، بيقول للمستخدم يكتبه.

**تحدي إضافي:** خليه يطبع البطاقة مرتين: مرة بالعربي ومرة بالإنجليزي.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `input` و`sys.stdin`؟

**الإجابة:** `input` دالة بسيطة بتقرا سطر وتشيل السطر الجديد. `sys.stdin` قناة أوسع بتقدر تقرا منها بحرية، وبتنفع للقراية من ملف بـ `python app.py < file.txt`. الاتنين بيقروا من نفس المكان (Standard Input)، لكن بمستوى تحكم مختلف.
{{< /interview >}}

{{< summary >}}
- `print` بتطبع وبترجع `None`.
- `input` بتقرا وترجع نص دايماً.
- `int()` بتحوّل النص لرقم، وبترمي `ValueError` لو فشلت.
- الترتيب في البرنامج مهم.
{{< /summary >}}

{{< again >}}
فكر فيها زي ما بتسأل صاحبك: «هات رقم تليفونه». هو بيقولك الرقم بالكلام. لو عايز تخزنه في دفتر أرقام، لازم تكتبه كأرقام مش ككلمات. نفس الحاجة: `input` بيجيب الكلام، و`int` بيحوّله لرقم.
{{< /again >}}

{{< grandma >}}
البرنامج زي الموظف: بتقوله «طبع الاسم»، بيطبع. بتقوله «اسأل الاسم واستنى»، بيسأل ويستنى. لو عايز يحسب، لازم تقوله «حوّل الكلام لرقم الأول».
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [CS50 — Harvard](https://cs50.harvard.edu/x/) — مقدمة البرمجة والخوارزميات
- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
