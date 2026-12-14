---
title: "المنطق وجداول الصدق"
level: "L2"
weight: 3
date: 2026-12-11
tags: ["math", "logic"]
description: "كل قرار في أي برنامج في الآخر عملية منطقية. وهنا بتتعلم تشوف الشرط المعقد وتحلله بدل ما تخمّنه."
reviewed: false
---

{{< learn >}}
- تبني جدول صدق لأي تعبير منطقي.
- تفهم `AND` و`OR` و`NOT` و`XOR` و`IMPLIES`.
- تستخدم قوانين De Morgan لتبسيط الشروط.
- تحوّل كلام عادي لشرط برمجي صح.
{{< /learn >}}

{{< prereq >}}
درس الكسور. مفيش رياضة مطلوبة، محتاج تفكير مرتب.
{{< /prereq >}}

## المشكلة

عندك شرط في الكود:

```python
if not (age >= 18 and has_id):
    print("مش مسموح")
```

المستخدم عنده 20 سنة ومعندوش بطاقة. إيه اللي بيحصل بالظبط؟

ناس كتير بتغلط هنا، لأن النفي بيتوزع. لو مش متأكد من نتيجة الشرط، الحل مش التجربة والخطأ، الحل جدول صدق.

## محاولتك الأولى

بتجرّب قيم عشوائية لحد ما تشتغل. ده بيشتغل في حالة واحدة، وبيفشل في اللي إنت مانسيه.

الجدول بيغطي **كل** الحالات، وبيكشف الحالة اللي بتكسر الشرط.

## التشبيه

تخيل إنك بواب وعندك قاعدتين: لازم السن 18+، ولازم معاك بطاقة.

- لو الاتنين متحققين، تدخّل.
- لو واحد بس، متدخّلش.
- لو مفيش ولا واحد، متدخّلش.

ده `AND`. والـ `OR` هي القاعدة اللينة: لو واحد على الأقل متحقق، تدخّل.

**فين التشبيه بيقف؟** البواب ممكن يتصرف بمزاجه. الشرط البرمجي بيتبع القاعدة حرفياً، عشان كده لازم تكون القاعدة مكتوبة صح.

## الرسمة

```text
A     B     A AND B    A OR B    A XOR B    A → B
T     T       T          T         F          T
T     F       F          T         T          F
F     T       F          T         T          T
F     F       F          F         F          T
```

## التتبع بالإيد

**مثال: `not (A and B)`.**

| A | B | A AND B | NOT(A AND B) |
|---|---|---|---|
| T | T | T | F |
| T | F | F | T |
| F | T | F | T |
| F | F | F | T |

**De Morgan:** `not (A and B) = (not A) or (not B)`.

جرب: A = صحيح، B = غلط. `not(T and F) = not(F) = T`. والناحية التانية `(not T) or (not F) = F or T = T`. متساويين.

و`not (A or B) = (not A) and (not B)`.

**مثال تطبيقي:**

```text
الشرط: مسموح لو (السن >= 18) AND (معاه بطاقة)
عايزين نفي الشرط: مش مسموح
not (age>=18 and has_id)
= (age < 18) or (not has_id)
```

يعني «السن أقل من 18، **أو** معندوش بطاقة». وده أوضح في القراية من النفي الكبير.

**`IMPLIES`:** `A → B` معناها «لو A صح، يبقى B لازم يكون صح». بتبقى غلط في حالة واحدة بس: A صح و B غلط.

| A | B | A → B |
|---|---|---|
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

الغريب إنها بتبقى صح لو A غلط، أي كانت B. ده اسمه **Vacuous Truth**، وهو منطقي: «لو السماء بتمطر، الأرض مبتلّة» مش كذبة لو السماء مش بتمطر.

## المعنى العلمي

المنطق البولياني هو أساس كل حاجة في الكمبيوتر: الدواير الرقمية، الشروط، والاستعلامات.

- **AND** = بوابة بتطلع 1 بس لو الاتنين 1 (زي سلكين على التوالي).
- **OR** = بوابة بتطلع 1 لو واحد على الأقل 1 (زي سلكين على التوازي).
- **NOT** = عاكس.
- **NAND** = NOT AND، وهي بوابة كاملة: أي دالة منطقية تنفع تتبني منها لوحدها.

في SQL، منطق ثلاثي القيم: `TRUE`, `FALSE`, `NULL`. و`NULL` مش `FALSE`، وده سبب مفاجآت كتير:

```sql
SELECT * FROM users WHERE age > 18;
```

مش بيرجع الصفوف اللي `age` فيها `NULL`، لأن المقارنة مع NULL بترجع NULL، مش TRUE.

{{< warning title="غلطة شائعة: أولوية AND وOR" >}}
`AND` أعلى أولوية من `OR`، زي الضرب مع الجمع.

```python
if a or b and c:
```

دي بتتقيّم `a or (b and c)`، مش `(a or b) and c`.

الحل: **استخدم أقواس دايماً**. مش هتخسر حاجة، وهتكسب وضوح.
{{< /warning >}}

## كود

```python
from itertools import product

def show_table(expr_name, func):
    print(expr_name)
    print("A     B     C     النتيجة")
    for a, b, c in product([True, False], repeat=3):
        print(a, b, c, func(a, b, c))


show_table("A and (B or C)", lambda a, b, c: a and (b or c))
show_table("(A and B) or (A and C)", lambda a, b, c: (a and b) or (a and c))
show_table("not (A or B)", lambda a, b, c: not (a or b))
show_table("(not A) and (not B)", lambda a, b, c: (not a) and (not b))
```

`product([True, False], repeat=3)` بتولّد كل التوليفات الثمانية. لاحظ إن الجدولين التاني والتالت بيدّوا نفس النتيجة — ده **التوزيع** (Distributivity)، ونفس فكرة فك الأقواس في الجبر.

## التعقيد

جدول صدق لـ n متغير فيه `2ⁿ` صف. ده نمو أسّي، وعشان كده التحقق من صحة تعبير منطقي (SAT) مسألة صعبة (NP-Complete).

في الكود العملي، بتستخدم قوانين التبسيط بدل الجدول لما المتغيرات تكتر.

## تمارين

**سهل:** اعمل جدول صدق لـ `A XOR B`.

**متوسط:** بسّط `not (not A or not B)` باستخدام De Morgan.

**تحدي:** عندك 3 شروط: السن 18+، عنده بطاقة، أو معاه تصريح موقّع. اكتب الشرط بأوضح صورة ممكنة، وبعدين نفيه.

{{< solution >}}

**سهل:** جدول الصدق لـ `A XOR B`: النتيجة `True` لما القيمتين مختلفتين بس.

| A | B | A XOR B |
|---|---|---|
| True | True | False |
| True | False | True |
| False | True | True |
| False | False | False |

```python
import itertools

for a, b in itertools.product([True, False], repeat=2):
    print(a, b, a != b)
```

الناتج `True True False`، `True False True`، `False True True`، `False False False`.

في بايثون مفيش معامل `xor` مباشر للأقواس المنطقية، فأشهر طريقة `a != b`. فيه طريقة تانية `a ^ b` ودي بتشتغل على الأعداد الصحيحة (`True` و`False` هما `1` و`0`)، فبتدي `1`/`0` مش `True`/`False`. الفرق بيفرق في الطباعة.

`XOR` مهمة في الشغل: بتستخدم في التشفير (بتشفر وتفك بنفس المفتاح)، وفي كشف الغلط (checksum)، وفي تبديل قيمتين من غير متغير مؤقت.

**متوسط:** قانون دي مورجان: `not (A or B) = (not A) and (not B)`، و`not (A and B) = (not A) or (not B)`.

عندك `not (not A or not B)`. نطبّق القانون الأول:

```text
not (not A or not B) = (not not A) and (not not B)
                     = A and B
```

فالتعبير بيساوي `A and B`.

```python
import itertools

values = [True, False]
for a, b in itertools.product(values, repeat=2):
    left = not (not a or not b)
    right = a and b
    print(a, b, left, right, left == right)
```

كل الأربع حالات طلعت `True`، يعني التعبيرين متكافئين.

الخطوة اللي بتلخبط الناس هي `not not A`. النفي المزدوج بيرجع القيمة الأصلية، لأن `not True = False` و`not False = True`، فلو نفيت مرتين رجعت لما بدأت.

دي مش حيلة رياضية بس. `if not (not is_valid or not is_ready)` في الكود بتتحول لـ `if is_valid and is_ready`، وده أوضح بكتير للقارئ.

**تحدي:** الشرط: السن 18+ **و** (عنده بطاقة **أو** معاه تصريح موقّع).

```python
def can_enter(age, has_card, has_permit):
    return age >= 18 and (has_card or has_permit)
```

الأقواس حول `has_card or has_permit` ضرورية. من غيرها، الأسبقية بتخلي `and` تتنفذ الأول، والشرط بيبقى:

```text
(age >= 18 and has_card) or has_permit
```

وده معناه إن طفل عنده تصريح يدخل، وده مش المطلوب.

النفي:

```python
def cannot_enter(age, has_card, has_permit):
    return age < 18 or (not has_card and not has_permit)
```

طبقنا دي مورجان على الشرط الأصلي: نفي `A and B` بيبقى `not A or not B`، ونفي `(C or D)` بيبقى `not C and not D`.

```python
import itertools

cases = list(itertools.product([16, 20], [True, False], [True, False]))
for age, card, permit in cases:
    allowed = can_enter(age, card, permit)
    denied = cannot_enter(age, card, permit)
    print(age, card, permit, allowed, denied, allowed != denied)
```

العمود الأخير كله `True`، يعني الشرطين دايماً متعاكسين ومفيش حالة فاضلة بينهم.

بس فيه صيغة أنضف للنفي:

```python
def cannot_enter(age, has_card, has_permit):
    return not can_enter(age, has_card, has_permit)
```

دي أبسط وأأمن، لأنها مش بتكرر المنطق. لو غيّرت شرط الدخول بعدين، النفي بيتحدث لوحده. لما تكتب النفي بإيدك، لازم تفتكر تحدّثه في المكانين، وده مصدر باجات حقيقي.

{{< /solution >}}

## جرّب بنفسك

{{< game name="logic-gates" title="جرّب البوابات المنطقية" >}}
غيّر المدخلات وشوف المخرج. قارن اللي بيطلع بالجدول اللي كتبته فوق.
{{< /game >}}

## بنستخدمه فين في الشغل

- شروط `if` في أي كود.
- استعلامات SQL و`WHERE`.
- الدواير الرقمية والمعالجات.
- الصلاحيات (Permissions): قراية وكتابة وتنفيذ كلهم بتات.
- اختبار البرمجيات: تغطية كل الحالات المنطقية.

{{< bit state="thinking" >}}
حاجة بتفرّق المبرمج الشاطر: بدل ما يكتب `not (a and b)`, بيكتب `not a or not b`. النتيجة واحدة، لكن التانية بتقرا كجملة مفهومة. الكود بيتقري أكتر بكتير مما بيتكتب.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">`not (A and B)` بتساوي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lo1" value="1"><span>(not A) and (not B)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lo1" value="2"><span>A or B</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lo1" value="3"><span>(not A) or (not B)</span></label>
</div>
<p class="quiz__explain">De Morgan الأول.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`A → B` بتبقى غلط إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lo2" value="1"><span>A صح و B غلط</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lo2" value="2"><span>A غلط و B صح</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lo2" value="3"><span>الاتنين غلط</span></label>
</div>
<p class="quiz__explain">حالة واحدة بس.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`a or b and c` بتتقيّم إزاي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lo3" value="1"><span>(a or b) and c</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lo3" value="2"><span>a or (b and c)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lo3" value="3"><span>من الشمال لليمين</span></label>
</div>
<p class="quiz__explain">AND أعلى أولوية.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">جدول صدق لـ 4 متغيرات، كام صف؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lo4" value="1"><span>8</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lo4" value="2"><span>4</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lo4" value="3"><span>16</span></label>
</div>
<p class="quiz__explain">2⁴ = 16.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">في SQL، `age > 18` و age = NULL، بيرجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lo5" value="1"><span>NULL، مش TRUE، فالصف مش بيتضمن</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lo5" value="2"><span>TRUE</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lo5" value="3"><span>FALSE</span></label>
</div>
<p class="quiz__explain">منطق SQL ثلاثي القيم.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مولّد جداول صدق" >}}
اعمل برنامج بياخد تعبير منطقي كنص، ويطلع جدول الصدق بتاعه.

**معايير النجاح:**
- بيدعم AND وOR وNOT.
- بيطبع كل التوليفات.
- بيطبع عدد الحالات اللي التعبير فيها صح.
- بيرفض التعبير غير الصالح برسالة.

**تحدي إضافي:** خليه يبسّط التعبير باستخدام De Morgan قبل الطباعة.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `&` و`and` في بايثون؟

**الإجابة:** `and` عملية منطقية بترجع قيمة وبستخدم short-circuit. `&` عملية على البتات (bitwise) على الأرقام.

اللي بيفرّقك: تذكر إن `and` بتوقف لو الجزء الأول كفاية، وإن `&` على الأرقام بتحسب بت بت، وإن استخدام `&` بدل `and` في الشروط بيشتغل بالغلط أحياناً لأن الأرقام بتتقيم كـ bool.

```python
print(5 & 3)
print(5 and 3)
```
{{< /interview >}}

{{< summary >}}
- AND وOR وNOT هي الأساس، ومنهم تتبني كل الشروط.
- De Morgan بتحوّل النفي لحاجة أوضح.
- `AND` أولويته أعلى من `OR`، استخدم أقواس.
- جدول الصدق `2ⁿ` صف، فبينفجر بسرعة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتشتري تليفون. الشرط: «السعر أقل من 5000 **و** البطارية أكبر من 4000». لو الشرط ده غلط، يبقى «السعر 5000 أو أكتر **أو** البطارية 4000 أو أقل». ده De Morgan بلغة السوق.
{{< /again >}}

{{< grandma >}}
زي ما تقول «هدخل لو معايا فلوس **و** المواصلات موجودة». لو مش دخلت، يبقى إما الفلوس مش موجودة **أو** المواصلات مش موجودة. مش الاتنين بالضرورة.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
