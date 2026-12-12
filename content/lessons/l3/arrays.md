---
title: "المصفوفات والقوائم"
level: "L3"
weight: 1
date: 2026-12-09
tags: ["data-structures"]
description: "المصفوفة أسرع هيكل في الوصول وأبطأ في التعديل. تفهم ليه، وتفهم ليه الحاجات دي بتتقاس بالذاكرة مش بالكود."
---

{{< learn >}}
- تفهم إزاي المصفوفة متخزنة في الذاكرة.
- تحسب تعقيد الوصول والإضافة والحذف.
- تفهم Dynamic Array وإزاي بتكبر.
- تعرف إمتى المصفوفة اختيار غلط.
{{< /learn >}}

{{< prereq >}}
درس القوائم والنصوص من L1، ودرس Big O لو قرأته. لو لسه، مش مشكلة، هنحسب كل حاجة هنا من الأول.
{{< /prereq >}}

## المشكلة

عندك 10 آلاف اسم، وعايز تجيب الاسم رقم 7349. بسرعة.

لو خزنتهم في قائمة مترابطة (Linked List)، هتمشي على 7349 عنصر لحد ما توصل. لو خزنتهم في مصوفة، هتوصل في خطوة واحدة.

الفرق مش في الكود، الفرق في **شكل التخزين في الذاكرة**. وده اللي بيفرّق بين هيكل وهيكل.

## محاولتك الأولى

بتفتكر إن `list` في بايثون هي المصفوفة. تقريباً أيوه، بس فيها طبقة زيادة: هي **Dynamic Array**، يعني مصفوفة بتكبر لوحدها لما تمتلي.

وفي لغات تانية زي C، المصفوفة حجمها ثابت، ولو عايز تكبر، بتعمل مصفوفة جديدة وتنقل.

## التشبيه

المصفوفة زي صف كراسي في سينما، مرقّم من 1 لـ n، وكل كرسي جنب التاني بدون فراغ.

لو عايز الكرسي 7349، إنت عارف عنوانه بالحساب: أول كرسي + 7349 × حجم الكرسي. مش محتاج تعدّ.

لو عايز تحشر كرسي في النص، لازم تزحزح كل اللي بعده. وده الغالي.

**فين التشبيه بيقف؟** الكراسي ليها مكان مادي ثابت. الذاكرة ممكن تخصصلك مكان جديد بالكامل، وده اللي بيحصل لما الـ Dynamic Array بتكبر.

## الرسمة

```text
مصفوفة من 5 عناصر، كل عنصر 4 بايت، وتبدأ من العنوان 1000:

العنوان:  1000  1004  1008  1012  1016
القيمة:   [10]  [20]  [30]  [40]  [50]
الفهرس:    0     1     2     3     4

عنوان العنصر i = 1000 + i × 4

العنصر 3: 1000 + 3×4 = 1012  → خطوة واحدة
```

## التتبع بالإيد

**الوصول:** `arr[i]` = عنوان البداية + i × حجم العنصر. عملية حسابية واحدة. **O(1)**.

**البحث عن قيمة:** لو المصفوفة مش مرتبة، لازم تلف. **O(n)**.

**الإضافة في الآخر:** لو فيه مكان فاضي، خطوة واحدة. بس الـ Dynamic Array بتحجز زيادة من الأول.

**الإضافة في الأول أو النص:** لازم تزحزح كل اللي بعد المكان. **O(n)**.

**الحذف:** نفس الحكاية، تزحزح الباقي. **O(n)**.

**حساب الـ Dynamic Array:**

لو كل مرة تمتلي المصفوفة بتضاعف الحجم:

```text
الحجم: 1 → 2 → 4 → 8 → 16 → ...

مجموع النسخ لحد حجم n:
1 + 2 + 4 + ... + n = 2n - 1
```

يعني نسخت `2n` عنصر في المجموع عشان تضيف `n`. المتوسط لكل إضافة = **O(1)**. ده اسمه **Amortized O(1)**.

| العملية | التعقيد |
|---|---|
| `arr[i]` | O(1) |
| البحث (غير مرتب) | O(n) |
| إضافة في الآخر | O(1) amortized |
| إضافة في الأول | O(n) |
| حذف من النص | O(n) |
| إضافة في النص | O(n) |

## المعنى العلمي

المصفوفة في الذاكرة عبارة عن **بلوك متصل** (Contiguous Block). ده بيديها ميزتين:

1. **حساب العنوان مباشرة**: مفيش بحث.
2. **Cache Locality**: لما تقرا عنصر، المعالج بيجيب معاه العناصر اللي جنبه في الـ Cache. فاللف على مصفوفة أسرع بكتير من اللف على Linked List، حتى لو التعقيد النظري واحد.

الميزة التانية دي بتتنسى في الانترفيو، وهي اللي بتفرّق في الكود الحقيقي. لف على مليون عنصر في مصفوفة ممكن يكون أسرع 5-10 مرات من لف على مليون عقدة في Linked List، مع إن الاتنين O(n).

**الـ Dynamic Array:** بايثون `list`، وC++ `std::vector`، وJava `ArrayList`، كلهم نفس الفكرة: مصفوفة بحجم السعة (Capacity) أكبر من الحجم المستخدم (Size). لما الحجم يوصل للسعة، بيحجزوا ضعف السعة، وينقلوا.

بايثون بتضاعف السعة بحوالي 1.125 مرة مش 2، وده بيوفر ذاكرة على حساب نسخ أكتر شوية. لسه Amortized O(1).

{{< warning title="غلطة شائعة: append دايماً سريع" >}}
`append` في الآخر O(1) في المتوسط، لكن فيه لحظات بيبقى فيها **O(n)** بالظبط: لما المصفوفة تكبر.

لو بتضيف مليون عنصر، فيه حوالي 20 لحظة بطيئة بس. مش مشكلة في معظم الحالات. لكن لو بتعمل نظام Real-time محتاج زمن ثابت لكل عملية، ده مش مناسب.

وفي مقابلة، لو حد سألك «إيه تعقيد `append`؟»، الجواب الصح: **O(1) amortized**، مش O(1) بإطلاق.
{{< /warning >}}

## كود

```python
import sys


def demonstrate_growth():
    items = []
    last_capacity = -1
    for i in range(100):
        items.append(i)
        capacity = sys.getsizeof(items)
        if capacity != last_capacity:
            print("الحجم:", i + 1, "| الذاكرة:", capacity)
            last_capacity = capacity


def rotate_right(items, k):
    if not items:
        return items
    k %= len(items)
    return items[-k:] + items[:-k]


def remove_at(items, index):
    if not 0 <= index < len(items):
        raise IndexError("فهرس برة النطاق")
    return items[:index] + items[index + 1:]


numbers = list(range(10))
print(rotate_right(numbers, 3))
print(remove_at(numbers, 4))


def sum_matrix(matrix):
    total = 0
    for row in matrix:
        for value in row:
            total += value
    return total


grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(sum_matrix(grid))
```

`sys.getsizeof` مش بيقول حجم المحتوى، بيقول حجم الكائن نفسه (مؤشرات). لكنه كفاية عشان تشوف السعة بتزيد إمتى.

`rotate_right` بيعمل مصفوفة جديدة — O(n) في الوقت والذاكرة. فيه طريقة O(1) في الذاكرة بعكس ثلاث قطع، جربها كتمرين.

## التعقيد

| العملية | الوقت | الذاكرة |
|---|---|---|
| وصول بفهرس | O(1) | - |
| بحث | O(n) | - |
| إضافة في الآخر | O(1) amortized | O(1) |
| إضافة في الأول | O(n) | O(1) |
| حذف | O(n) | O(1) |
| نسخ | O(n) | O(n) |

## تمارين

**سهل:** اعكس قائمة بدون استخدام `reverse` ولا `[::-1]`، وخد بالك من التعقيد.

**متوسط:** اكتب دالة بتدوّر مصفوفة k خطوة لليمين في O(1) ذاكرة (بعكس ثلاث أجزاء).

**تحدي:** خد مصفوفة فيها أرقام من 1 لـ n ما عدا رقم واحد مفقود، ولاقيه في O(n) وقت وO(1) ذاكرة.

## بنستخدمه فين في الشغل

- أي قائمة بيانات بتيجي بالترتيب.
- الصور: مصفوفة بكسلات.
- المصفوفات الرياضية.
- الـ Buffers في الشبكات والملفات.
- أي مكان بتقرا فيه بالترتيب.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `list.insert(0, x)` بطيء مع إن `append` سريع؟ لأن العناصر في الذاكرة ورا بعض بالترتيب. الإضافة في الأول معناها إن كل عنصر لازم يتزحزح مكان واحد. الإضافة في الآخر معناها إن العنصر الجديد بياخد أول مكان فاضي، ومفيش حاجة تتزحزح.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">الوصول لعنصر بفهرس في مصفوفة تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ar1" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ar1" value="2"><span>O(1)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ar1" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">حساب العنوان مباشرة من البداية.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`append` في آخر مصفوفة ديناميكية، تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ar2" value="1"><span>O(1) amortized</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ar2" value="2"><span>O(1) دايماً</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ar2" value="3"><span>O(n) دايماً</span></label>
</div>
<p class="quiz__explain">فيه لحظات بتكبر فيها المصفوفة وتنسخ كل حاجة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه اللف على مصفوفة أسرع عملياً من اللف على Linked List؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ar3" value="1"><span>لأن تعقيدها أقل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ar3" value="2"><span>لأنها أصغر في الذاكرة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ar3" value="3"><span>لأن عناصرها جنب بعض، فالـ Cache بيستفيد</span></label>
</div>
<p class="quiz__explain">الاتنين O(n) نظرياً، لكن الذاكرة المتصلة بتفرّق.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">إضافة عنصر في أول مصفوفة بحجم n؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ar4" value="1"><span>O(1)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ar4" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ar4" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">كل العناصر بتتزحزح مكان واحد.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">لو ضاعفت سعة المصفوفة كل مرة تمتلي، مجموع النسخ لحد n؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ar5" value="1"><span>حوالي 2n</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ar5" value="2"><span>n²</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ar5" value="3"><span>n log n</span></label>
</div>
<p class="quiz__explain">1+2+4+...+n ≈ 2n، عشان كده المتوسط ثابت.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مصفوفة بإيدك" >}}
اكتب كلاس `MyArray` بيعمل نفس شغل المصفوفة، بس بإيدك.

**معايير النجاح:**
- `get(i)` و`set(i, v)` و`append(v)` و`insert(i, v)` و`remove(i)`.
- بيطبع السعة (Capacity) والحجم (Size) بعد كل عملية.
- بيزود السعة بالضعف لما تمتلي، وبيطبع سطر لما ينسخ.
- بيوقف 5 عمليات بإيدك في جدول: الحجم قبل، السعة قبل، السعة بعد، كام نسخة حصلت.

**تحدي إضافي:** قارن مجموع النسخ الحقيقي بالتوقّع `2n`، ومجرّب سعة بتزيد 1.5 مرة بدل 2.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تختار مصفوفة وإمتى تختار Linked List؟

**الإجابة:** المصفوفة لو أكتر شغلك وصول بالفهرس أو لف بالترتيب، ولما تحتاج ذاكرة متصلة (زي الـ Cache والـ Buffers). Linked List لو الإضافة والحذف بيحصلوا كتير في مكان معروف، ولو العناصر كبيرة ومش عايز تنسخها.

اللي بيفرّقك: إنك تذكر إن المصفوفة بتكسب في الوصول والذاكرة، والـ Linked List بتكسب في التعديل، وإن الـ Cache Locality بتخلي المصفوفة تكسب حتى في اللف.
{{< /interview >}}

{{< summary >}}
- المصفوفة بلوك متصل، فالوصول O(1).
- الإضافة والحذف في النص O(n) لأن العناصر بتتزحزح.
- الـ Dynamic Array بتضاعف السعة، فالإضافة في الآخر O(1) amortized.
- الـ Cache Locality ميزة عملية مش نظرية.
{{< /summary >}}

{{< again >}}
تخيل مكتبة كتب مرصوصة بالترتيب على رف. لو عايز الكتاب رقم 50، إيدك بتمشي لحد مكانه. لكن لو حشرت كتاب جديد في النص، لازم تزحزح كل اللي بعده. المصفوفة كده: مرصوصة، سريعة في الوصول، بطيئة في الحشر.
{{< /again >}}

{{< grandma >}}
زي ما تجيب بيض من الكرتونة: الأماكن مرقمة، بتعرف مكان البيضة على طول. لكن لو عايز تحط بيضة في النص، لازم تشيل اللي بعدها كلهم. 
{{< /grandma >}}
