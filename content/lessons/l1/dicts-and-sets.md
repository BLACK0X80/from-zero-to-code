---
title: "القواميس والمجموعات"
level: "L1"
weight: 8
date: 2026-12-30
tags: ["python"]
description: "القاموس بيجاوب على سؤال بمفتاح، والمجموعة بتمنع التكرار. الاتنين سرعتهم في الحالة المتوسطة أسرع من القائمة بكتير."
reviewed: false
---

{{< learn >}}
- تعمل قاموس وتستخدمه كمخزن مفتاح-قيمة.
- تفرّق بين `KeyError` و`get`.
- تستخدم `set` لشيل التكرار والعضوية السريعة.
- تفهم ليه القاموس سريع، وإمتى بيبطأ.
{{< /learn >}}

{{< prereq >}}
درس القوائم والنصوص.
{{< /prereq >}}

## المشكلة

عندك 10 آلاف طالب، وعايز تجيب درجة طالب باسمه. لو خزّنتهم في قائمة، كل بحث هيمشي على 10 آلاف عنصر في المتوسط 5 آلاف. لو بتعمل ده لكل طالب في تقرير، ده 50 مليون مقارنة.

نفس المشكلة في شيل التكرار: عندك 100 ألف رقم وعايز تعرف المكرر. لو عملت ده بقائمة، ده O(n²).

## محاولتك الأولى

بتعمل قائمتين متوازيين: واحدة للأسماء وواحدة للدرجات، وبتدوّر على الفهرس.

ده بيشتغل، بس فيه مشكلتين: بطيء، وسهل يتكسر لو حذفت عنصر من واحدة ونسيت التانية.

## التشبيه

القاموس زي دفتر تليفونات. مش بتعدّ الصفحات لحد ما تلاقي الاسم، بتروح على الحرف على طول.

المجموعة زي شنطة مفاتيح. لو المفتاح موجود، بتعرف على طول. ومفيش مفتاح مكرر في الشنطة، لو حطيته مرتين هو نفسه.

**فين التشبيه بيقف؟** دفتر التليفونات مرتب أبجدياً، فالبحث فيه O(log n). القاموس في بايثون بيستخدم Hash، فالبحث فيه O(1) في المتوسط. أسرع من الدفتر.

## الرسمة

```text
grades = {"أحمد": 90, "سارة": 85, "علي": 70}

المفتاح  -->  Hash  -->  المكان في الذاكرة
"أحمد"   -->  8472  -->  خانة 3
"سارة"   -->  1190  -->  خانة 7
```

لو مفتاحين طلع لهم نفس المكان، ده اسمه **Collision**، والقاموس بيتعامل معاه بقائمة صغيرة جوه الخانة.

## التتبع بالإيد

```python
grades = {}
grades["أحمد"] = 90
grades["سارة"] = 85
grades["أحمد"] = 95
print(grades)
print(grades["أحمد"])
print(grades.get("علي", 0))
```

| الخطوة | المحتوى |
|---|---|
| البداية | {} |
| إضافة أحمد | {"أحمد": 90} |
| إضافة سارة | {"أحمد": 90, "سارة": 85} |
| تعديل أحمد | {"أحمد": 95, "سارة": 85} |
| `grades["علي"]` | KeyError |
| `grades.get("علي", 0)` | 0 |

المفتاح المكرر بيستبدل القيمة، مش بيضيف عنصر جديد. ده الفرق الجوهري بين القاموس والقائمة.

**العمليات الأساسية:**

| العملية | بتعمل إيه |
|---|---|
| `d[key]` | ترجع القيمة، أو `KeyError` |
| `d.get(key, default)` | ترجع القيمة أو الافتراضي |
| `key in d` | تشيك على المفتاح، O(1) |
| `d.keys()` | كل المفاتيح |
| `d.values()` | كل القيم |
| `d.items()` | أزواج (مفتاح، قيمة) |
| `d.pop(key)` | تشيل وترجع |

**المجموعات:**

```python
a = {1, 2, 3}
b = {3, 4}
print(a | b)
print(a & b)
print(a - b)
```

| العملية | النتيجة |
|---|---|
| `a \| b` | {1,2,3,4} اتحاد |
| `a & b` | {3} تقاطع |
| `a - b` | {1,2} فرق |
| `a ^ b` | {1,2,4} الفرق المتماثل |

## المعنى العلمي

القاموس في بايثون مبني على **Hash Table**. لما بتحط مفتاح، بايثون بيحسب `hash(key)`، وده رقم، وبيستخدمه كفهرس في مصفوفة داخلية.

الشرط: المفتاح لازم يكون **hashable**، يعني immutable. النص والرقم والتوبل ينفعوا، القائمة لأ.

في المتوسط، البحث O(1). في أسوأ حالة، لو كل المفاتيح طلعت نفس الـ Hash، بيبقى O(n). بايثون بيحمي من ده بتغيير حجم الجدول لما يمتلي.

من بايثون 3.7، القاموس بيحافظ على ترتيب الإدخال. ده مضمون في اللغة، مش تفصيل تنفيذ.

{{< warning title="خد بالك: set مش مرتب" >}}
`set` مش بتحافظ على ترتيب، ومش بتقدر توصل لعنصر بفهرس.

```python
s = {3, 1, 2}
print(s[0])
```

ده بيرمي `TypeError`. لو عايز ترتيب، حوّلها لقائمة: `sorted(s)`.

كمان `{}` دي قاموس فاضي مش مجموعة. المجموعة الفاضية `set()`.
{{< /warning >}}

## كود

```python
grades = {"أحمد": 90, "سارة": 85, "علي": 70}

for name, grade in grades.items():
    print(name, grade)

grades["منى"] = 88
print("العدد:", len(grades))

if "خالد" in grades:
    print(grades["خالد"])
else:
    print("خالد مش موجود")

counts = {}
for word in ["أ", "ب", "أ", "ج", "ب", "أ"]:
    counts[word] = counts.get(word, 0) + 1
print(counts)

unique = set(["أ", "ب", "أ", "ج"])
print(unique)
print(len(unique))
```

السطر `counts.get(word, 0) + 1` هو أهم نمط في القواميس: عدّ التكرار. هتشوفه في كل حاجة من تحليل النصوص لحد الـ Logs.

{{< playground title="جرّب القاموس بنفسك" >}}
grades = {"أحمد": 90, "سارة": 85, "علي": 70}
grades["منى"] = 95
print(grades["سارة"])
print(grades.get("خالد", 0))
for name, score in grades.items():
    print(name, score)
{{< /playground >}}

{{< trace name="dictionary" />}}

## التعقيد

| العملية | المتوسط | الأسوأ |
|---|---|---|
| بحث بمفتاح | O(1) | O(n) |
| إضافة | O(1) | O(n) |
| حذف | O(1) | O(n) |
| اللف على كل العناصر | O(n) | O(n) |

المساحة O(n)، وأحياناً أكتر لأن الجدول بيحجز مساحة أكبر من عدد العناصر لتقليل التصادم.

{{< parsons name="l1-dicts-count" />}}

## تمارين

**سهل:** اعمل قاموس فيه 3 أشخاص وأعمارهم، واطبع كل واحد.

**متوسط:** برنامج بيعدّ تكرار كل كلمة في نص، ويطبع أكتر 5 كلمات.

**تحدي:** عندك قائمتين، واحدة بأسماء الطلبة وواحدة بدرجاتهم. اعمل قاموس، واطبع الطالب الأعلى، والترتيب من الأعلى للأقل.

{{< solution >}}

**سهل:**

```python
ages = {
    "أحمد": 25,
    "سارة": 31,
    "محمد": 19,
}

for name, age in ages.items():
    print(name, age)
```

`ages.items()` بتديك المفتاح والقيمة مع بعض. لو استخدمت `for name in ages` هتجيب المفاتيح بس، ولو عايز القيمة هتكتب `ages[name]` جوه الحلقة.

**متوسط:**

```python
from collections import Counter

text = "القط ياكل السمك والكلب ياكل اللحمة والسمك في الماء"
counts = Counter(text.split())

for word, count in counts.most_common(5):
    print(word, count)
```

الناتج:
```text
ياكل 2
القط 1
السمك 1
والكلب 1
اللحمة 1
```

`most_common(5)` بترجع أكتر 5 بترتيب تنازلي. لو عايز كل الكلمات بترتيب، استخدم `counts.most_common()` من غير رقم.

لاحظ إن "السمك" و"والسمك" كلمتين مختلفتين عند البرنامج، لأن `split()` بتقسم بالمسافة بس. ده مثال على إن تنظيف النص خطوة لوحدها، ومش جزء من العدّ.

**تحدي:**

```python
names = ["أحمد", "سارة", "محمد", "ليلى"]
grades = [85, 95, 70, 88]

students = dict(zip(names, grades))
print(students)

top_name = max(students, key=students.get)
print("الأعلى:", top_name, students[top_name])

for name, grade in sorted(students.items(), key=lambda pair: pair[1], reverse=True):
    print(name, grade)
```

الناتج:
```text
{'أحمد': 85, 'سارة': 95, 'محمد': 70, 'ليلى': 88}
الأعلى: سارة 95
سارة 95
ليلى 88
أحمد 85
محمد 70
```

`dict(zip(names, grades))` بتدمج القائمتين: `zip` بتعمل أزواج `(أحمد, 85)` وهكذا، و`dict` بتحولهم قاموس. ده بيفترض إن القائمتين بنفس الطول وبنفس الترتيب. لو واحدة أطول، `zip` بتوقف عند الأقصر من غير تحذير، فبتفقد بيانات بهدوء.

`key=lambda pair: pair[1]` معناها "رتّب حسب العنصر التاني في الزوج"، وده الدرجة مش الاسم.

لو فيه تعادل في أعلى درجة، `max` هترجع أول واحد بيوصلها بترتيب إدخال القاموس، ومش هتقولك إن فيه تعادل.

{{< /solution >}}

## بنستخدمه فين في الشغل

- JSON كله قواميس.
- أي كاش (Cache) هو قاموس.
- عدّ التكرار وتحليل البيانات.
- الصلاحيات: قاموس من المستخدم لصلاحياته.
- في قواعد البيانات، الفهرس (Index) مبني على نفس فكرة الـ Hash أو الشجرة.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه مينفعش تستخدم قائمة كمفتاح في قاموس؟ لأن القائمة mutable، فلو اتغيرت بعد ما دخلت، الـ Hash بيتغير، والقاموس مش هيلاقيها تاني. الـ tuple immutable، فآمن.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">`d["x"]` والمفتاح مش موجود، بيحصل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ds1" value="1"><span>بيرجع None</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ds1" value="2"><span>بيرجع 0</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ds1" value="3"><span>KeyError</span></label>
</div>
<p class="quiz__explain">get هي اللي بترجع افتراضي بدل الخطأ.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">متوسط تعقيد البحث في قاموس؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ds2" value="1"><span>O(1)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ds2" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ds2" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">بسبب الـ Hash. الأسوأ O(n) لكنه نادر.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`{1,2,3} & {3,4}` بيدي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ds3" value="1"><span>{1,2,3,4}</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ds3" value="2"><span>{3}</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ds3" value="3"><span>{1,2}</span></label>
</div>
<p class="quiz__explain">& تقاطع: العناصر المشتركة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`{}` دي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ds4" value="1"><span>مجموعة فاضية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ds4" value="2"><span>قاموس فاضي</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ds4" value="3"><span>خطأ</span></label>
</div>
<p class="quiz__explain">المجموعة الفاضية set().</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه القائمة مش تنفع مفتاح في قاموس؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ds5" value="1"><span>لأنها كبيرة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ds5" value="2"><span>لأنها فيها أرقام</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ds5" value="3"><span>لأنها mutable وhashable مش مضمون</span></label>
</div>
<p class="quiz__explain">المفتاح لازم يكون hashable، والقوائم لأ.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: عدّاد كلمات" >}}
اعمل برنامج بياخد نص، ويطلّع: كل كلمة وعدد تكرارها، وأكتر 10 كلمات، وعدد الكلمات المختلفة.

**معايير النجاح:**
- بيشيل علامات الترقيم قبل العدّ.
- بيرتب النتيجة من الأكتر للأقل.
- بيطبع الكلمات المتساوية في التكرار بترتيب أبجدي.
- بيشتغل على نص عربي وإنجليزي.

**تحدي إضافي:** خليه يحسب نفس الحاجة لكل سطر في ملف على حدة، ويطلع تقرير لكل سطر.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم set بدل list؟

**الإجابة:** لما يهمك العضوية أو التكرار مش الترتيب. `x in set` هو O(1) مقابل O(n) في القائمة، وشيل التكرار بيكلف O(n) بدل O(n²).

اللي بيفرّقك: تذكر إن `set` بيستهلك ذاكرة أكتر، وإن الترتيب بيضيع، فلو عندك بيانات مرتبة أو ليها فهارس، القائمة أنسب.
{{< /interview >}}

{{< summary >}}
- القاموس مفتاح-قيمة، بحث O(1) في المتوسط.
- المفتاح لازم يكون hashable، يعني immutable.
- `get` آمن، `[]` بيرمي `KeyError`.
- `set` بتمنع التكرار، ومفيدة في العضوية والعمليات المنطقية.
{{< /summary >}}

{{< again >}}
تخيل مدرسة. القائمة صف طلاب، لازم تعدّ لحد ما توصل للطالب. القاموس دفتر بأسماء مرقّمة، بتفتح على اسم الطالب على طول. المجموعة قائمة الحضور: كل اسم مرة واحدة بس، والسؤال «حضر؟» بيتجاوب في لحظة.
{{< /again >}}

{{< grandma >}}
القاموس زي دفتر التليفونات: بتدور على الاسم، تلاقي الرقم. المجموعة زي علبة الأدوية اللي فيها كل نوع حبة واحدة، لو حطيت نفس النوع تاني مش هيتكرر.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
