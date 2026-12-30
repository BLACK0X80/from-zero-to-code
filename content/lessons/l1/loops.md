---
title: "اللفّات: كرّر من غير زهق"
level: "L1"
weight: 4
date: 2026-12-30
tags: ["python"]
description: "اللفة هي اللي بتحوّل برنامج بيعمل حاجة واحدة لبرنامج بيعملها ألف مرة. وهنا بتتعلم تختار اللفة الصح."
reviewed: false
---

{{< learn >}}
- تستخدم `for` و`while` صح.
- تفرّق بينهم وتختار الأنسب.
- تتحكم في اللفة بـ `break` و`continue`.
- تتجنب اللفة اللي مابتخلصش.
{{< /learn >}}

{{< prereq >}}
درس الشروط.
{{< /prereq >}}

## المشكلة

عايز تطبع الأرقام من 1 لـ 100. بتكتب 100 سطر `print`. بيشتغل، بس ده مش كود، ده نسخ ولزق.

وبعدها عايز مجموعهم. هتكتب 100 سطر تاني؟

المشكلة مش في الكتابة، المشكلة إن لو الرقم اتغير لـ 1000، هتعيد كل حاجة.

## محاولتك الأولى

بتكتب `while` وتنسى تحدّث المتغير:

```python
i = 1
while i <= 10:
    print(i)
```

ده بيطبع 1 طول عمرك. البرنامج مش غلط، هو بيعمل اللي إنت قلت عليه بالحرف. إنت قلت «طول ما i أصغر من 10»، وهو بيفضل صح للأبد.

## التشبيه

`for` زي ما تقول «امشي على كل طالب في الفصل». إنت عارف العدد مقدمًا، وإنت بتعدي على كل واحد مرة.

`while` زي ما تقول «فضل اسأل لحد ما حد يرد». مش عارف عدد المرات، بس عارف إمتى تقف.

**فين التشبيه بيقف؟** `for` في بايثون مش لازم تعرف العدد، ممكن تمشي على أي حاجة قابلة للتكرار (ملف مثلاً). الفكرة إنك بتقول «امشي على كل عنصر»، مش «كرر n مرة».

## الرسمة

```
for:
  [عنصر 1] → [عنصر 2] → [عنصر 3] → خلص
  عدد المرات معروف من المجموعة

while:
  هل الشرط صح؟ → نعم → نفّذ → ارجع اسأل
                → لأ  → خلص
  عدد المرات غير معروف
```

## التتبع بالإيد

```python
total = 0
for i in range(1, 6):
    total = total + i
print(total)
```

| الدورة | i | total قبل | total بعد |
|---|---|---|---|
| 1 | 1 | 0 | 1 |
| 2 | 2 | 1 | 3 |
| 3 | 3 | 3 | 6 |
| 4 | 4 | 6 | 10 |
| 5 | 5 | 10 | 15 |

`range(1, 6)` بيدي 1،2،3،4،5. **مش** 6. النهاية مش داخلة.

```python
for i in range(5):
    print(i)
```

بيدي 0،1،2،3،4. لو عايز 1-5: `range(1, 6)`.

```python
for i in range(0, 10, 2):
    print(i)
```

بيدي 0،2،4،6،8. التالت هو الخطوة.

## المعنى العلمي

`range` مش بتبني قائمة، هي بترجع كائن بيولّد الأرقام واحد واحد. عشان كده `range(1000000000)` مش بياخد جيجا في الذاكرة.

`while` بتقيّم الشرط قبل كل دورة. لو الشرط غلط من الأول، اللفة مش بتتنفذ ولا مرة.

`break` بتخرج من اللفة فوراً. `continue` بتتخطى باقي الدورة وتنقل للي بعدها.

```python
for i in range(10):
    if i == 3:
        continue
    if i == 7:
        break
    print(i)
```

بيطبع 0،1،2،4،5،6. وقف عند 7.

{{< warning title="خد بالك: اللفة اللي مابتخلصش" >}}
```python
while True:
    print("أهلاً")
```

ده بيفضل شغال لحد ما تقفله بـ Ctrl+C.

في الشغل، لفة مش بتخلص = سيرفر واقع. دايماً تأكد إن فيه حالة خروج، ولو بالـ `break` أو شرط بيتغير.
{{< /warning >}}

## كود

```python
for number in range(1, 11):
    print(number, "مربعه:", number ** 2)

total = 0
count = 0
while True:
    value = input("رقم (أو s للخروج): ")
    if value == "s":
        break
    total = total + float(value)
    count = count + 1

if count:
    print("المتوسط:", total / count)
else:
    print("مفيش أرقام")
```

البرنامج ده بيقرا أرقام لحد ما تقوله خلص، وبيحسب المتوسط. لاحظ إن `count` مهم: من غيره مش عارف تقسم على كام.

{{< playground title="جرّب اللفة بنفسك" >}}
for number in range(1, 6):
    print(number, number * number)
{{< /playground >}}

{{< trace name="loops" />}}

## التعقيد

اللفة اللي بتمشي على n عنصر بتكلف **O(n)**.

لفة جوه لفة على n عنصر كل واحدة بتكلف **O(n²)**.

```python
for i in range(n):
    for j in range(n):
        print(i, j)
```

ده بيكلف n×n. لو n=1000، ده مليون عملية. لو n=10000، ده 100 مليون. الفرق مش خطي، ده كارثي.

{{< parsons name="l1-loops-sum" />}}

{{< parsons name="l1-loops-table" />}}

## تمارين

**سهل:** اطبع الأرقام الزوجية من 1 لـ 20.

**متوسط:** اطبع جدول الضرب من 1 لـ 10 في شكل جدول مرتب.

**تحدي:** اطبع الأعداد الأولية من 1 لـ 100، وعدّهم.

{{< solution >}}

**سهل:**

```python
for number in range(2, 21, 2):
    print(number)
```

الناتج `2 4 6 ... 20`. الـ `range(start, stop, step)` بتوقف قبل `stop`، فـ `21` مش بتتطبع. لو كتبت `range(2, 20, 2)` هتقف عند `18` وده غلط شائع.

الطريقة التانية، لو عايز تتحقق من كل رقم:

```python
for number in range(1, 21):
    if number % 2 == 0:
        print(number)
```

الاتنين بيدوا نفس الناتج. التانية أوضح في المعنى ("الأرقام اللي بتتقسم على 2")، والأولى أسرع شوية لأنها مش بتلف على الأرقام الفردية أصلاً. للـ 20 رقم مش فارقة، بس على نطاق كبير التانية بتضيع نص الشغل.

**متوسط:**

```python
for row in range(1, 11):
    line = ""
    for column in range(1, 11):
        line += str(row * column).rjust(4)
    print(line)
```

الناتج 10 سطور، كل سطر فيه 10 أرقام مفصولة بفراغات، والأعمدة مصطفة. `rjust(4)` معناها "حط الرقم في مساحة 4 حروف محاذية لليمين". من غيرها، الأرقام هتبقى ملزوقة في بعضها ومش هتعرف تقرا الجدول.

نسخة أقصر بنفس الناتج:

```python
for row in range(1, 11):
    print(" ".join(f"{row * column:3d}" for column in range(1, 11)))
```

`f"{value:3d}"` معناها "اطبع الرقم في 3 خانات". لو حطيت `3` بدل `4`، الأرقام لحد 100 بتنفع، بس أول سطر هيبقى أقل فراغ من التاني. جرّب الاتنين وشوف الفرق بعينك.

**تحدي:**

```python
def is_prime(number):
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


primes = [number for number in range(1, 101) if is_prime(number)]
print(primes)
print("العدد:", len(primes))
```

الناتج: القائمة فيها `[2, 3, 5, 7, 11, ..., 97]`، والعدد **25**.

الشرط `divisor * divisor <= number` هو اللي بيخلي الدالة سريعة. لو بدأت من 2 ولحد `number - 1`، هتشتغل أكتر بكتير وتطلع نفس النتيجة. السبب: لو الرقم عنده قاسم أكبر من جذره التربيعي، لازم يكون عنده قاسم أصغر منه، فمش محتاج تدوّر في النص التاني.

الحالة `number < 2` مهمة، لأن 1 مش أولي بالتعريف، و0 و1 كانوا هيطلعوا أوليين لو بدأت العد من 2 على طول.

تحقق سريع: 97 آخر عدد أولي قبل 100، و100 مش أولي (بتتقسم على 2). فيه 25 عدد أولي من 1 لـ 100.

{{< /solution >}}

## بنستخدمه فين في الشغل

- معالجة كل صف في ملف أو جدول.
- البحث عن عنصر.
- إعادة المحاولة عند فشل الاتصال.
- عرض القوائم في الواجهات.
- التجميع والحسابات الإحصائية.

{{< bit state="normal" >}}
اللفة اللي بتوقف civilisation: لو عندك `while` ومش عارف إمتى تقف، دوس Ctrl+C. لو الكود في سيرفر، ده مش هينفع. عشان كده بنكتب شرط خروج صريح من الأول.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`range(1, 6)` بيدي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c4q1" value="1"><span>1،2،3،4،5،6</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c4q1" value="2"><span>1،2،3،4،5</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c4q1" value="3"><span>0،1،2،3،4،5</span></label>
</div>
<p class="quiz__explain">النهاية مش داخلة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إمتى تستخدم `while` بدل `for`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c4q2" value="1"><span>لما عدد المرات مش معروف</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c4q2" value="2"><span>لما بتعدي على قائمة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c4q2" value="3"><span>لما بتحسب مجموع</span></label>
</div>
<p class="quiz__explain">العكس: for للعدد المعروف أو المجموعة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`break` بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c4q3" value="1"><span>بتوقف البرنامج كله</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c4q3" value="2"><span>بتتخطى الدورة الحالية</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c4q3" value="3"><span>بتخرج من اللفة كلها</span></label>
</div>
<p class="quiz__explain">continue هي اللي بتتخطى الدورة الحالية.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">لفة جوه لفة على n عنصر. التعقيد؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c4q4" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c4q4" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c4q4" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">n × n = n².</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`range` بتبني قائمة كاملة في الذاكرة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c4q5" value="1"><span>لأ، بتولّد القيم واحد واحد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c4q5" value="2"><span>أيوه، عشان كده بتاخد ذاكرة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c4q5" value="3"><span>حسب إصدار بايثون</span></label>
</div>
<p class="quiz__explain">range كائن lazy، بيولّد لما تحتاجه.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: جدول الضرب" >}}
اعمل برنامج بيطبع جدول ضرب من 1 لـ n، منظم في أعمدة.

**معايير النجاح:**
- بياخد n من المستخدم.
- الأعمدة مصطفة (استخدم f-string مع محاذاة).
- بيرفض n أقل من 1.
- بيطبع عنوان للجدول.

**تحدي إضافي:** خليه يطبع ربع الجدول بس، من غير التكرار المتماثل.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `for x in range(n)` و`while` في الأداء؟

**الإجابة:** `for` في بايثون أسرع نسبياً لأنه بيستخدم بروتوكول التكرار المدمج. `while` بيعيد تقييم الشرط كل مرة وبيبقى أبطأ لو الشرط فيه عملية.

لكن الفرق الحقيقي إن `for` أوضح في القراية لما بتعدي على مجموعة، والوضوح أهم من فرق أداء صغير.
{{< /interview >}}

{{< summary >}}
- `for` للتكرار على مجموعة أو عدد معروف.
- `while` لحد ما الشرط يبقى غلط.
- `range(a, b)` النهاية مش داخلة.
- `break` خروج كامل، `continue` تخطي دورة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتوزع كراتين على شقق. لو عارف إن فيه 10 شقق، بتعد 1 لحد 10 (`for`). لو الشقق في عمارة مش عارف عددها، بتفضل تخبط وتقول «فيه حد؟» لحد ما محدش يرد (`while`).
{{< /again >}}

{{< grandma >}}
اللفة زي الطابور: بتقول تنفيذ مرة لكل واحد في الطابور. لو الطابور مش معروف طوله، بتفضل تنده لحد ما محدش يرد.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [CS50 — Harvard](https://cs50.harvard.edu/x/) — مقدمة البرمجة والخوارزميات
