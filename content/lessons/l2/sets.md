---
title: "المجموعات"
level: "L2"
weight: 4
date: 2026-12-09
tags: ["math"]
description: "المجموعة هي أبسط فكرة في الرياضيات وأقواها: تجميعة من غير تكرار ومن غير ترتيب. ومنها تتبني قواعد البيانات والاستعلامات."
reviewed: false
---

{{< learn >}}
- تفرّق بين المجموعة والقائمة.
- تستخدم الاتحاد والتقاطع والفرق والمتماثل.
- تفهم المجموعة الجزئية (Subset) والمجموعة الشاملة.
- تربط بين المجموعات و`WHERE` في SQL.
{{< /learn >}}

{{< prereq >}}
درس المنطق وجداول الصدق.
{{< /prereq >}}

## المشكلة

عندك قائمة مستخدمين مسجلين في كورس A، وقائمة في كورس B. عايز تعرف:

- مين في الكورسين؟
- مين في A بس؟
- كام واحد مسجل في أي كورس؟

لو عملت ده بلفتين متداخلتين، ده O(n×m). لو المجموعات مفهومة، ده O(n+m).

## محاولتك الأولى

بتستخدم قائمة و`if x in list`. ده O(n) لكل استعلام، فمع 10 آلاف عنصر بيبقى بطيء. والمجموعة بتحل السؤال ده في O(1) لأنها مبنية على Hash.

## التشبيه

المجموعة زي شنطة فيها كرات ملونة. مش مهم الترتيب، ومفيش كرتين بنفس اللون.

القائمة زي صف كراسي مرقّم: الترتيب مهم، والتكرار ممكن.

**فين التشبيه بيقف؟** الشنطة ليها حجم. المجموعة في الرياضيات ممكن تكون لا نهائية، زي مجموعة الأعداد الزوجية.

## الرسمة

```text
A = {1, 2, 3, 4}
B = {3, 4, 5}

A ∪ B = {1,2,3,4,5}       اتحاد: كل اللي في أي واحدة
A ∩ B = {3,4}             تقاطع: اللي في الاتنين
A − B = {1,2}             فرق: في A ومش في B
A △ B = {1,2,5}           متماثل: في واحدة بس
```

## التتبع بالإيد

| العملية | النتيجة | الحجم |
|---|---|---|
| `A ∪ B` | {1,2,3,4,5} | 5 |
| `A ∩ B` | {3,4} | 2 |
| `A − B` | {1,2} | 2 |
| `B − A` | {5} | 1 |
| `A △ B` | {1,2,5} | 3 |

**قوانين مفيدة:**

| القانون | المعنى |
|---|---|
| `A ∪ ∅ = A` | الاتحاد مع الفاضي |
| `A ∩ ∅ = ∅` | التقاطع مع الفاضي |
| `A ∪ A = A` | التكرار مش بيغير |
| `A ∩ A = A` | نفس الحاجة |

وقانون الحجم برة الجدول عشان علامة `|` بتكسر خلايا الجدول:

```text
|A ∪ B| = |A| + |B| − |A ∩ B|
```

القانون الأخير مهم جداً. جرب: A={1,2,3,4} وB={3,4,5}. `4+3-2=5`. صح.

**المجموعة الجزئية:** `A ⊆ B` معناها كل عناصر A موجودة في B. المجموعة الفاضية جزئية من أي مجموعة.

**مجموعة القوى (Power Set):** كل المجموعات الجزئية من A. لو A فيها n عنصر، مجموعتها الجزئية فيها `2ⁿ` عنصر. ده أصل النمو الأسّي في مشاكل الاختيار.

## المعنى العلمي

المجموعة في الرياضيات هي تجميعة من عناصر متميزة، وبتُعرّف بأحد طريقتين:

1. **السرد**: `A = {1, 2, 3}`.
2. **الشرط**: `A = {x | x عدد زوجي}` — كل x بحيث x زوجي.

الطريقة التانية هي اللي بتخلينا نتعامل مع مجموعات لا نهائية.

**العلاقة مع المنطق:**

| المجموعات | المنطق |
|---|---|
| `∪` | OR |
| `∩` | AND |
| `الْمُكمّل` | NOT |
| `⊆` | IMPLIES |

عشان كده De Morgan شغالة على الاتنين: `(A ∪ B)ᶜ = Aᶜ ∩ Bᶜ`.

في قواعد البيانات، `JOIN` و`WHERE` هم عمليات مجموعات بشكل عملي. `UNION` في SQL هي الاتحاد، `INTERSECT` هي التقاطع، `EXCEPT` هي الفرق.

{{< warning title="غلطة شائعة: |A ∪ B| ≠ |A| + |B|" >}}
لو جمعت أحجام مجموعتين فيهم عناصر مشتركة، هتعدّ المشترك مرتين.

الصح: `|A| + |B| − |A ∩ B|`.

ده اسمه **Inclusion-Exclusion**، وبيتوسّع لثلاث مجموعات:

`|A∪B∪C| = |A|+|B|+|C| − |A∩B| − |A∩C| − |B∩C| + |A∩B∩C|`

ناس كتير بتنسى الجزء الأخير، وبيطلع فرق في الإحصائيات.
{{< /warning >}}

## كود

```python
a = {1, 2, 3, 4}
b = {3, 4, 5}

print(a | b)
print(a & b)
print(a - b)
print(a ^ b)
print(3 in a)
print(a <= {1, 2, 3, 4, 5})

def power_set(items):
    items = list(items)
    result = []
    for mask in range(1 << len(items)):
        subset = {items[i] for i in range(len(items)) if mask & (1 << i)}
        result.append(subset)
    return result

subs = power_set({1, 2, 3})
print(len(subs))
for s in subs:
    print(sorted(s))
```

`1 << n` هي `2ⁿ`. وكل `mask` بيمثل مجموعة جزئية: البت الـ i بيقول هل العنصر i موجود.

دي نفس تقنية الـ **Bitmask** اللي هتستخدمها في DP على المجموعات وفي مسابقات البرمجة.

## التعقيد

| العملية | التعقيد |
|---|---|
| إضافة | O(1) متوسط |
| عضوية | O(1) متوسط |
| اتحاد | O(n+m) |
| تقاطع | O(min(n,m)) |
| مجموعة القوى | O(2ⁿ × n) |

## تمارين

**سهل:** عندك مجموعتين أرقام، اطبع الاتحاد والتقاطع والفرق.

**متوسط:** عندك قائمة طلاب، اعمل مجموعتين: اللي حضروا واللي سلّموا. اطبع اللي حضروا ولم يسلّموا.

**تحدي:** اكتب دالة بترجع كل المجموعات الجزئية من قائمة بحجم n، وقارن العدد بـ `2ⁿ`.

{{< solution >}}

**سهل:**

```python
first = {1, 2, 3, 4}
second = {3, 4, 5, 6}

print(first | second)
print(first & second)
print(first - second)
```

الناتج `{1, 2, 3, 4, 5, 6}` و`{3, 4}` و`{1, 2}`.

`|` الاتحاد (كل اللي في أي واحد)، `&` التقاطع (اللي في الاتنين)، `-` الفرق (اللي في الأول ومش في التاني).

الفرق **مش** تماثلي. `first - second` = `{1, 2}`، لكن `second - first` = `{5, 6}`. لو عايز الفرق التماثلي (اللي في واحد بس مش في الاتنين)، استخدم `first ^ second` = `{1, 2, 5, 6}`.

```python
print(second - first)
print(first ^ second)
```

الناتج `{5, 6}` و`{1, 2, 5, 6}`.

**متوسط:**

```python
attendees = {"أحمد", "سارة", "محمد", "ليلى", "علي"}
submitted = {"سارة", "ليلى"}

attended_not_submitted = attendees - submitted
print(attended_not_submitted)
print(len(attended_not_submitted))
```

الناتج `{'أحمد', 'محمد', 'علي'}` (الترتيب ممكن يختلف) و`3`.

`set` مش بتحافظ على الترتيب، فالتطبع ممكن يطلع بترتيب مختلف في كل تشغيل. لو الترتيب مهم للعرض، استخدم `sorted(attended_not_submitted)`.

للتوضيح: `attendees` فيه 5، `submitted` فيه 2، والاتنين من ضمن الحاضرين. الفرق = 3 طلبة حضروا ومسلّموش.

لو عايز الطلبة اللي سلّموا ومحضروش (مستحيل منطقياً بس البيانات ممكن تبقى غلط)، اكشفها بـ `submitted - attendees`. لازم تكون فاضية، ولو مش فاضية يبقى عندك مشكلة في البيانات. ده فحص جودة بيانات مفيد.

**تحدي:** كل المجموعات الجزئية من قائمة بحجم `n`، وعددها `2ⁿ`.

```python
def all_subsets(items):
    subsets = [[]]
    for item in items:
        subsets += [subset + [item] for subset in subsets]
    return subsets


for size in range(1, 6):
    base = list(range(size))
    result = all_subsets(base)
    print(size, len(result), 2 ** size, len(result) == 2 ** size)

print(all_subsets([1, 2, 3]))
```

الناتج `True` للأحجام من 1 لـ 5، والقائمة النهائية فيها 8 مجموعات: `[]`، `[1]`، `[2]`، `[1,2]`، `[3]`، `[1,3]`، `[2,3]`، `[1,2,3]`.

الحيلة في السطر:

```python
subsets += [subset + [item] for subset in subsets]
```

كل عنصر جديد بيضاعف عدد المجموعات: المجموعات القديمة (من غير العنصر) + نفس المجموعات مع العنصر. عشان كده العدد بيتضاعف كل مرة، ومجموعهم `2ⁿ`.

`for subset in subsets` بتقرا القائمة وقت التقييم، و`+=` بتضيف بعد ما القائمة الجديدة اتكوّنت بالكامل. لو كتبت `subsets.extend(...)` من غير قائمة مؤقتة، كنت هتقع في حلقة لانهائية لأنك بتلف على قائمة وانت بتضيف فيها.

تحذير أداء: `2ⁿ` بيكبر بسرعة. `n = 20` = مليون مجموعة، و`n = 30` = مليار. المجموعات الجزئية مفيدة للتحقق والتجربة على مدخلات صغيرة، ومش عملية على بيانات كبيرة.

فيه طريقة تانية بـ `itertools.combinations` لكل حجم، بس دي أبطأ لأنها بتعمل حلقة على كل حجم لوحده.

{{< /solution >}}

## بنستخدمه فين في الشغل

- إزالة التكرار من بيانات.
- الصلاحيات: مجموعة الأدوار المسموح لها.
- SQL: `UNION`, `INTERSECT`, `EXCEPT`.
- اكتشاف العناصر الجديدة بين نسختين من البيانات.
- Tags في أي نظام محتوى.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `|A ∪ B| = |A| + |B| − |A ∩ B|` وليه بنطرح مش بنجمع؟ لأن العناصر المشتركة اتحسبت مرتين (مرة في A ومرة في B)، فبنطرحها مرة واحدة عشان تتحسب مرة واحدة بس. الفكرة دي هي أساس كل حلول Inclusion-Exclusion.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`{1,2,3} ∩ {3,4}` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="st1" value="1"><span>{1,2,3,4}</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="st1" value="2"><span>{3}</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="st1" value="3"><span>{1,2}</span></label>
</div>
<p class="quiz__explain">العناصر المشتركة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">مجموعة فيها 4 عناصر، مجموعتها الجزئية كام مجموعة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="st2" value="1"><span>8</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="st2" value="2"><span>4</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="st2" value="3"><span>16</span></label>
</div>
<p class="quiz__explain">2⁴ = 16.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`|A|=5`, `|B|=4`, `|A∩B|=2`. `|A∪B|` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="st3" value="1"><span>7</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="st3" value="2"><span>9</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="st3" value="3"><span>11</span></label>
</div>
<p class="quiz__explain">5+4-2 = 7.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">المجموعة الفاضية جزئية من أي مجموعة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="st4" value="1"><span>لأ</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="st4" value="2"><span>بس لو المجموعة فاضية</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="st4" value="3"><span>أيوه دايماً</span></label>
</div>
<p class="quiz__explain">مفيش عنصر فيها يخالف الشرط.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`A ^ B` في بايثون (متماثل) بيدي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="st5" value="1"><span>العناصر المشتركة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="st5" value="2"><span>العناصر اللي في واحدة بس</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="st5" value="3"><span>كل العناصر</span></label>
</div>
<p class="quiz__explain">الفرق المتماثل.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: تحليل تسجيل" >}}
اعمل برنامج بيحلل تسجيل طلاب في كورسين.

**معايير النجاح:**
- بيطبع اللي في الكورسين.
- بيطبع اللي في الأول بس، واللي في التاني بس.
- بيطبع إجمالي المسجلين في أي كورس.
- بيتحقق من قانون الحجم ويطبع النتيجة.

**تحدي إضافي:** ضيف كورس تالت، واستخدم Inclusion-Exclusion لثلاث مجموعات، وقارن بالعد المباشر.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `list` و`set`؟

**الإجابة:** `list` مرتب وبيسمح بالتكرار وبيوصل بفهرس O(1) لكن البحث O(n). `set` مش مرتب ومابيسمحش بالتكرار، والبحث فيه O(1) متوسط.

اللي بيفرّقك: تذكر إن `set` بيستهلك ذاكرة أكتر، ومابيشتغلش مع عناصر غير hashable زي القوائم.
{{< /interview >}}

{{< summary >}}
- المجموعة: مفيش تكرار، مفيش ترتيب، عضوية سريعة.
- `∪` اتحاد، `∩` تقاطع، `−` فرق، `△` متماثل.
- `|A∪B| = |A|+|B| − |A∩B|`.
- مجموعتها الجزئية `2ⁿ`، وده أصل النمو الأسّي.
{{< /summary >}}

{{< again >}}
تخيل إنك بتعمل حفلة. قائمة المدعوين مجموعة، مش ممكن نفس الشخص يتحسب مرتين حتى لو بعت دعوتين. الحضور الفعلي مجموعة تانية. اللي جاي ومش مدعو هو الفرق بين الحضور والمدعوين.
{{< /again >}}

{{< grandma >}}
زي ما تحط في سلة الفواكه: لو حطيت تفاحة وتفاحة، بتفضل تفاحة واحدة في القايمة. السلة مش بتعدّ، هي بتجمع.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
