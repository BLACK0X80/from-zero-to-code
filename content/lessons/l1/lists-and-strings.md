---
title: "القوائم والنصوص"
level: "L1"
weight: 7
date: 2026-12-30
tags: ["python"]
description: "أكتر حاجتين هتستخدمهم في حياتك: قائمة بتمسك حاجات كتير، ونص بتمسك حروف. الاتنين بيتقروا بنفس الطريقة تقريباً."
reviewed: false
---

{{< learn >}}
- تعمل قائمة وتضيف وتحذف وتعدّل.
- تقطّع النص (Slicing) بأمان.
- تفهم إن النص والقائمة كلهم تسلسل (Sequence).
- تتجنب أشهر غلطة في التعديل وإنت بتلف على قائمة.
{{< /learn >}}

{{< prereq >}}
درس Scope وتغيير القيم.
{{< /prereq >}}

## المشكلة

عندك 50 طالب، وعايز تطبع أسماءهم. مش منطقي تعمل 50 متغير `student1` لحد `student50`.

وعايز تسأل: مين أول 3؟ مين آخر واحد؟ مين اللي اسمه بيبدأ بحرف معين؟

كل الأسئلة دي محتاجة حاجة واحدة: مجموعة مرتبة، وإمكانية الوصول لأي عنصر فيها بسرعة.

## محاولتك الأولى

بتستخدم نص لكل حاجة. بتحط الأسماء في سطر مفصول بفواصل، وبعدها بتعمل `split`.

ده بيشتغل، بس بمجرد ما تحتاج تعدّل اسم واحد، أو تضيف رابع، أو ترتّب، هتحتاج تعمل عمليات نصية معقدة. القائمة معمولة للحاجات دي بالظبط.

## التشبيه

القائمة زي صف كراسي مرقّم. الكرسي رقم 0، و1، و2. لو عايز حد معين، بتروح على كرسيه على طول، مش بتعدي على كل الكراسي.

النص زي صف حروف ملزوقة في سلسلة. تقدر تقرا حرف معين، بس مش تقدر تحط حرف في النص، لأن السلسلة ليها حجم ثابت.

**فين التشبيه بيقف؟** القائمة في بايثون بتكبر لوحدها لما تضيف، فمش لازم تحدد الحجم من الأول. النص ثابت فعلاً، وأي «تعديل» عليه بيعمل نص جديد.

## الرسمة

```text
فهرس:    0     1     2     3     4
قائمة: ["أحمد","سارة","علي","منى","خالد"]
سالب:    -5    -4    -3    -2    -1

[:2]  => ["أحمد","سارة"]
[2:]  => ["علي","منى","خالد"]
[1:4] => ["سارة","علي","منى"]
[-2:] => ["منى","خالد"]
```

## التتبع بالإيد

```python
names = ["أحمد", "سارة", "علي"]
names.append("منى")
names.insert(1, "خالد")
names.remove("علي")
print(names)
```

| الخطوة | القائمة |
|---|---|
| البداية | ["أحمد", "سارة", "علي"] |
| append | ["أحمد", "سارة", "علي", "منى"] |
| insert(1) | ["أحمد", "خالد", "سارة", "علي", "منى"] |
| remove | ["أحمد", "خالد", "سارة", "منى"] |

لاحظ إن `insert(1)` حطت العنصر في المكان 1 وزحزحت الباقي. و`remove` بتحذف أول عنصر مطابق.

**دوال شائعة:**

| الدالة | بتعمل إيه | تعقيدها |
|---|---|---|
| `append(x)` | تضيف في الآخر | O(1) |
| `insert(i, x)` | تضيف في مكان | O(n) |
| `pop()` | تشيل آخر عنصر | O(1) |
| `pop(0)` | تشيل أول عنصر | O(n) |
| `x in list` | بتدوّر على قيمة | O(n) |
| `sort()` | ترتّب في المكان | O(n log n) |

`pop(0)` بطيئة لأن كل العناصر لازم تتزحزح مكان واحد. لو محتاج تحذف من الأول كتير، استخدم `collections.deque`.

## المعنى العلمي

النص والقائمة والتوبل كلهم **Sequence**: مجموعة مرتبة ليها فهرس، وتقدر تقطّعها، وتلف عليها.

```python
text = "سلام"
print(text[0])
print(text[-1])
print(text[1:3])
print(len(text))
print("لا" in text)
```

كل اللي فوق شغال على القائمة كمان بنفس الشكل. الفرق إن القائمة mutable والنص لأ.

```python
s = "سلام"
s[0] = "ك"
```

ده بيرمي `TypeError`، لأن النص immutable. لو عايز تغيّر حرف، اعمل نص جديد:

```python
s = "ك" + s[1:]
```

{{< warning title="غلطة شائعة: التعديل وإنت بتلف" >}}
```python
numbers = [1, 2, 3, 4, 5]
for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)
```

ده مش هيمسح كل الأرقام الزوجية. لما بتحذف عنصر، القائمة بتتزحزح، وفهرس اللفة بيتخطى عنصر.

الحل:
```python
numbers = [n for n in numbers if n % 2 != 0]
```

القاعدة: **ماتعدّلش قائمة وإنت بتلف عليها**. اعمل قائمة جديدة.
{{< /warning >}}

## كود

```python
names = ["أحمد", "سارة", "علي", "منى"]

print("العدد:", len(names))
print("الأول:", names[0])
print("الأخير:", names[-1])
print("أول اتنين:", names[:2])

names.append("خالد")
names.sort()
print("بعد الترتيب:", names)

upper_names = [n.upper() for n in names]
long_names = [n for n in names if len(n) > 3]
print("طويلة:", long_names)

joined = "، ".join(names)
print(joined)

text = "  سلام يا عالم  "
print(text.strip())
print(text.split())
print(text.replace("عالم", "دنيا"))
```

`sort()` بترتّب حسب ترتيب الحروف في Unicode، وده مش دايماً منطقي للعربي. للترتيب الأبجدي العربي محتاج مكتبة زي `pyarabic`.

{{< playground title="جرّب القايمة بنفسك" >}}
items = [3, 8, 1, 9, 4]
items.append(7)
print(items)
print(sorted(items))
print(items[0], items[-1])
print(len(items))
{{< /playground >}}

{{< trace name="lists" />}}

## التعقيد

| العملية | التعقيد |
|---|---|
| وصول بفهرس | O(1) |
| بحث `in` | O(n) |
| إضافة في الآخر | O(1) |
| إضافة في الأول | O(n) |
| تقطيع `[a:b]` | O(b-a) |
| نص + نص | O(n+m) |

الفرق بين O(1) وO(n) هو الفرق بين برنامج بيرد في لحظة وبرنامج بيعلّق على 100 ألف عنصر.

{{< parsons name="l1-lists-total" />}}

{{< parsons name="l1-lists-palindrome" />}}

{{< parsons name="l1-lists-double" />}}

## تمارين

**سهل:** اعمل قائمة بـ 5 أرقام، واطبع المجموع والمتوسط.

**متوسط:** خد نص طويل، واطبع عدد الكلمات، وأطول كلمة، وأكتر حرف متكرر.

**تحدي:** اقرا قائمة أسماء، وشيل التكرار، ورتّبها، واطبع كل اسم مع عدد حروفه.

{{< solution >}}

**سهل:**

```python
numbers = [10, 25, 7, 42, 18]

total = sum(numbers)
print("المجموع:", total)
print("المتوسط:", total / len(numbers))
```

الناتج `102` و`20.4`.

استخدمت `len(numbers)` بدل رقم ثابت `5`. لو غيّرت القائمة بعدين، الحساب بيفضل صح من غير ما تلمس سطر المتوسط.

**متوسط:**

```python
from collections import Counter

text = "البرمجة بتعلمك الصبر والتفكير المنطقي والصبر مفتاح النجاح"
words = text.split()

print("عدد الكلمات:", len(words))
print("أطول كلمة:", max(words, key=len), len(max(words, key=len)))

letters = [char for char in text if not char.isspace()]
print("أكتر حرف:", Counter(letters).most_common(3))
```

الناتج:
```text
عدد الكلمات: 8
أطول كلمة: والتفكير 8
أكتر حرف: [('ا', 8), ('ل', 7), ('ب', 4)]
```

`max(words, key=len)` معناها "هات أطول عنصر حسب طوله"، مش "هات الأكبر أبجدياً". من غير `key`، `max` هتقارن النصوص حرف حرف وهترجع "و..." مش الأطول.

بيتساوى "الصبر" و"والتفكير"? لأ، "والتفكير" أطول. لو كلمتين بنفس الطول، `max` هترجع أول واحدة بترتيب القائمة.

حروف زي "ا" و"ل" بتطلع أعلى لأنها حروف جر وشائعة في العربي. لو عايز إحصائية مفيدة، شيل التشكيل وعلامات الترقيم الأول.

**تحدي:**

```python
names = ["سارة", "أحمد", "سارة", "ليلى", "أحمد", "محمد"]

unique_names = sorted(set(names))

for name in unique_names:
    print(name, len(name))
```

الناتج:
```text
أحمد 4
سارة 4
محمد 4
ليلى 4
```

`set(names)` بتشيل التكرار، و`sorted()` بترتب أبجدياً. كل الأسماء هنا طلعت 4 حروف بالصدفة، فجرب بأسماء مختلفة الطول تشوف الرقم بيتغير.

خد بالك: `set` مش بتحافظ على الترتيب، فلو الترتيب مهم لازم `sorted` أو `dict.fromkeys` (اللي بيحافظ على ترتيب الإدخال):

```python
unique_names = list(dict.fromkeys(names))
```

ده بيدي أسماء من غير تكرار وبنفس ترتيب ظهورها في الأصل، من غير ترتيب أبجدي.

`len(name)` بتعدّ الحروف مش البايتات. "أحمد" 4 حروف، بس في UTF-8 هي 8 بايت (كل حرف عربي بايتين).

{{< /solution >}}

## بنستخدمه فين في الشغل

- كل API بيرجع قوائم (JSON array).
- معالجة النصوص أساس أي بحث أو تحليل.
- القوائم هي الهيكل الأساسي في أي خوارزمية.
- السلايسينج بيتستخدم في تحليل البيانات وقراية الملفات المقطّعة.

{{< bit state="normal" >}}
حاجة صغيرة بتفرق كتير: `sort()` بتعدّل القائمة نفسها وبترجع `None`. `sorted()` بترجع قائمة جديدة. لو كتبت `x = x.sort()` هتلاقي `x` بقيت `None`. ده أشهر خطأ في الموضوع ده.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`[1,2,3,4,5][1:3]` بيدي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ls1" value="1"><span>[1,2,3]</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ls1" value="2"><span>[2,3]</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ls1" value="3"><span>[2,3,4]</span></label>
</div>
<p class="quiz__explain">البداية داخلة والنهاية مش داخلة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`pop(0)` ليه أبطأ من `pop()`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ls2" value="1"><span>لازم تزحزح كل العناصر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ls2" value="2"><span>لأنها بتدوّر على العنصر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ls2" value="3"><span>مفيش فرق</span></label>
</div>
<p class="quiz__explain">الحذف من الأول بيكلف O(n) بسبب الإزاحة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`x.sort()` بترجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ls3" value="1"><span>قائمة جديدة مرتبة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ls3" value="2"><span>True</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ls3" value="3"><span>None</span></label>
</div>
<p class="quiz__explain">بتعدّل في المكان وبترجع None. استخدم sorted لو عايز قائمة جديدة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">ليه ماتعدّلش قائمة وإنت بتلف عليها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ls4" value="1"><span>بايثون بيرفض</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ls4" value="2"><span>الفهارس بتتزحزح فبتتخطى عناصر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ls4" value="3"><span>بيبقى أبطأ بس</span></label>
</div>
<p class="quiz__explain">التعديل بيغيّر الطول أثناء اللفة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`"سلام"[0] = "ك"` هيدي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ls5" value="1"><span>TypeError لأن النص immutable</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ls5" value="2"><span>"كلام"</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ls5" value="3"><span>IndexError</span></label>
</div>
<p class="quiz__explain">النص مينفعش يتعدّل، لازم نص جديد.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: تحليل نص" >}}
اعمل برنامج بياخد فقرة نصية ويطبع تقرير عنها.

**معايير النجاح:**
- عدد الكلمات، وعدد الحروف، وعدد الحروف بدون مسافات.
- أطول كلمة وأقصر كلمة.
- أول 5 كلمات وآخر 5 كلمات.
- الكلمات المتكررة أكتر من مرة.

**تحدي إضافي:** خليه يشيل علامات الترقيم قبل العدّ، ويطبع النص بعد التنظيف.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين القائمة والتوبل؟

**الإجابة:** القائمة mutable والتوبل immutable. التوبل أخف في الذاكرة وأسرع شوية، وينفع مفتاح في قاموس لو كل عناصره immutable.

اللي بيفرّقك: إنك تقول إن التوبل مش «قائمة مقفولة»، هو بيتعبّر عن بنية ثابتة زي إحداثيات نقطة أو صف في جدول.
{{< /interview >}}

{{< summary >}}
- القائمة والنص تسلسل: فهرس، سالب، تقطيع.
- القائمة mutable، النص immutable.
- `append` سريعة، `insert(0)` و`pop(0)` بطيئين.
- ماتعدّلش قائمة وإنت بتلف عليها.
{{< /summary >}}

{{< again >}}
تخيل إن القائمة عربية سوبر ماركت، والنص شريط ملزوق. في العربية بتحط وتشيل، والشريط بتقصه وتلزق نسخة جديدة.

الاتنين بتقدر تقرا منهم أي حاجة بسرعة لو عارف مكانها، بس التعديل مختلف.
{{< /again >}}

{{< grandma >}}
القائمة زي قايمة مشتريات. بتزيد فيها وتمسح منها. النص زي كلمة مكتوبة بقلم على ورق، لو عايز تغيّر حرف لازم تشطب وتكتب من جديد.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
