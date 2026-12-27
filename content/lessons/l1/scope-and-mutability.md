---
title: "Scope وتغيير القيم"
level: "L1"
weight: 6
date: 2026-12-27
tags: ["python"]
description: "ليه دالة بتغيّر قائمة برة، ومش بتغيّر رقم برة؟ الفرق بين إنك تغيّر القيمة وإنك تغيّر الاسم."
reviewed: false
---

{{< learn >}}
- يعني إيه Scope، وإمتى المتغير بيختفي.
- تفرّق بين `global` و`local` من غير ما تحفظ.
- تفهم الفرق بين التعديل في المكان (Mutation) وإعادة الربط (Rebinding).
- تعرف ليه القوائم بتتغير جوه الدوال والأرقام لأ.
{{< /learn >}}

{{< prereq >}}
درس الدوال. محتاج تكون كتبت دالة بتاخد وسيط وبترجع قيمة.
{{< /prereq >}}

## المشكلة

عندك دالة بتضيف عنصر لقائمة. ندتها، وبعدها بصيت على القائمة الأصلية، لقيتها اتغيرت. تمام.

بعدها كتبت دالة بتزوّد رقم واحد. ندتها، والرقم برة ماغيّرش. ليه؟

```python
def add_item(items):
    items.append("جديد")

def add_one(number):
    number = number + 1

my_list = ["قديم"]
my_number = 5

add_item(my_list)
add_one(my_number)

print(my_list)
print(my_number)
```

الأولى بقت `["قديم", "جديد"]`، والتانية لسه `5`. نفس الشكل، نتيجة مختلفة. ده مش تناقض، ده قاعدتين مختلفتين.

## محاولتك الأولى

أغلب الناس بتقول «بايثون بيمرر بالمرجع» أو «بيمرر بالقيمة»، وبعدها بتتلخبط أكتر.

التقسيمة دي مش مفيدة لأنها بتخليك تسأل سؤال غلط. السؤال الصح: **الاسم ده بيشاور على إيه؟** لو الدالة عندها اسم بيشاور على نفس الكائن، والتعديل بيحصل جوه الكائن، هتشوف التغيير. لو الدالة ربطت اسمها بكائن جديد، الأصل ماغيّرش.

## التشبيه

تخيل إن عندك ورقة فيها عنوان بيت. الاسم هو العنوان، والبيت هو الكائن.

لما تدي صاحبك نسخة من العنوان، هو يقدر يروح البيت ويغيّر الستائر. التغيير ده إنت هتشوفه لأنكم بتشاوروا على نفس البيت.

لكن لو صاحبك كتب عنوان بيت تاني على ورقته، هو بس اللي بقى بيروح مكان مختلف. بيتك زي ما هو.

**فين التشبيه بيقف؟** في الحقيقة مفيش «نسخة من العنوان» بالمعنى الحرفي؛ الاسمين بيشاوروا على نفس الكائن مباشرة. لكن النتيجة واحدة، وده اللي يهمك.

## الرسمة

```text
my_list  ---------> [ "قديم" ]
                        ^
items    ---------------+

items.append("جديد")  =>  التعديل حصل جوه الكائن، فالاتنين شايفينه


my_number ---------> 5
items/number ------> 5      (نفس الكائن مؤقتاً)

number = number + 1  =>  الاسم number بقى يشاور على 6
my_number لسه بيشاور على 5
```

## التتبع بالإيد

| السطر | الاسم | بيشاور على | ملاحظة |
|---|---|---|---|
| `x = 10` | x | 10 | |
| `def f(x)` | x (جوه) | 10 | اسم جديد في نطاق الدالة |
| `x = 20` جوه | x (جوه) | 20 | ربط جديد، مش تعديل |
| بعد الخروج | x (برة) | 10 | الاسم الداخلي اختفى |
| `def g(lst)` | lst | نفس القائمة | |
| `lst.append(1)` | lst | نفس القائمة | تعديل في المكان |

**القاعدة:** `=` بتربط اسم بكائن. `.append()` أو `.sort()` بتعدّل الكائن نفسه.

```python
def change_list(lst):
    lst.append(99)

def rebind_list(lst):
    lst = [99]

data = [1, 2]
change_list(data)
print(data)

data = [1, 2]
rebind_list(data)
print(data)
```

الأولى `[1, 2, 99]`، والتانية `[1, 2]`.

## المعنى العلمي

الـ **Scope** هو النطاق اللي الاسم فيه معروف. بايثون بيستخدم قاعدة اسمها **LEGB**: بيدوّر على الاسم بالترتيب:

1. **L**ocal: جوه الدالة الحالية.
2. **E**nclosing: الدالة اللي حاوية الدالة الحالية.
3. **G**lobal: مستوى الملف.
4. **B**uilt-in: الأسماء الجاهزة زي `print` و`len`.

أول مكان يلاقي فيه الاسم، بيستخدمه ويقف.

لو عايز تعدّل متغير عام جوه دالة، لازم تقول `global` صريح. من غيرها، `x = 5` جوه الدالة بيعمل متغير محلي جديد، والاسم العام مبيتغيرش.

القيم في بايثون نوعين:

- **Immutable**: `int`, `float`, `str`, `tuple`, `bool`, `None`. مينفعش تتغيّر، أي عملية بتعمل كائن جديد.
- **Mutable**: `list`, `dict`, `set`. بتتقدر تتغيّر من جوه.

{{< warning title="غلطة شائعة: global بتخرب التصميم" >}}
```python
count = 0

def increment():
    global count
    count = count + 1
```

ده شغال، بس بيخلّي الدالة بتعتمد على حالة برة، وصعب تختبرها وتستخدمها في مكانين.

الأفضل: خلّي الدالة تاخد القيمة وترجع الجديدة.

```python
def increment(value):
    return value + 1

count = increment(count)
```

لو لقيت نفسك بتستخدم `global` كتير، ده إشارة إن التصميم محتاج مراجعة.
{{< /warning >}}

## كود

```python
def add_score(scores, value):
    scores.append(value)
    return scores

def add_score_safe(scores, value):
    new_scores = scores.copy()
    new_scores.append(value)
    return new_scores

original = [10, 20]
add_score(original, 30)
print("بعد التعديل:", original)

copy = add_score_safe(original, 40)
print("الأصل:", original)
print("النسخة:", copy)
```

`copy()` بتعمل قائمة جديدة سطحية. `add_score` بتعدّل الأصل وترجعه، `add_score_safe` بتسيب الأصل وتشتغل على نسخة.

ملاحظة: `copy()` سطحية. لو القائمة فيها قوائم جوه، النسخة بتشاور على نفس القوائم الداخلية. للنسخة الكاملة استخدم `copy.deepcopy`.

{{< trace name="mutability" />}}

{{< trace name="aliasing" />}}

## التعقيد

`append` بيكلف **O(1)** في المتوسط (amortized)، لأن القائمة بتكبر بمضاعفة الحجم.

`copy` بيكلف **O(n)**، لأنها بتنسخ كل عنصر.

`x = x + 1` بيكلف **O(1)** للأرقام الصغيرة، لكن للنصوص بيكلف **O(n)** لأن كل جمع نص بيعمل كائن جديد بحجم النصين.

## تمارين

**سهل:** اكتب دالة بتاخد رقم وترجعه مضروب في 2، وأخرى بتاخد قائمة وتضيف فيها. شوف الفرق في الأثر الجانبي.

**متوسط:** اكتب دالة بترجع قائمة جديدة بدون تكرار العناصر، من غير ما تعدّل القائمة الأصلية.

**تحدي:** عندك دالة بتعدّل قاموس جوه قائمة قواميس. جرّب تعمل نسخة آمنة واستخدم `deepcopy`، واشرح الفرق.

{{< solution >}}

**سهل:**

```python
def doubled(number):
    number = number * 2
    return number


def add_item(items):
    items.append(99)
    return items


value = 5
print(doubled(value), value)

numbers = [1, 2]
print(add_item(numbers), numbers)
```

الناتج `10 5` بعدين `[1, 2, 99] [1, 2, 99]`.

الفرق: في `doubled`، `number = number * 2` بتعمل اسم جديد جوه الدالة. الرقم الأصلي برة الدالة مش بيتأثر، لأن الأرقام ثابتة (immutable) في بايثون.

في `add_item`، `items.append(99)` بتعدّل القائمة نفسها، مش بتعمل قائمة جديدة. عشان كده المتغير `numbers` برة الدالة بقى فيه 99، رغم إنك مش رجعت حاجة.

ده اسمه **Side Effect**. لو الدالة بترجع القائمة بشكل صريح، ده أنضف من إنها تعتمد على التعديل الجانبي، لأن القارئ بيعرف من السطر `return` إن فيه تغيير.

**متوسط:**

```python
def without_duplicates(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


original = [3, 1, 3, 2, 1]
cleaned = without_duplicates(original)

print(cleaned)
print(original)
```

الناتج `[3, 1, 2]` و`[3, 1, 3, 2, 1]`.

القائمة الأصلية زي ما هي، والتانية جديدة. ده لأن `result = []` بتعمل قائمة فاضية جديدة، والـ `append` بيضيف فيها بس.

لو كتبت `result = items` في الأول، الاتنين هيكونوا نفس الكائن، وأي `append` على `result` هيظهر في `items` كمان. ده الفرق بين النسخ والإشارة.

الترتيب محفوظ: `[3, 1, 2]` بنفس ترتيب أول ظهور لكل عنصر. لو عايز ترتيب مختلف، استخدم `sorted(set(items))` وده هيرتب أبجدياً بس مش هيحافظ على الترتيب الأصلي.

`set` بتخلي التحقق `O(1)` بدل `O(n)`. من غير `seen`، كنت هتكتب `if item not in result`، واللي بيلف على القائمة في كل مرة، فالدالة كلها تبقى `O(n²)`.

**تحدي:**

```python
import copy


def damage_all(team):
    for member in team:
        member["hp"] = member["hp"] - 10


original = [{"name": "أحمد", "hp": 100}, {"name": "سارة", "hp": 80}]

shallow = original.copy()
damage_all(shallow)
print("بعد النسخة السطحية:", original)

original = [{"name": "أحمد", "hp": 100}, {"name": "سارة", "hp": 80}]
deep = copy.deepcopy(original)
damage_all(deep)
print("بعد النسخة العميقة:", original)
```

الناتج:
```text
بعد النسخة السطحية: [{'name': 'أحمد', 'hp': 90}, {'name': 'سارة', 'hp': 70}]
بعد النسخة العميقة: [{'name': 'أحمد', 'hp': 100}, {'name': 'سارة', 'hp': 80}]
```

الفرق في التفصيلة الصغيرة: `copy()` على القائمة بتعمل قائمة جديدة، بس العناصر جواها (القواميس) هي **نفس الكائنات**. فالتعديل على قاموس جوه النسخة بيظهر في الأصل.

`deepcopy` بتعمل نسخة من كل حاجة جوه، فالقواميس جوه النسخة كائنات جديدة، والتعديل مش بيوصل للأصل.

متى تستخدم إيه: القائمة اللي جواها أرقام أو نصوص (أنواع ثابتة) بتكفيها `copy()`، وهي أسرع بكتير. القائمة اللي جواها قواميس أو قوايم تانية محتاجة `deepcopy` لو مش عايز أي أثر في الأصل.

`deepcopy` بطيئة وبتاخد ذاكرة، وهي بتفشل مع الكائنات اللي مش قابلة للنسخ (زي ملف مفتوح).

{{< /solution >}}

## بنستخدمه فين في الشغل

- الأخطاء اللي بتحصل من التعديل غير المقصود من أشهر أسباب الباجات الغريبة.
- في البرمجة المتوازية، تعديل نفس الكائن من مكانين = كارثة.
- في React وأي واجهة حديثة، القاعدة «ماتعدّلش الحالة، اعمل نسخة جديدة» جاية من نفس الفكرة.
- في مراجعة الكود، أول سؤال على دالة بيعدّل مدخلاتها: «ليه؟»

{{< bit state="thinking" >}}
سؤال يفرّقك في الانترفيو: ليه `tuple` موجود أصلاً لو `list` بيعمل كل حاجة؟ الجواب إن الـ tuple بيضمن الثبات، فبيبقى صالح كمفتاح في قاموس، وبيوضّح النية للقارئ.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">دالة عدّلت قائمة جوه، إيه اللي بيحصل للقائمة برة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sc1" value="1"><span>مابتتأثرش</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sc1" value="2"><span>بتتأثر لأنها نفس الكائن</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sc1" value="3"><span>بتتأثر بس لو استخدمت global</span></label>
</div>
<p class="quiz__explain">القوائم mutable، والتعديل بيحصل جوه نفس الكائن.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`x = x + 1` جوه دالة، بدون `global`. إيه اللي بيحصل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sc2" value="1"><span>بيعمل متغير محلي جديد، والعام زي ما هو</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sc2" value="2"><span>بيعدّل العام</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sc2" value="3"><span>بيرمي خطأ</span></label>
</div>
<p class="quiz__explain">التعيين جوه الدالة بيعمل اسم محلي.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">أنهي نوع من دول immutable؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sc3" value="1"><span>list</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sc3" value="2"><span>dict</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sc3" value="3"><span>tuple</span></label>
</div>
<p class="quiz__explain">tuple ثابت، عشان كده ينفع مفتاح في قاموس.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">ترتيب البحث عن الاسم في بايثون؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sc4" value="1"><span>Global ثم Local</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sc4" value="2"><span>Local ثم Enclosing ثم Global ثم Built-in</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sc4" value="3"><span>Built-in الأول دايماً</span></label>
</div>
<p class="quiz__explain">قاعدة LEGB.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`copy()` على قائمة فيها قوائم جوه، بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sc5" value="1"><span>نسخة سطحية، القوائم الداخلية مشتركة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sc5" value="2"><span>نسخة عميقة كاملة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sc5" value="3"><span>بترجع نفس القائمة</span></label>
</div>
<p class="quiz__explain">للنسخة الكاملة استخدم deepcopy.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: دوال بأثر جانبي" >}}
اكتب 4 دوال: واحدة تعدّل قائمتها، وواحدة ترجع نسخة، وواحدة بتستخدم `global`، وواحدة بتستخدم متغير محلي بنفس الاسم.

**معايير النجاح:**
- كل دالة موثّق جنبها: بتعدّل ولا بترجع نسخة.
- في برنامج تجربة بيطبع النتيجة قبل وبعد كل دالة.
- مكتوب تعليق نصي (خارج الكود) بيشرح أي واحدة أنضف وليه.
- البرنامج بيشتغل من غير أي خطأ.

**تحدي إضافي:** اعمل دالة بتاخد قائمة وتعمل لها `deepcopy` ثم تعدّل النسخة، وأثبت إن الأصل ماغيّرش.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** بايثون بيمرر الوسائط بالقيمة ولا بالمرجع؟

**الإجابة اللي بتفرّق:** الاتنين مش دقيقين. بايثون بيمرر **مرجع الكائن بقيمة**، يعني الاسم الجديد بيشاور على نفس الكائن، لكنه مش نفس الاسم.

النتيجة: التعديل في كائن mutable بيظهر برة، وإعادة الربط مابتظهرش. اللي بيفرّقك إنك تذكر المثالين وتوضّح الفرق بينهم بدل ما تختار إجابة جاهزة.
{{< /interview >}}

{{< summary >}}
- الاسم بيشاور على كائن، مش بيحمل قيمة.
- `=` إعادة ربط. `.append()` تعديل في المكان.
- mutable: قائمة، قاموس، مجموعة. immutable: رقم، نص، tuple.
- `global` شغالة بس بتخرب التصميم، الأفضل ترجع قيمة.
{{< /summary >}}

{{< again >}}
خدها بمثال تاني: عندك ورقة فيها رقم تليفون صاحبك. لو غيّرت الرقم على ورقتك، ورقة صاحبك زي ما هي. ده `rebind`.

لكن لو الرقم مخزّن في دفتر مشترك وإنت شطبت وكتبت رقم جديد في نفس الدفتر، صاحبك هيلاقي التغيير. ده `mutation`.

القوائم دفتر مشترك. الأرقام أوراق شخصية.
{{< /again >}}

{{< grandma >}}
المتغير زي اسم الشقة اللي بنقول عليه بالشباك. لو خليت نفس اسم الشقة على شقة تانية، إنت بس اللي بقيت بتشاور على تانية. اللي ساكن في الأولى مبيتحركش.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
