---
title: "Sliding Window"
level: "L4"
weight: 7
date: 2026-12-30
tags: ["algorithms"]
description: "لما بتسأل عن «أفضل جزء متصل» في البيانات، النافذة المنزلقة بتحوّل O(n²) لـ O(n) بحركة واحدة لكل عنصر."
reviewed: false
---

{{< learn >}}
- تفهم فكرة النافذة المنزلقة.
- تفرّق بين النافذة الثابتة والمتغيرة.
- تحل مسائل «أطول/أقصر جزء بيحقق شرط».
- تعرف إمتى النافذة مش هتشتغل.
{{< /learn >}}

{{< prereq >}}
درس Two Pointers.
{{< /prereq >}}

## المشكلة

عندك مصفوفة أرقام، وعايز أطول جزء متصل مجموعه أقل من أو يساوي قيمة معينة.

الحل الساذج: جرّب كل بداية، وجرّب كل نهاية، O(n²) أو أسوأ. مع مليون عنصر، مش هتخلص.

النافذة المنزلقة بتحلها في O(n): بتحرك حد واحد في كل خطوة.

## محاولتك الأولى

بتستخدم مؤشرين وبتحسب المجموع من الأول كل مرة. ده O(n²) لأن كل حساب بيلف على النافذة.

الحل: تحتفظ بالمجموع وتحدّثه بالفرق. بتضيف الجديد، وتشيل القديم. كل عنصر بيدخل ويخرج مرة واحدة.

## التشبيه

تخيل إنك بتبص على طريق من نافذة عربية. النافذة ليها عرض ثابت، والعربية بتتحرك.

بدل ما تبص على كل جزء من الطريق من الأول، بتزحزح النافذة: تشيل أول حاجة، وتضيف آخر حاجة.

**فين التشبيه بيقف؟** عرض النافذة في العربية ثابت. في المسائل، العرض ممكن يكبر ويصغر حسب الشرط.

## الرسمة

```text
النافذة الثابتة (k=3) على [1,2,3,4,5,6]:

[1,2,3] 4  5  6   مجموع 6
 1 [2,3,4] 5  6   مجموع 9
 1  2 [3,4,5] 6   مجموع 12
 1  2  3 [4,5,6]  مجموع 15

النافذة المتغيرة، أطول جزء مجموعه ≤ 7:

[1,2,3] 4  5  6   مجموع 6   ينفع
[1,2,3,4]  5  6   مجموع 10  لأ
 1 [2,3,4] 5  6   مجموع 9   لأ
 1  2 [3,4] 5  6   مجموع 7   ينفع
```

## التتبع بالإيد

**النافذة الثابتة:**

```python
def max_sum_fixed(items, k):
    current = sum(items[:k])
    best = current
    for i in range(k, len(items)):
        current += items[i] - items[i - k]
        best = max(best, current)
    return best
```

كل خطوة: زوّد الجديد، شيل القديم. O(1) لكل خطوة، O(n) للمجموع.

**النافذة المتغيرة:**

```python
def longest_at_most(items, limit):
    left = 0
    current = 0
    best = 0
    for right in range(len(items)):
        current += items[right]
        while current > limit:
            current -= items[left]
            left += 1
        best = max(best, right - left + 1)
    return best
```

`right` بيكبر دايماً. `left` بيكبر بس لما الشرط يتكسر. الاتنين بيمشوا للأمام، فالمجموع O(n).

**مثال على [1,2,3,4,5] limit=7:**

| right | current | left | best |
|---|---|---|---|
| 0 (1) | 1 | 0 | 1 |
| 1 (2) | 3 | 0 | 2 |
| 2 (3) | 6 | 0 | 3 |
| 3 (4) | 10 → 6 | 1 | 3 |
| 4 (5) | 11 → 7 → 7 | 2 | 3 |

## المعنى العلمي

النافذة المنزلقة هي حالة خاصة من **Two Pointers** بس بتشتغل على **جزء متصل** (Contiguous Subarray/Substring).

**شرطان:**

1. البيانات متسلسلة، والسؤال عن جزء متصل.
2. الشرط **رتيب**: لما النافذة تكبر، الشرط بيتحسن أو يسوء بشكل منتظم. عشان كده نقدر نعرف إمتى نحرك `left`.

**الأنواع:**

| النوع | متى |
|---|---|
| نافذة ثابتة | السؤال «عرض k» صريح |
| نافذة متغيرة | «أطول/أقصر جزء يحقق شرط» |
| نافذة بعدّين | عدّ الأجزاء اللي تحقق شرط |

**المسائل المشهورة:**

- أكبر مجموع جزء بطول k.
- أطول جزء بدون تكرار حروف.
- أصغر جزء مجموعه ≥ target.
- أطول جزء فيه على الأكثر k عنصر مختلف.
- متوسط الأجزاء (Moving Average).

**الفرق عن Two Pointers العادي:** هنا المؤشرين بيمثلوا **حدود النافذة**، والمسافة بينهم مش ثابتة. والشرط هو اللي بيحدد إمتى نحرك الشمال.

{{< warning title="غلطة شائعة: النافذة على بيانات فيها سالب" >}}
لو المصفوفة فيها أرقام سالبة، **مش كل** مسائل النافذة بتشتغل.

مثال: «أطول جزء مجموعه ≥ target» مع أرقام سالبة. لما تكبر النافذة، المجموع مش بالضرورة بيكبر. فمش عارف إمتى تحرك `left`.

الحل في الحالة دي: Prefix Sums + Hash، أو خوارزميات تانية (Kadane للجزء الأكبر).

القاعدة: النافذة بتحتاج رتابة. لو الأرقام سالبة، الرتابة بتتكسر.
{{< /warning >}}

## كود

```python
def max_sum_fixed(items, k):
    if k <= 0 or k > len(items):
        return 0
    current = sum(items[:k])
    best = current
    for i in range(k, len(items)):
        current += items[i] - items[i - k]
        best = max(best, current)
    return best


def longest_unique_substring(text):
    seen = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        best = max(best, right - left + 1)
    return best


def min_window_sum(items, target):
    left = 0
    current = 0
    best = float("inf")
    for right in range(len(items)):
        current += items[right]
        while current >= target:
            best = min(best, right - left + 1)
            current -= items[left]
            left += 1
    return 0 if best == float("inf") else best


def count_at_most(items, limit):
    left = 0
    current = 0
    count = 0
    for right in range(len(items)):
        current += items[right]
        while current > limit:
            current -= items[left]
            left += 1
        count += right - left + 1
    return count


print(max_sum_fixed([1, 2, 3, 4, 5, 6], 3))
print(longest_unique_substring("abcabcbb"))
print(min_window_sum([2, 3, 1, 2, 4, 3], 7))
print(count_at_most([1, 2, 1], 3))
```

`longest_unique_substring` مش بتحرك `left` واحد واحد، بتنقله لمكان مباشر. نفس الفكرة، بس أسرع.

`count_at_most` بتعدّ كل الأجزاء اللي تحقق الشرط. كل نافذة جديدة بتضيف `right - left + 1` جزء.

## التعقيد

| المسألة | الوقت | الذاكرة |
|---|---|---|
| نافذة ثابتة | O(n) | O(1) |
| نافذة متغيرة | O(n) | O(1) أو O(k) |
| نافذة بعدّ | O(n) | O(1) |

بس `left` بيتحرك n مرة بالكتير في كل المسألة، مش في كل خطوة. عشان كده المجموع O(n)، مش O(n²).

{{< parsons name="l4-sliding-window-max-sum" />}}

## تمارين

**سهل:** احسب متوسط كل 3 عناصر متتاليين في مصفوفة.

**متوسط:** أطول جزء فيه على الأكثر عنصرين مختلفين.

**تحدي:** أصغر جزء بيحتوي كل الحروف المطلوبة (Minimum Window Substring).

{{< solution >}}

**سهل:** متوسط كل 3 عناصر متتاليين.

```python
import random
import time


def moving_average_naive(numbers, window):
    result = []
    for start in range(len(numbers) - window + 1):
        total = sum(numbers[start:start + window])
        result.append(total / window)
    return result


def moving_average_sliding(numbers, window):
    result = []
    current = sum(numbers[:window])
    result.append(current / window)
    for index in range(window, len(numbers)):
        current += numbers[index] - numbers[index - window]
        result.append(current / window)
    return result


sample = [1, 3, 5, 7, 9, 11]
print(moving_average_naive(sample, 3))
print(moving_average_sliding(sample, 3))
```

الناتج:
```text
[3.0, 5.0, 7.0, 9.0]
[3.0, 5.0, 7.0, 9.0]
```

**التحقق:** `(1+3+5)/3 = 3`، `(3+5+7)/3 = 5`، `(5+7+9)/3 = 7`، `(7+9+11)/3 = 9`. صح.

**الفرق في التعقيد:** النسخة الساذجة بتحسب المجموع من الأول لكل نافذة، `O(n × k)`. النسخة المنزلقة بتحتفظ بالمجموع، وبتضيف الجديد وتشيل القديم، `O(n)`.

**قياس على 20 ألف عنصر ونافذة 100:**

```python
random.seed(0)
large = [random.randint(1, 100) for _ in range(20000)]

start = time.perf_counter()
slow = moving_average_naive(large, 100)
slow_time = time.perf_counter() - start

start = time.perf_counter()
fast = moving_average_sliding(large, 100)
fast_time = time.perf_counter() - start

print(slow == fast)
print(round(slow_time, 4), round(fast_time, 5))
print(round(slow_time / fast_time, 1))
```

الناتج:
```text
True
0.0287 0.00321
8.9
```

**8.9 مرة أسرع.** الفرق بيكبر مع حجم النافذة: لو `k = 1000`، الفرق بيبقى ~90 مرة.

**إزاي المنزلقة بتشتغل؟** النافذة `[start, start + k - 1]`. لما تتحرك خطوة، بتشيل `numbers[start]` وتضيف `numbers[start + k]`. المجموع الجديد = القديم - الخارج + الداخل.

**متوسط:** أطول جزء فيه على الأكثر عنصرين مختلفين.

```python
from collections import defaultdict


def longest_two_distinct(text):
    counts = defaultdict(int)
    left = 0
    best = 0
    for right, character in enumerate(text):
        counts[character] += 1
        while len(counts) > 2:
            counts[text[left]] -= 1
            if counts[text[left]] == 0:
                del counts[text[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


for sample in ["eceba", "ccaabbb", "abcabcabc", "aa", "abcdef"]:
    print(sample, longest_two_distinct(sample))
```

الناتج:
```text
eceba 3
ccaabbb 5
abcabcabc 2
aa 2
abcdef 2
```

**التحقق:**

- `"eceba"`: `"ece"` (e,c) طول 3. صح.
- `"ccaabbb"`: `"aabbb"` (a,b) طول 5. صح.
- `"abcabcabc"`: أي جزئين متتاليين مختلفين، زي `"ab"`. طول 2. صح.
- `"aa"`: حرف واحد، طول 2.
- `"abcdef"`: `"ab"` طول 2. صح.

**المنطق:** `counts` بتحتفظ بعدد كل حرف في النافذة. لو عدد الحروف المختلفة زاد عن 2، بتضيّق النافذة من الشمال لحد ما يرجع 2. `best` بتسجل أطول نافذة شوفتها.

**ليه `while` مش `if`؟** لما تضيّق من الشمال، ممكن تحتاج تشيل أكتر من حرف لحد ما العدد يرجع 2. `if` بتشيل حرف واحد بس، وممكن تفضل 3 حروف.

**`del counts[text[left]]`** مهمة. من غيرها، الـ `len(counts)` هيفضل بيعدّ الحروف اللي عددها صفر، والشرط `> 2` هيفضل صح.

**التعقيد:** `O(n)` وقت، لأن كل حرف بيدخل النافذة مرة ويخرج مرة. `O(1)` ذاكرة (أقصى 26 حرف في الأبجدية الإنجليزية، أو 2 بس في النافذة).

**تحدي:** أصغر جزء بيحتوي كل الحروف المطلوبة (Minimum Window Substring).

```python
from collections import Counter


def minimum_window(text, target):
    required = Counter(target)
    missing = len(target)
    left = 0
    best = None
    for right, character in enumerate(text):
        if required[character] > 0:
            missing -= 1
        required[character] -= 1
        if missing == 0:
            while left < right and required[text[left]] < 0:
                required[text[left]] += 1
                left += 1
            if best is None or right - left + 1 < best[1] - best[0] + 1:
                best = (left, right)
            required[text[left]] += 1
            missing += 1
            left += 1
    if best is None:
        return ""
    return text[best[0]:best[1] + 1]


cases = [
    ("ADOBECODEBANC", "ABC"),
    ("a", "a"),
    ("a", "aa"),
    ("ab", "b"),
    ("aa", "aa"),
]

for text, target in cases:
    print(repr(text), repr(target), repr(minimum_window(text, target)))
```

الناتج:
```text
'ADOBECODEBANC' 'ABC' 'BANC'
'a' 'a' 'a'
'a' 'aa' ''
'ab' 'b' 'b'
'aa' 'aa' 'aa'
```

**التحقق:**

- `"ADOBECODEBANC"` و`"ABC"`: أصغر نافذة فيها `A` و`B` و`C` هي `"BANC"` (طول 4). `"ADOBEC"` أطول (6)، `"CODEBA"` أطول. صح.
- `"a"` و`"a"`: نفس الحرف. صح.
- `"a"` و`"aa"`: مستحيل، لأن النص فيه `a` واحدة بس. الناتج `""`. صح.
- `"ab"` و`"b"`: `"b"` كفاية. صح.
- `"aa"` و`"aa"`: محتاج `a` مرتين. `"aa"` كاملة. صح.

**إزاي بيشتغل؟**

- `required` بيسجل كل حرف في `target` وعدد مراته. الأعداد بتقل لما تشوف الحرف في النص.
- `missing` = عدد الحروف اللي لسه محتاجها (بعددها الكلي، مش أنواعها).
- لما `missing == 0`، عندك نافذة صالحة. بتضيّق من الشمال طالما `required[text[left]] < 0` (يعني الحرف ده موجود أكتر من اللازم، فمش محتاجه).
- بتسجل النافذة لو أصغر من اللي عندك.
- بعدين بتخرج حرف الشمال برة النافذة، وترجع `missing` لو الحرف ده كان مطلوب.

**الفرق بين `required[character] > 0` و`required[character] < 0`:**

- في الأول، لو `required[character] > 0`، معناها إننا لسه محتاجينه، فـ `missing` بتقل.
- في التضييق، لو `required[character] < 0`، معناها إننا عندنا **أكتر** من اللازم، فممكن نشيله.

**`required[text[left]] += 1` قبل ما تحرك `left`:** لأن الحرف ده كان في النافذة، ولما تخرجه، لازم ترجع عدّاده.

**التعقيد:** `O(n)` وقت، لأن كل حرف بيدخل ويخرج مرة واحدة. `O(k)` ذاكرة، حيث `k` عدد الحروف المختلفة في `target`.

**التحقق بالقوة الغاشمة:**

```python
def brute_force(text, target):
    from collections import Counter
    needed = Counter(target)
    best = ""
    for start in range(len(text)):
        for end in range(start + 1, len(text) + 1):
            window = text[start:end]
            available = Counter(window)
            if all(available[character] >= needed[character] for character in needed):
                if not best or len(window) < len(best):
                    best = window
    return best


print(brute_force("ADOBECODEBANC", "ABC"))
print(brute_force("a", "aa"))
```

الناتج `'BANC'` و`''`. مطابق.

**ملاحظة:** الـ sliding window بيشتغل هنا لأن الشرط **رتيب**: لو نافذة صالحة، أي نافذة أكبر منها صالحة برضه. عشان كده لما نضيّق، ما بنحتاجش نرجع لليمين تاني. لو الشرط مش رتيب (زي "مجموع النافذة = k بالظبط" مع أرقام سالبة)، الـ sliding window بيفشل.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تحليل بيانات السلاسل الزمنية (Moving Average).
- Rate Limiting: عدد الطلبات في آخر دقيقة.
- تحليل النصوص: أطول تكرار، أنماط.
- مراقبة الشبكة: نافذة أخطاء.
- تحليل مالي: نافذة أسعار.
- ضغط البيانات.

{{< bit state="thinking" >}}
سؤال يفرّقك: إزاي تعرف إن المسألة نافذة مش مؤشرين عاديين؟ اسأل: «هل السؤال عن جزء متصل، ولا عن أي عنصرين؟» لو متصل، نافذة. لو أي عنصرين، مؤشرين. الفرق ده بيحدد شكل الحل من الأول.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="1">
<p class="quiz__question">النافذة المنزلقة بتشتغل على إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sw1" value="1"><span>جزء متصل من البيانات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sw1" value="2"><span>أي عنصرين</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sw1" value="3"><span>العناصر المرتبة فقط</span></label>
</div>
<p class="quiz__explain">Subarray أو Substring.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">تعقيد النافذة المتغيرة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sw2" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sw2" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sw2" value="3"><span>O(n)</span></label>
</div>
<p class="quiz__explain">كل مؤشر بيتحرك n مرة بالكتير.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">في النافذة الثابتة، بتحدّث المجموع إزاي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sw3" value="1"><span>تجمع من الأول كل مرة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sw3" value="2"><span>تضيف الجديد وتشيل القديم</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sw3" value="3"><span>تستخدم Stack</span></label>
</div>
<p class="quiz__explain">O(1) لكل حركة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إمتى النافذة بتفشل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sw4" value="1"><span>لما الأرقام سالبة والشرط مش رتيب</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sw4" value="2"><span>لما البيانات نص</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sw4" value="3"><span>لما البيانات كبيرة</span></label>
</div>
<p class="quiz__explain">الرتابة بتتكسر.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`longest_unique_substring` بتحرك `left` لأين؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sw5" value="1"><span>دائماً واحد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sw5" value="2"><span>للآخر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sw5" value="3"><span>بعد آخر ظهور للحرف</span></label>
</div>
<p class="quiz__explain">نقلة مباشرة بدل التحرك خطوة خطوة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: محلل سلاسل" >}}
اعمل برنامج بيحلل سلاسل زمنية (أسعار، زوار، أخطاء) بنوافذ.

**معايير النجاح:**
- متوسط متحرك لعرض 7 و30.
- أطول فترة كل قيمها فوق حد معين.
- أصغر نافذة فيها قيمة مطلوبة.
- رسم نصي للبيانات مع النافذة.

**تحدي إضافي:** ضيف عدّاد نوافذ فيها على الأكثر K قيمة سلبية.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تلاقي أطول جزء بدون حروف متكررة؟

**الإجابة:** نافذة متغيرة + Hash للظهور الأخير. `right` بيلف، ولو الحرف ظهر جوه النافذة، `left` بيروح بعد آخر ظهور ليه. الطول الأكبر هو `right - left + 1`.

اللي بيفرّقك: إنك تفرّق بين «ظهر قبل كده» و«ظهر جوه النافذة الحالية». لو ظهر برة، مش مشكلة، ومش لازم تحرك `left`.
{{< /interview >}}

{{< summary >}}
- النافذة = جزء متصل، والمؤشرين بيمثلوا حدودها.
- ثابتة لعرض معروف، متغيرة للشرط.
- O(n) لأن كل مؤشر بيتحرك مرة.
- الأرقام السالبة بتكسر الرتابة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتبص على الشارع من شباك عربية. الشباك بيفضل بنفس العرض، والعربية بتتحرك. بدل ما تبص على الشارع كله من الأول، بتشيل اللي وراك وتضيف اللي قدامك. النافذة كده: حركة صغيرة بدل مراجعة كاملة.
{{< /again >}}

{{< grandma >}}
زي ما تقيس سكر الشاي: مش بتدوق كل معلقة من الأول، بتشيل شوية وتضيف شوية. الذوق اتظبط بالحركة الصغيرة.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [CP-Algorithms](https://cp-algorithms.com/) — خوارزميات المسابقات
- [CSES Problem Set](https://cses.fi/problemset/) — مسائل متدرجة للمذاكرة
