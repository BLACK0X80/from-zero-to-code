---
title: "قراءة رسالة الخطأ"
level: "L0"
weight: 6
date: 2026-12-11
tags: ["debug"]
description: "رسالة الخطأ مش عقاب، دي إحداثيات. هنا بتتعلم تقراها في 30 ثانية وتعرف المشكلة فين."
reviewed: false
---

{{< learn >}}
- تعرف مكونات رسالة الخطأ الثلاثة.
- تفرّق بين أنواع الأخطاء الشائعة.
- تمشي من آخر سطر لفوق بالترتيب الصح.
- تستخدم رسالة الخطأ بدل ما تخمّن.
{{< /learn >}}

{{< prereq >}}
درس «أول برنامج». محتاج تكون كتبت برنامج بياخد `input` وشغّلته.
{{< /prereq >}}

## المشكلة

شغّلت برنامجك، والشاشة اتكست بالأحمر. أول ردة فعلك: تقفل الـ Terminal وتفتح الملف وتغيّر حاجات عشوائية لحد ما يشتغل.

ده اسمه البرمجة بالتخمين، وبتاكل ساعات. رسالة الخطأ فيها اسم المشكلة، ورقم السطر، ونوع الغلط. يعني هي بتقولك فين بالظبط.

## محاولتك الأولى

كتير بيقروا أول سطر في الرسالة. وده عكس الصح. أول سطر في بايثون بيقول `Traceback (most recent call last)`: يعني «اتبع الأثر من الأقدم للأحدث». آخر سطر هو اللي فيه نوع الخطأ، والسطر اللي قبله هو مكانه في كودك.

## التشبيه

تخيلك بتدور على عنوان في مدينة. رسالة الخطأ زي وصف بيقول: «مشيت من الميدان، دخلت شارع 5، بعدين شارع 12، ولقيت الباب مقفول».

آخر حاجة في الوصف هي اللي وقفتك: الباب. لكن الطريق اللي وصلك له مهم كمان. لو ركزت على الميدان بس، مش هتعرف الباب فين.

**فين التشبيه بيقف؟** الخطأ في البرمجة غالباً بيحصل في سطر واحد بس. الطريق هو اللي وصلك للسطر ده. لو الدالة اتندت من مكانين، لازم تعرف أنهي واحد.

## الرسمة

| السطر في الرسالة | معناه |
| --- | --- |
| `Traceback (most recent call last)` | العنوان، بداية قايمة النداءات |
| `File "app.py", line 8, in <module>` | مكان النداء، اسم الملف ورقم السطر |
| `total = price + quantity` | الكود اللي فيه المشكلة |
| `TypeError: unsupported operand...` | نوع الخطأ والسبب |

اقرا من تحت لفوق: نوع الخطأ الأول، بعدين الكود، بعدين السطر اللي ناداه.

## التتبع بالإيد

خلينا نمشي على مثال حقيقي.

```python
price = input("السعر: ")
quantity = 3
total = price + quantity
print(total)
```

لو المستخدم كتب `50`:

| الترتيب | الجزء | اللي بيقوله |
|---|---|---|
| 4 | `TypeError: can only concatenate str (not "int") to str` | بتحاول تجمع نص ورقم |
| 3 | `total = price + quantity` | السطر ده هو المشكلة |
| 2 | `line 3` | السطر رقم 3 |
| 1 | `app.py` | الملف |

الحل: `price = int(input("السعر: "))`.

**الأنواع الشائعة:**

| نوع الخطأ | معناه | أشهر سبب |
|---|---|---|
| `SyntaxError` | الكود نفسه مش مفهوم | قوس ناقص، نقطتين ناقصة |
| `NameError` | اسم مش معروف | كتبت اسم متغير غلط |
| `TypeError` | نوع غلط | نص + رقم |
| `ValueError` | قيمة غلط | `int("عشرين")` |
| `IndexError` | فهرس برة النطاق | القائمة فيها 3 وعنصر 5 |
| `KeyError` | مفتاح مش موجود | قاموس مالوش المفتاح ده |
| `IndentationError` | مسافات غلط | سطر مش داخل صح |
| `ZeroDivisionError` | قسمة على صفر | مش محتاج شرح |

{{< trace caption="تتبع: NameError خطوة بخطوة" >}}
```python
total = pric * 2
```

الرسالة اللي طلعت:

```text
NameError: name 'pric' is not defined
```

التحليل:

- النوع: NameError، يعني اسم مستخدم مش معرّف.
- الاسم: pric.
- السؤال: هل أنا عرّفت pric في أي مكان؟ لو عرّفت price، يبقى ده خطأ كتابة.
- الحل: غيّر pric لـ price.

وقت الحل: 5 ثواني. وقت التخمين: 20 دقيقة.
{{< /trace >}}

## المعنى العلمي

بايثون بيمشي على الكود سطر بسطر. لما بيوصل لسطر فيه مشكلة، بيرمي **Exception**، يعني إشارة خطأ. لو محدش استقبلها، البرنامج بيقف ويطبع الـ **Traceback**.

الـ Traceback هو قائمة النداءات (Call Stack) في لحظة الخطأ: كل دالة كانت شغالة، بترتيب من الأقدم للأحدث.

في محررات تانية الأخطاء بتبان بشكل مختلف، لكن المعلومة نفسها: نوع، مكان، سبب.

{{< warning title="خد بالك: رسالة الخطأ مش دايماً في المكان الصح" >}}
ساعات الخطأ بيظهر في سطر، والسبب في سطر قبله. أشهر حالة: قوس ناقص في سطر، والـ `SyntaxError` بيظهر في السطر اللي بعده.

القاعدة: لو رسالة `SyntaxError` مش واضحة، بص على السطر اللي قبلها كمان.
{{< /warning >}}

## كود

```python
def divide(a, b):
    return a / b

try:
    print(divide(10, 0))
except ZeroDivisionError as err:
    print("المشكلة:", err)
    print("مش ممكن نقسم على صفر")
```

الـ `try` بيقول «جرّب الكود ده». الـ `except` بيقول «لو حصل الخطأ ده بالذات، اعمل كذا». `as err` بيخليك تشوف نص الرسالة.

جرّب تشيل الـ `try` وتشغّل، هتشوف الـ Traceback الأصلي. الفرق بين الاتنين إنك بتتعلم تقرا الأول.

## التعقيد

معالجة الأخطاء بتضيف تكلفة صغيرة جداً في الحالة السليمة، لكن في بعض اللغات (زي Java) بتكلفة أعلى. في بايثون، `try` نفسها رخيصة، لكن رمي Exception غالي نسبياً. عشان كده ما تستخدمهاش في لوب بيتكرر مليون مرة.

## تمارين

**سهل:** خد أي كود من درس سابق، اكسر فيه حاجة عن قصد، وتوقع نوع الخطأ قبل ما تشغّل.

**متوسط:** اعمل دالة بتقسم، وخلّيها تتعامل مع القسمة على صفر وترجع رسالة بدل ما توقع.

**تحدي:** اكتب برنامج بياخد رقم من المستخدم، ولو المدخل مش رقم يفضل يسأل تاني لحد ما ياخد رقم صح.

{{< solution >}}

**سهل:** المطلوب إنك تتوقع نوع الخطأ قبل ما تشغل. جرب على كود من درس `first-program`:

```python
number = int(input("اكتب رقم: "))
print(number * number)
```

لو المستخدم كتب `عشرة` بدل `10`، الخطأ:

```text
ValueError: invalid literal for int() with base 10: 'عشرة'
```

التوقع الصح من اسم الخطأ نفسه: `ValueError` معناها "القيمة مش مقبولة"، و`invalid literal for int()` معناها "النص ده مش رقم صالح". مكان الخطأ في سطر `int(input(...))`، اللي هو أول سطر.

**متوسط:**

```python
def divide(a, b):
    if b == 0:
        return "مينفعش تقسم على صفر"
    return a / b


print(divide(10, 2))
print(divide(10, 0))
print(divide(0, 5))
```

الناتج `5.0` و`مينفعش تقسم على صفر` و`0.0`.

فيه أكتر من حل. ممكن تستخدم `try` بدل الشرط:

```python
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "مينفعش تقسم على صفر"
```

الاتنين شغالين. الفرق إن `try` بيمسك أي قسمة على صفر حتى لو حصلت جوه عملية أعمق، والشرط بيمسك الحالة اللي إنت عارفها بس. للقسمة الحالة بسيطة، فالشرط أوضح للقارئ.

**تحدي:**

```python
def read_number(prompt):
    while True:
        text = input(prompt).strip()
        try:
            return int(text)
        except ValueError:
            print("ده مش رقم صحيح، جرب تاني")


age = read_number("اكتب سنك: ")
print("سنك:", age)
```

الـ `while True` بيفضل يلف لحد ما `return` يتنفّذ، والـ `return` جوه `try` مش هيتنفّذ إلا لو التحويل نجح. أول ما ينجح، الدالة بترجع من جوه الحلقة وبتخرج خالص.

جربت المدخلات: مسافة فاضية `""` بترجع رسالة وتلف تاني، و`"12"` بترجع `12` وتخرج. لاحظ `.strip()` قبل التحويل، لأن `int(" 12 ")` بتشتغل فعلاً في بايثون (بتتجاهل الفراغات)، بس `" 12 "` كمثال عام أنضف تنظفها بنفسك.

تحذير: لو اختبرت بكود بياخد من `input` في ملف اتوماتيكي، الحلقة اللانهائية هتعلّق. اختبر بإدخال يدوي، أو استبدل `input` بقائمة ثابتة وقت التجربة.

{{< /solution >}}

## بنستخدمه فين في الشغل

- في السيرفرات، الأخطاء بتتسجل في ملف Log، وقراءتها مهارة يومية.
- في المراجعة، بتشوف خطأ في Log وتتبع من أين جاي.
- في التطوير، بتستخدم `try/except` عشان البرنامج مايوقعش بسبب مدخل غلط.

{{< bit state="confused" >}}
الناس بتخاف من الأحمر. الأحمر مش غضب، الأحمر رسالة. البرنامج بيقولك «أنا وقفت هنا، وده السبب». شكراً له، لأنه وفر عليك ساعات.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">من فين تبدأ تقرا رسالة الخطأ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b6q1" value="1"><span>من أول سطر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b6q1" value="2"><span>من آخر سطر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b6q1" value="3"><span>من النص</span></label>
</div>
<p class="quiz__explain">آخر سطر فيه نوع الخطأ والسبب، وهو أهم سطر.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`NameError` معناه إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b6q2" value="1"><span>اسم مستخدم مش معرّف</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b6q2" value="2"><span>قسمة على صفر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b6q2" value="3"><span>نوع غلط</span></label>
</div>
<p class="quiz__explain">غالباً خطأ كتابة في اسم متغير.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`int("أحمد")` بيرمي أنهي خطأ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b6q3" value="1"><span>TypeError</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b6q3" value="2"><span>NameError</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b6q3" value="3"><span>ValueError</span></label>
</div>
<p class="quiz__explain">النوع صح (نص)، لكن القيمة مش قابلة للتحويل.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`IndexError` بيحصل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b6q4" value="1"><span>لما تكتب اسم غلط</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b6q4" value="2"><span>لما تدخل فهرس برة حدود القائمة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b6q4" value="3"><span>لما تقسم على صفر</span></label>
</div>
<p class="quiz__explain">مثال: قائمة فيها 3 عناصر وتطلب العنصر رقم 5.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إيه فايدة `try` و`except`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b6q5" value="1"><span>بيمنعوا البرنامج من الوقوف عند خطأ متوقع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b6q5" value="2"><span>بيصلحوا الكود أوتوماتيك</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b6q5" value="3"><span>بيخبّوا الأخطاء</span></label>
</div>
<p class="quiz__explain">بيتعاملوا مع الخطأ، مش بيصلحوه ولا بيخفوه لو اتكتبوا صح.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مصحّح أخطاء" >}}
خد 5 برامج صغيرة فيها أخطاء متعمدة، واكتب لكل واحد: نوع الخطأ، السبب، والتصحيح. من غير ما تشغّل.

**معايير النجاح:**
- كل خطأ مكتوب نوعه الصح.
- التصحيح بيشتغل فعلاً لما تشغّله.
- مكتوب سبب المشكلة مش بس الحل.
- في ملف واحد منظم.

**تحدي إضافي:** اعمل برنامج بياخد كود من المستخدم ويحاول ينفذه، ويطبع نوع الخطأ بطريقة مفهومة لطالب.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `except Exception` و`except ValueError`؟

**الإجابة:** `ValueError` بيمسك نوع واحد بس. `Exception` بيمسك كل حاجة تقريباً، وده خطر لأنه بيغطي على أخطاء مش متوقعة زي `KeyError` أو `AttributeError`، والبرنامج بيكمل وهو في حالة غلط.

اللي بيفرّقك: تقول إن المسك الواسع بيصعّب التشخيص، وإن الصح تمسك النوع المتوقع فقط.
{{< /interview >}}

{{< summary >}}
- اقرا من آخر سطر لفوق.
- آخر سطر: نوع الخطأ. قبله: السطر والكود.
- كل نوع خطأ ليه معنى محدد، مش كله «مش شغال».
- `SyntaxError` ممكن يكون سببه السطر اللي قبله.
{{< /summary >}}

{{< again >}}
لو الرسالة لسه مش مفهومة، اقراها بصوت عالي وكأنها جملة. «cannot concatenate str and int» يعني «مش قادر ألزق نص ورقم». «name is not defined» يعني «الاسم ده مش موجود».

الرسالة بالإنجليزي، بس هي جملة بسيطة، مش مصطلح.
{{< /again >}}

{{< grandma >}}
البرنامج لما بيغلط بيقولك: «وقفت في المكان ده، والسبب كذا». هو مش بيزعق، هو بيشرح. اللي بيزعق هو إنت لما ماتقراش.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [مترجم رسائل الخطأ]({{< relref "/errors" >}}) — صفحة فيها أكتر من 30 خطأ شائع مع الرسالة والشرح وكود بيعمل الخطأ وكود بيصلحه، وبحث بالـ Traceback
