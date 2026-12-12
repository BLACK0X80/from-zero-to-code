---
title: "Two Pointers"
level: "L4"
weight: 6
date: 2026-12-11
tags: ["algorithms"]
description: "مؤشرين بيمشوا على البيانات بدل حلقة متداخلة. الفكرة بسيطة، لكنها بتحوّل O(n²) لـ O(n) في مسائل كتير."
---

{{< learn >}}
- تفهم فكرة المؤشرين.
- تفرّق بين النوعين: من الطرفين، ومن نفس الاتجاه.
- تحل مسائل الزوج والمصفوفة المرتبة.
- تعرف إمتى المؤشرين مش هتشتغل.
{{< /learn >}}

{{< prereq >}}
درس البحث الخطي والثنائي، ودرس المصفوفات.
{{< /prereq >}}

## المشكلة

عندك مصفوفة مرتبة، وعايز تلاقي زوجين مجموعهما قيمة معينة.

الحل الساذج: حلقتين متداخلتين، O(n²). مليون عنصر = تريليون مقارنة، مش هتخلص.

المؤشرين بتحلها في O(n)، بلفة واحدة بس.

## محاولتك الأولى

بتستخدم Hash Table: لكل عنصر، تشوف هل `target - x` موجود. ده O(n) وحل صح. بس بياخد ذاكرة O(n)، والمصفوفة مرتبة أصلاً، فممكن نستغل الترتيب.

المؤشرين بيديك O(n) وقت وO(1) ذاكرة.

## التشبيه

تخيل إنك بتدور على صفحتين في كتاب مجموع أرقام صفحاتهم 100. بتبدأ من أول صفحة وآخر صفحة.

لو المجموع أصغر من 100، الصفحة الأولى صغيرة، تقدّمها. لو أكبر، آخر صفحة كبيرة، ترجّعها.

مش محتاج تجرب كل زوج، الترتيب بيقولك في اتجاه أنهي واحد.

**فين التشبيه بيقف؟** الكتاب لازم يكون صفحاته مرتبة. لو مش مرتب، اتجاه الحركة مالوش معنى.

## الرسمة

```text
المصفوفة: [1, 2, 4, 7, 11, 15]   target = 9

L=0 (1)              R=5 (15)   مجموع 16 > 9 → R--
L=0 (1)          R=4 (11)       مجموع 12 > 9 → R--
L=0 (1)      R=3 (7)            مجموع 8 < 9  → L++
L=1 (2)      R=3 (7)            مجموع 9      → وجدناه
```

## التتبع بالإيد

**النوع الأول: من الطرفين.**

```python
def two_sum_sorted(items, target):
    left = 0
    right = len(items) - 1
    while left < right:
        current = items[left] + items[right]
        if current == target:
            return left, right
        if current < target:
            left += 1
        else:
            right -= 1
    return None
```

**ليه شغال؟** في كل خطوة، بتشيل احتمال كامل:

- لو المجموع صغير، أي زوج مع `left` الحالي هيكون صغير برضه (لأن الباقي أصغر). فبنستبعد `left` نهائياً.
- لو المجموع كبير، أي زوج مع `right` الحالي هيكون كبير. فبنستبعد `right` نهائياً.

كل عنصر بيتشال مرة واحدة، فاللفة O(n).

**النوع التاني: من نفس الاتجاه (Slow/Fast).**

```python
def remove_duplicates(items):
    if not items:
        return 0
    slow = 0
    for fast in range(1, len(items)):
        if items[fast] != items[slow]:
            slow += 1
            items[slow] = items[fast]
    return slow + 1
```

`slow` بيشاور على آخر عنصر مميز، و`fast` بيلف. لو لقى جديد، بيحطه بعد `slow` ويزود.

`slow` مش بيسبق `fast` أبداً، فبيعدّل في المكان من غير ما يضيّع بيانات.

**أمثلة تانية:**

| المسألة | المؤشرين |
|---|---|
| زوج مجموعه target | من الطرفين |
| حذف التكرار من مرتب | من نفس الاتجاه |
| عكس نص | من الطرفين |
| التحقق من Palindrome | من الطرفين |
| دمج مصفوفتين مرتبتين | واحد في كل مصفوفة |
| Moving Zeros | من نفس الاتجاه |

## المعنى العلمي

المؤشرين بتشتغل لما البيانات ليها **بنية** بتسمح بتقليل الفضاء. أشهر بنية هي الترتيب.

**الفكرة العامة:** بدل ما تجرب كل زوج، بتستغل إن الانتقال في اتجاه معين بيغيّر النتيجة بشكل متوقع. كل خطوة بتستبعد جزء من الفضاء، زي البحث الثنائي بالظبط — بس هنا بتستبعد طرف بدل نص.

**شرط النجاح:** لو المصفوفة مش مرتبة، المؤشرين مش هتشتغل. لازم ترتب الأول (O(n log n))، أو تستخدم Hash (O(n) بذاكرة).

**في المقابلات:** لو المسألة فيها «زوج» أو «subarray» في بيانات مرتبة، اسأل عن المؤشرين. لو البيانات مش مرتبة، اسأل عن Hash أو الترتيب الأول.

{{< warning title="غلطة شائعة: المؤشرين على بيانات مش مرتبة" >}}
لو المصفوفة مش مرتبة، والمؤشرين مش هتشتغل، وهترجع نتيجة غلط من غير خطأ.

```python
items = [4, 1, 7, 2]
two_sum_sorted(items, 9)
```

ممكن ترجع `None` مع إن `7+2=9` موجود. لأن `left=0` قيمته 4، و`right=3` قيمته 2، والمجموع 6 صغير، فالـ `left` بيتقدّم، وبيضيع الـ 7.

القاعدة: قبل المؤشرين، اتأكد إن البيانات مرتبة. لو مش مرتبة، رتّب الأول.
{{< /warning >}}

## كود

```python
def two_sum_sorted(items, target):
    left = 0
    right = len(items) - 1
    while left < right:
        total = items[left] + items[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def remove_duplicates(items):
    if not items:
        return 0
    slow = 0
    for fast in range(1, len(items)):
        if items[fast] != items[slow]:
            slow += 1
            items[slow] = items[fast]
    return slow + 1


def is_palindrome(text):
    left = 0
    right = len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


def move_zeros(items):
    slow = 0
    for fast in range(len(items)):
        if items[fast] != 0:
            items[slow], items[fast] = items[fast], items[slow]
            slow += 1
    return items


def merge_sorted(first, second):
    i = j = 0
    result = []
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            result.append(first[i])
            i += 1
        else:
            result.append(second[j])
            j += 1
    result.extend(first[i:])
    result.extend(second[j:])
    return result


print(two_sum_sorted([1, 2, 4, 7, 11, 15], 9))
print(remove_duplicates([1, 1, 2, 2, 3]))
print(is_palindrome("level"))
print(move_zeros([0, 1, 0, 3, 12]))
print(merge_sorted([1, 4, 7], [2, 3, 9]))
```

`merge_sorted` هي قلب Merge Sort. `move_zeros` بتستخدم المؤشرين من نفس الاتجاه، وبتحافظ على ترتيب غير الأصفار.

{{< playground title="جرّب المؤشرين بنفسك" >}}
values = [1, 3, 5, 7, 9, 11, 15]
target = 9

low = 0
high = len(values) - 1
while low < high:
    total = values[low] + values[high]
    if total == target:
        print("لقيناه:", values[low], values[high])
        break
    if total < target:
        low += 1
    else:
        high -= 1
else:
    print("مفيش زوج")
{{< /playground >}}

## التعقيد

| العملية | الوقت | الذاكرة |
|---|---|---|
| زوج مجموعه target | O(n) | O(1) |
| حذف التكرار | O(n) | O(1) |
| Palindrome | O(n) | O(1) |
| دمج مصفوفتين | O(n+m) | O(n+m) |

## تمارين

**سهل:** لاقي زوج في مصفوفة مرتبة مجموعه صفر.

**متوسط:** عندك مصفوفة مرتبة وفيها أرقام سالبة، لاقي زوج مجموع مربعاته = target.

**تحدي:** مسألة 3Sum: لاقي كل تلات عناصر مجموعهم صفر، في O(n²). استخدم المؤشرين جوه لفة.

## بنستخدمه فين في الشغل

- تنظيف البيانات (حذف التكرار في المكان).
- مقارنة نسختين من بيانات مرتبة.
- دمج سجلات من مصدرين.
- ضغط البيانات.
- البحث عن أقرب زوج في تسعير.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه مؤشرين مش دايماً O(n)؟ لأن الضمان بييجي من إن كل مؤشر بيتحرك في اتجاه واحد، وكل حركة بتستبعد احتمال نهائي. لو مؤشر بيرجع لورا، الضمان بيسقط. عشان كده في المسائل بتشوف «left راح فين، مايرجعش».
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">شرط مؤشرين من الطرفين؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tp1" value="1"><span>البيانات قصيرة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tp1" value="2"><span>البيانات مرتبة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tp1" value="3"><span>البيانات أرقام</span></label>
</div>
<p class="quiz__explain">الترتيب هو اللي بيسمح بالاستبعاد.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">مؤشرين على مسالة زوج، تعقيدها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tp2" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tp2" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tp2" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">كل عنصر بيتزار مرة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">لو المجموع أصغر من target في مصفوفة مرتبة، بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tp3" value="1"><span>ترجّع right</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tp3" value="2"><span>توقف</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tp3" value="3"><span>تقدّم left</span></label>
</div>
<p class="quiz__explain">محتاج رقم أكبر.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`move_zeros` بتستخدم أنهي نوع؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tp4" value="1"><span>من الطرفين</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tp4" value="2"><span>من نفس الاتجاه (slow/fast)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tp4" value="3"><span>Binary Search</span></label>
</div>
<p class="quiz__explain">slow بيحط، fast بيلف.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">لو البيانات مش مرتبة، حلك إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tp5" value="1"><span>ترتّب الأول أو تستخدم Hash</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tp5" value="2"><span>المؤشرين برضه شغالة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tp5" value="3"><span>تستخدم Stack</span></label>
</div>
<p class="quiz__explain">الترتيب شرط، أو بديل بـ Hash.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: أدوات مصفوفة" >}}
اعمل ملف فيه 5 دوال بستخدم المؤشرين.

**معايير النجاح:**
- two_sum، remove_duplicates، palindrome، move_zeros، merge_sorted.
- كل دالة O(n) وO(1) ذاكرة (ما عدا merge).
- اختبارات على حالات حدية: فاضي، عنصر واحد، كلهم متساويين.
- قياس الأداء مقابل الحل الساذج على 10 آلاف عنصر.

**تحدي إضافي:** حل 3Sum، وقارن O(n²) بـ O(n³) على 500 عنصر.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تلاقي كل التلاتات اللي مجموعهم صفر في O(n²)؟

**الإجابة:** رتّب المصفوفة، وبعدها لكل عنصر، استخدم مؤشرين على الباقي: واحد بعد العنصر، وواحد في الآخر. لو المجموع صفر، سجّل التلاتة وحرّك الاتنين. لو أصغر، حرّك الشمال. لو أكبر، حرّك اليمين.

اللي بيفرّقك: إنك تتجنب التكرار: بعد ما تلاقي تلاتة، حرّك المؤشرات لحد ما القيمة تتغير، وإلا هتسجل نفس التلاتة مرات.
{{< /interview >}}

{{< summary >}}
- مؤشرين من الطرفين: للبيانات المرتبة.
- مؤشرين من نفس الاتجاه: للحذف والتعديل في المكان.
- O(n) بدل O(n²) في مسائل الزوج.
- الترتيب شرط أساسي.
{{< /summary >}}

{{< again >}}
تخيل إنك بتفتش على صفحتين في كتاب مجموعهما 100. مش بتجرب كل زوج، بتبدأ من الأول والآخر، وتحرك في اتجاه واحد. كل حركة بتقرّبك. لو الكتاب مش مرتب، الطريقة دي مش هتشتغل.
{{< /again >}}

{{< grandma >}}
زي ما تقسم حاجة بين اتنين: واحد بياخد من الأول، والتاني من الآخر، لحد ما يتقابلوا في النص. مش لازم تعدّ كل حاجة، إنت عارف إنهم لازم يتقابلوا.
{{< /grandma >}}
