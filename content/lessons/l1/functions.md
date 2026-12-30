---
title: "الدوال: لمّ الكود في حتة"
level: "L1"
weight: 5
date: 2026-12-30
tags: ["python"]
description: "الدالة مش رفاهية، هي اللي بتخلي البرنامج بيتقرا. وهنا بتتعلم تكتبها صح وتختار اسمائها."
reviewed: false
---

{{< learn >}}
- تعرّف دالة وتستخدمها.
- تفرّق بين المدخلات والمخرجات.
- تفهم القيم الافتراضية والوسائط المسماة.
- تعرف إمتى تعمل دالة وإمتى لأ.
{{< /learn >}}

{{< prereq >}}
درس اللفّات.
{{< /prereq >}}

## المشكلة

عندك برنامج بيحسب مساحة مستطيل في 5 أماكن مختلفة. كل مرة بتبص على الكود، بتلاقي نفس السطور متكررة.

لو اكتشفت إنك نسيت تضرب في 2، هتصلح 5 أماكن. وهتنسى واحد منهم.

## محاولتك الأولى

بتعمل «نسخ ولزق». ده بيشتغل، بس كل نسخة بتعيش لوحدها. لو صلحت واحدة، الباقي بيبقى قديم.

الدالة هي الحل: مكان واحد للحقيقة.

## التشبيه

الدالة زي وصفة في كتاب. مش هتكتب الوصفة كل مرة، هتقول «اعمل الوصفة رقم 3».

وكمان: لو الوصفة اتصلحت، كل اللي بيستخدمها بيستفيد من غير ما حد يعرف.

**فين التشبيه بيقف؟** الوصفة ثابتة. الدالة ممكن تاخد مدخلات وتطلع نتائج مختلفة. أكتر زي «اعمل الوصفة دي للعدد ده من الناس».

## الرسمة

```
def name(inputs):
    ...عمل...
    return output

name(5)  →  output
```

## التتبع بالإيد

```python
def area(width, height):
    return width * height

print(area(3, 4))
print(area(height=4, width=3))
```

| النداء | width | height | الناتج |
|---|---|---|---|
| `area(3, 4)` | 3 | 4 | 12 |
| `area(height=4, width=3)` | 3 | 4 | 12 |

الاتنين نفس النتيجة، بس التاني بيوضح إنهي قيمة لإيه. ده مفيد لما الدالة ليها وسائط كتير.

**القيم الافتراضية:**

```python
def greet(name, greeting="أهلاً"):
    return greeting + " " + name

print(greet("أحمد"))
print(greet("أحمد", "صباح الخير"))
```

| النداء | greeting | الناتج |
|---|---|---|
| `greet("أحمد")` | "أهلاً" | "أهلاً أحمد" |
| `greet("أحمد", "صباح الخير")` | "صباح الخير" | "صباح الخير أحمد" |

## المعنى العلمي

الدالة في بايثون **كائن**. يعني ممكن تخزنها في متغير وتتمرر كوسيط.

```python
def double(x):
    return x * 2

operation = double
print(operation(5))
```

ده أساس كل حاجة في بايثون تقريباً: الـ callbacks، والـ decorators، والـ higher-order functions.

`return` بترجع قيمة وتخرج من الدالة فوراً. لو الدالة مفيش فيها `return`، بترجع `None`.

```python
def no_return(x):
    result = x * 2

print(no_return(5))
```

بيطبع `None`. السطر `result = x * 2` اتنفذ، بس القيمة اتمسحت مع خروج الدالة.

{{< warning title="غلطة شائعة: وسيط افتراضي قابل للتغيير" >}}
```python
def add_item(item, items=[]):
    items.append(item)
    return items
```

لو ندت `add_item(1)`، وبعدها `add_item(2)`، الناتج:

- الأول: `[1]`
- التاني: `[1, 2]`

الوسيط الافتراضي بيتولد **مرة واحدة** وقت تعريف الدالة، ومش بيتولد من جديد مع كل نداء. القائمة بتفضل نفسها.

الحل:
```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

ده من أشهر الأخطاء في بايثون، وبيخرب في السيرفرات.
{{< /warning >}}

## كود

```python
def area(width, height):
    if width <= 0 or height <= 0:
        raise ValueError("الأبعاد لازم تكون موجبة")
    return width * height

def show_rect(width, height):
    result = area(width, height)
    print(f"المستطيل {width}x{height} مساحته {result}")
    return result

show_rect(3, 4)
show_rect(5, 2)
```

`raise` بترمي خطأ بوضوح. ده أحسن من إن الدالة ترجع `-1` وتسيب المستخدم يخمّن.

`f"..."` هي f-string، بتسمح بكتابة متغيرات جوه النص بأقواس معقوفة.

{{< playground title="جرّب الدالة بنفسك" >}}
def area(width, height):
    if width <= 0 or height <= 0:
        raise ValueError("الأبعاد لازم تكون موجبة")
    return width * height

print(area(3, 4))
print(area(5, 2))
{{< /playground >}}

{{< trace name="functions" />}}

## التعقيد

استدعاء الدالة نفسه بيكلف وقت بسيط جداً (microseconds). لكنه مش مجاني.

لو عندك دالة بتتنادى مليون مرة في لفة، هتحس بالفرق. لكن في 99% من الحالات، الوضوح أهم من الأداء.

القاعدة: **اقسم الدالة لو هي بقت طويلة أو بتعمل أكتر من حاجة.**

{{< parsons name="l1-functions-area" />}}

{{< parsons name="l1-functions-celsius" />}}

## تمارين

**سهل:** اكتب دالة بترجع أكبر رقم من رقمين.

**متوسط:** اكتب دالة بتحسب متوسط قائمة أرقام، وبترجع 0 لو القائمة فاضية.

**تحدي:** اكتب دالة بتحقق لو نص هو Palindrome (يتقرا من الاتنين زي بعض).

{{< solution >}}

**سهل:**

```python
def bigger(a, b):
    return a if a >= b else b


print(bigger(3, 7))
print(bigger(7, 3))
print(bigger(5, 5))
```

الناتج `7` و`7` و`5`. استخدمت `>=` مش `>` عشان حالة التعادل ترجع نفس القيمة، ومش مهم أي واحد فيهم هيترجع لأنهم متساويين.

ممكن كمان `return max(a, b)`، وده أقصر. الـ `max` المدمجة بتشتغل على أي نوع بيتقارن، فبتفيدك بعدين مع التواريخ والنصوص برضه.

**متوسط:**

```python
def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


print(average([1, 2, 3]))
print(average([]))
print(average([10]))
```

الناتج `2.0` و`0` و`10.0`.

الفرق بين `0` و`0.0` هنا مقصود: القائمة الفاضية بترجع `0` صحيح، والمتوسط بترجع float. لو عايز نوع واحد دايماً، اكتب `return 0.0`.

أهم سطر هو `if not numbers`. من غيره، `len([])` بتساوي صفر، والقسمة عليه بترمي `ZeroDivisionError`. الحالة الفاضية دي أكتر حالة بتوقع كود المتوسطات في الإنتاج، لأنها بتحصل لما الفلتر بتاعك مالقاش نتايج.

`not numbers` بتشتغل مع القائمة الفاضية لأن القايمة الفاضية بتتحول لـ `False`. لو عايز تكون صريح أكتر، `if len(numbers) == 0` بتعمل نفس الشغل.

**تحدي:**

```python
def is_palindrome(text):
    cleaned = [char.lower() for char in text if char.isalnum()]
    return cleaned == cleaned[::-1]


print(is_palindrome("A man a plan a canal Panama"))
print(is_palindrome("hello"))
print(is_palindrome("racecar"))
```

الناتج `True` و`False` و`True`.

الحيلة إنك تنضف النص الأول: تشيل المسافات وعلامات الترقيم، وتوحّد حالة الحروف. `isalnum()` بترجع `True` للحروف والأرقام بس، فبتحذف علامات الترقيم والمسافات مع بعض.

العربي بيتأثر بالحالة؟ لأ، `lower()` مالهاش تأثير على الحروف العربية، فالنص العربي بيعدي زي ما هو. لكن في تفصيل: الحروف اللي ليها شكلين زي "أ" و"ا" مش متساوية، و`isalnum()` بتعتبر التشكيل علامات ترقيم في بعض الحالات. لو بتعمل Palindrome عربي جدّي، هتحتاج خطوة تطبيع (normalization) زيادة.

فيه أكتر من حل. ممكن تعملها على النص مباشرة بمؤشرين من الأول والآخر، من غير قائمة وسيطة، وده بيوفر ذاكرة بس الكود بيطول شوية.

{{< /solution >}}

## بنستخدمه فين في الشغل

- كل API بيرجع بيانات هو دالة في الأساس.
- الاختبارات بتختبر دوال منفردة.
- إعادة الاستخدام: الوظيفة اللي بتتكرر في 3 أماكن لازم تبقى دالة.
- التنظيم: الكود المقروء بيقسم على دوال بأسماء واضحة.

{{< bit state="normal" >}}
قاعدة عملية: لو لقيت نفسك بكتب نفس الـ 3 سطور مرتين، اعملهم دالة. لو مرة واحدة، سيبه. متعمّلش دالة لكل سطر، الوضوح بيقل.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">دالة مفيش فيها `return` بترجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c5q1" value="1"><span>0</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c5q1" value="2"><span>None</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c5q1" value="3"><span>خطأ</span></label>
</div>
<p class="quiz__explain">None هي القيمة الافتراضية.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إيه مشكلة `def f(x, items=[])`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c5q2" value="1"><span>القائمة بتفضل نفسها بين النداءات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c5q2" value="2"><span>مفيش مشكلة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c5q2" value="3"><span>بتاخد ذاكرة أكتر</span></label>
</div>
<p class="quiz__explain">القيم الافتراضية بتتقيّم مرة واحدة وقت التعريف.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`return` بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c5q3" value="1"><span>بتطبع القيمة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c5q3" value="2"><span>بتوقف البرنامج</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c5q3" value="3"><span>بترجع القيمة وتخرج من الدالة</span></label>
</div>
<p class="quiz__explain">اللي بعد return مش بيتنفذ.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">الدالة في بايثون ممكن تتخزن في متغير؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c5q4" value="1"><span>لأ</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c5q4" value="2"><span>أيوه، الدالة كائن</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c5q4" value="3"><span>بس لو مالهاش وسائط</span></label>
</div>
<p class="quiz__explain">ده أساس الـ callbacks والـ decorators.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إمتى تعمل دالة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c5q5" value="1"><span>لما الكود بيتكرر أو بيطول</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c5q5" value="2"><span>لكل سطر كود</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c5q5" value="3"><span>لما تحتاج تسرّع البرنامج</span></label>
</div>
<p class="quiz__explain">التقسيم للوضوح والتكرار، مش للأداء.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مكتبة حسابات" >}}
اعمل ملف فيه 5 دوال حسابية: مساحة مستطيل، مساحة دايرة، متوسط، أكبر، تحقق من أولية.

**معايير النجاح:**
- كل دالة ليها اسم واضح.
- كل دالة بترفض المدخلات الغلط برسالة.
- في دالة `main` بتستخدم الباقي.
- كل دالة مكتوب جنبها في الـ docstring إيه اللي بتعمله.

**تحدي إضافي:** ضيف اختبارات بسيطة لكل دالة بـ `assert`.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `return` و`print`؟

**الإجابة:** `print` بتطبع على الشاشة وبترجع `None`. `return` بترجع قيمة للمكان اللي ندى الدالة.

اللي بيفرّقك: إنك تقول إن دالة بتطبع بس مش ممكن تستخدمها في حساب، لأن مفيش قيمة ترجع.
{{< /interview >}}

{{< summary >}}
- الدالة = اسم + مدخلات + عمل + مخرج.
- `return` بترجع وتخرج. من غيرها بترجع `None`.
- القيم الافتراضية بتتقيّم مرة واحدة، فما تحطش فيها قوائم.
- الدالة كائن، ممكن تتخزن وتتمرر.
{{< /summary >}}

{{< again >}}
فكر في الدالة كأنها زر في المصعد. الزر ليه اسم واضح (الدور الخامس)، وبيعمل حاجة واحدة. لو عايز تروح الدور الخامس، بتدوس الزر. مش بتفكر في الموتور والحبال.

لو الموتور اتصلح، كل الأزرار استفادت، وإنت مش عارف.
{{< /again >}}

{{< grandma >}}
الدالة زي الوصفة: عندك وصفة كيكة. لو عايز كيكة تانية، بتقرا نفس الوصفة تاني، مش بتكتبها من جديد.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [CS50 — Harvard](https://cs50.harvard.edu/x/) — مقدمة البرمجة والخوارزميات
