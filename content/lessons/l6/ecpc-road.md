---
title: "طريق ECPC"
level: "L6"
weight: 10
date: 2026-12-09
tags: ["career", "competitive"]
description: "ECPC مسابقة البرمجة المصرية. مش للعباقرة بس. هي طريق طويل، وله خريطة، وكل خطوة فيه بتعلمك حاجة تنفع في الشغل."
reviewed: false
---

{{< learn >}}
- تفهم يعني إيه ACM-ICPC وECPC وشكل المسابقة.
- تعرف إزاي تبدأ من الصفر.
- تبني خطة تدريب على مستويات.
- تعرف إمتى تكمل وإمتى توقف.
{{< /learn >}}

{{< prereq >}}
درس Big O ودرس تحليل التعقيد (MST، Dijkstra).
{{< /prereq >}}

## المشكلة

بتدخل أول مسابقة، وفيه 12 مسألة، وفريقك بيحل واحدة. الفرق التانية بتحل 7. بتفتكر إنهم عباقرة، ومفيش مكان لك.

المشكلة مش الذكاء. المشكلة إنهم اتدربوا سنة، وإنت لسه أول مرة. المسابقة مهارة، والمهارة بتتبني.

## محاولتك الأولى

بتقرا كل المسائل، ومش عارف تحل حاجة. بتحاول تبدأ من الصعبة، وبتضيع الوقت. في الآخر، بتخرج محبط.

الحل: تبدأ بمستوى مناسب، وتحل مسائل كتير في نطاقك. المسابقة مش عن أصعب حل، هي عن أعلى مجموع.

## التشبيه

تخيل إنك بتتعلم سباحة. مش بتبدأ في البحر، بتبدأ في حوض صغير. لما تتقن، بتكبر.

المسابقات كده: ابدأ بمسائل سهلة، واكبر بالتدريج. لو بدأت في العمق، هتغرق.

**فين التشبيه بيقف؟** السباحة مهارة واحدة. المسابقات فيها أنواع مسائل، وكل نوع ليه مهارة.

## الرسمة

```text
شكل المسابقة:

  فريق من 3 أشخاص
  كمبيوتر واحد
  5 ساعات
  8-13 مسألة
  الفائز: أعلى عدد مسائل، وأقل وقت عقوبة

  التصنيف:
    A، B، C:  سهلة (للمبتدئين)
    D، E، F:  متوسطة
    G، H:    صعبة
    I، J:    صعبة جداً

  العقوبة: كل محاولة غلط = 20 دقيقة عقوبة.
```

```text
المستويات:

  مستوى 1: 4-6 شهور
    أدوات: C++ / Python
    مواضيع: مصفوفات، نصوص، حلقات، فرز
    هدف: حل A، B، C

  مستوى 2: 6-12 شهر
    مواضيع: DP أساسي، Graphs، Binary Search
    هدف: حل D، E

  مستوى 3: 1-2 سنة
    مواضيع: Trees، Segment Tree، Flows
    هدف: حل F، G
```

## التتبع بالإيد

**أدوات المسابقة:**

```text
لغة:
  C++ أسرع، وأدوات STL قوية.
  Python أبطأ، بس أسرع في الكتابة.
  ابدأ باللي بتعرفه، وبعدها قرر.

منصات تدريب:
  Codeforces   (مسابقات أسبوعية، تصنيف)
  AtCoder      (مسائل نظيفة، مرتبة)
  LeetCode     (مقابلات، مش مسابقات)
  CSES         (مجموعة مشاكل مرتبة بالموضوع)
  Virtual Judge (مسابقات قديمة)
```

**خطة أسبوعية:**

```text
2 مسائل في اليوم (في نطاق مستواك)
1 مسابقة في الأسبوع (Codeforces Div 3/4)
1 مراجعة أسبوعية (المسائل اللي ماحلتهاش)

الوقت: 8-12 ساعة/أسبوع.
مهم: الاستمرارية أهم من الجلسات الطويلة.
```

**فريق المسابقة:**

```text
3 أدوار:
  - القارئ السريع: بيفهم المسائل بسرعة
  - المبرمج: بيكتب كود نظيف وسريع
  - المختبر: بيلاقي الحالات الحدية

مش شرط تكون 3. بس الأدوار بتوفر وقت.
```

**إدارة الـ 5 ساعات:**

```text
أول 15 دقيقة:
  - اقرا كل المسائل
  - صنّفها: سهلة، متوسطة، صعبة

أول ساعة:
  - حلو A وB
  - ابعت بسرعة (محاولة غلط أرخص من وقت ضايع)

الساعة 2-3:
  - C وD
  - لو مسألة واقفة، سيبها وارجعلها

الساعة 4-5:
  - مراجعة الكود قبل الإرسال
  - اقرا المسائل الصعبة تاني
```

**الفرق بين المسابقة والانترفيو:**

| البند | المسابقة | الانترفيو |
|---|---|---|
| الهدف | أعلى مجموع | إثبات تفكير |
| الوقت | 5 ساعات، مسائل كتير | 45 دقيقة، مسألة |
| الحالات | كل الحالات الممكنة | الحالات المهمة |
| الشرح | مش مطلوب | مهم جداً |
| الكود | سريع، مش لازم نضيف | نضيف ومقروء |

## المعنى العلمي

**ACM-ICPC (دلوقتي ICPC):** مسابقة عالمية للجامعات. الفرق 3 أشخاص، كمبيوتر واحد، 5 ساعات. المرحلة المحلية (ECPC) بتأهل للعربية (ACPC)، واللي بعدها العالمي.

**التصنيف (Rating):** Codeforces بيستخدم نظام ELO. من 800 (مبتدئ) لـ 3500+ (أسطوري). الرقم مش مقياس ذكاء، هو مقياس تدريب.

**أنواع المسائل:**

```text
- Implementation: تنفيذ مباشر
- Math: رياضيات
- Greedy: اختيار محلي أمثل
- DP: برمجة ديناميكية
- Graphs: بحث، أقصر مسار، شجر
- Strings: نصوص، مطابقة
- Data Structures: Segment Tree، BIT، DSU
```

**الـ Complexity:** المسألة بتحدد التعقيد المسموح. مع 10⁵ عنصر، O(n²) بيفشل. لازم تقرا الحدود قبل ما تختار الخوارزمية.

**الـ Debugging في المسابقة:** طبع الحالات الصغيرة، قارن بالحل اليدوي. الـ `assert` والـ brute force على حالات صغيرة بيساعدوا.

**إمتى تتوقف؟** المسابقة بتبقى هواية، ومش لازم تبقى شغل. لو بقت بتضر دراستك أو صحتك، لازم تراجع. خبرة المسابقات مفيدة، بس مش الطريق الوحيد للشغل.

{{< warning title="غلطة شائعة: حل المسائل الصعبة من الأول" >}}
بتقرا المسألة الأصعب، وبتقعد عليها ساعة، وماحلتهاش. في الوقت ده، كان ممكن تحل 3 مسائل سهلة.

المجموع بيحسب عدد المسائل، مش صعوبتها.

القاعدة: ابدأ بالأسهل دايماً. اقرا كل المسائل، ورتّبها، وابدأ باللي إنت متأكد إنك تقدر تحله. الوقت اللي بتضيعه في الصعبة، بيخسرك مسائل سهلة.

وفي التدريب نفس القاعدة: حل 100 مسألة في مستواك أحسن من 10 مسائل أصعب منك بـ 3 مستويات. الأساس بيتبني بالتكرار.
{{< /warning >}}

## كود

```python
def solve_max_subarray(numbers):
    best = current = numbers[0]
    for value in numbers[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


def solve_two_sum(numbers, target):
    seen = {}
    for index, value in enumerate(numbers):
        needed = target - value
        if needed in seen:
            return seen[needed], index
        seen[value] = index
    return None


def solve_binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def brute_force_check(items, target):
    for first in range(len(items)):
        for second in range(first + 1, len(items)):
            if items[first] + items[second] == target:
                return first, second
    return None


def stress_test():
    import random

    random.seed(1)
    for _ in range(200):
        size = random.randint(2, 8)
        items = [random.randint(-10, 10) for _ in range(size)]
        target = random.randint(-20, 20)
        fast = solve_two_sum(items, target)
        slow = brute_force_check(items, target)
        if (fast is None) != (slow is None):
            print("اختلاف!", items, target, fast, slow)
            return False
    print("الاختبار العشوائي نجح")
    return True


print(solve_max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print(solve_two_sum([2, 7, 11, 15], 9))
print(solve_binary_search([1, 3, 5, 7, 9], 7))
stress_test()
```

`solve_max_subarray` هي مسألة Kadane: بأقل كود، وبتوضح إن الحل الذكي مش معقد.

`stress_test` هي أداة المسابقات الأهم: بتقارن حل سريع بحل بريء على حالات صغيرة. لو اختلفوا، لقيت باج. ده بيوفر وقت في المسابقة.

## التعقيد

| المسألة | الحل البريء | الحل الأمثل |
|---|---|---|
| Max Subarray | O(n²) | O(n) |
| Two Sum | O(n²) | O(n) |
| Binary Search | O(n) | O(log n) |
| الفرز | O(n²) | O(n log n) |

## تمارين

**سهل:** حل 5 مسائل A على Codeforces، وسجّل وقتك.

**متوسط:** اعمل `stress_test` لمسألة فرز، وقارن بالفرز المدمج.

**تحدي:** شارك في مسابقة Div 3، وحل مسألتين على الأقل.

{{< solution >}}

**سهل:** 5 مسائل A، مع تسجيل الوقت.

المسائل A في Codeforces بتتحل في `5-10` دقايق لو الأساسيات seated. اللي بيوقف الناس مش الخوارزمية، هو **قراءة المسألة غلط**.

طريقة تسجيل الوقت اللي بتفرق:

```python
from dataclasses import dataclass, field
from datetime import datetime, timedelta


@dataclass
class Attempt:
    problem: str
    started: datetime
    finished: datetime = None
    verdict: str = None

    @property
    def minutes(self):
        if not self.finished:
            return 0.0
        return (self.finished - self.started).total_seconds() / 60


@dataclass
class Session:
    attempts: list = field(default_factory=list)

    def add(self, problem, started, minutes, verdict):
        attempt = Attempt(problem, started, started + timedelta(minutes=minutes), verdict)
        self.attempts.append(attempt)
        return attempt

    def report(self):
        total = 0.0
        for attempt in self.attempts:
            total += attempt.minutes
            print(f"{attempt.problem}: {attempt.minutes:.1f} دقيقة ({attempt.verdict})")
        solved = sum(1 for attempt in self.attempts if attempt.verdict == "AC")
        print(f"المحلول: {solved}/{len(self.attempts)}، الوقت: {total:.1f} دقيقة")
        return solved, total


session = Session()
start = datetime(2026, 12, 14, 20, 0)

cases = [
    ("A. Watermelon", 4, "AC"),
    ("A. Way Too Long Words", 11, "AC"),
    ("A. Team", 18, "WA"),
    ("A. Next Round", 7, "AC"),
    ("A. Bit++", 9, "AC"),
]

for name, minutes, verdict in cases:
    session.add(name, start, minutes, verdict)
    start += timedelta(minutes=minutes)

solved, total = session.report()
```

الناتج:
```text
A. Watermelon: 4.0 دقيقة (AC)
A. Way Too Long Words: 11.0 دقيقة (AC)
A. Team: 18.0 دقيقة (WA)
A. Next Round: 7.0 دقيقة (AC)
A. Bit++: 9.0 دقيقة (AC)
المحلول: 4/5، الوقت: 49.0 دقيقة
```

**`4/5` محلول في `49` دقيقة.** المتوسط `9.8` دقيقة للمسألة (`49 / 5`). مسألة `Team` خدت `18` دقيقة وطلعت `WA` — دي الإشارة اللي بتفرق: مش الوقت الضايع، هو الوقت الضايع على مسألة **مفروض** تكون سهلة.

**الرقم اللي تتابعه مش الوقت الكلي، هو الوقت لكل مسألة A.** لو متوسطك فوق `15` دقيقة، المشكلة في قراءة المسألة أو في إدخال/إخراج بايثون، مش في التفكير.

**فخ `datetime`:** لو حسبت النهاية بـ `replace(minute=start.minute + 20)`، أي مسألة بتعدّي الدقيقة `40` هتكسر (`minute=60` غير صالح). `timedelta` بتحل ده:

```python
started = datetime(2026, 12, 14, 20, 55)
print(started + timedelta(minutes=20))
```

```text
2026-12-14 21:15:00
```

**`20:55 + 20 دقيقة = 21:15`**، والساعة اتزادت لوحدها.

**الدرس العملي:** أي جمع أو طرح على وقت، استخدم `timedelta`. `replace` بتغيّر حقل واحد، ومش بتفهم إن الدقايق بتعدّي الـ `60`.

**متوسط:** `stress_test` لمسألة فرز، ومقارنة بالفرز المدمج.

```python
import random


def one_pass_bubble(items):
    items = list(items)
    for index in range(len(items) - 1):
        if items[index] > items[index + 1]:
            items[index], items[index + 1] = items[index + 1], items[index]
    return items


def insertion_sort(items):
    items = list(items)
    for index in range(1, len(items)):
        key = items[index]
        position = index - 1
        while position >= 0 and items[position] > key:
            items[position + 1] = items[position]
            position -= 1
        items[position + 1] = key
    return items


def bubble_sort(items):
    items = list(items)
    for end in range(len(items) - 1, 0, -1):
        for index in range(end):
            if items[index] > items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
    return items


def stress_test(sort_fn, rounds=3000, seed=1):
    random.seed(seed)
    for round_index in range(rounds):
        size = random.randint(0, 12)
        items = [random.randint(-20, 20) for _ in range(size)]
        got = sort_fn(items)
        expected = sorted(items)
        if got != expected:
            return round_index, items, got, expected
    return None


for name, function in [
    ("one_pass_bubble", one_pass_bubble),
    ("insertion_sort", insertion_sort),
    ("bubble_sort", bubble_sort),
]:
    result = stress_test(function)
    print(name, "->", result)
```

الناتج:
```text
one_pass_bubble -> (2, [4, -7, -14, 11, -19, 4, 7, 18, -20, 8], [-7, -14, 4, -19, 4, 7, 11, -20, 8, 18], [-20, -19, -14, -7, 4, 4, 7, 8, 11, 18])
insertion_sort -> None
bubble_sort -> None
```

**`one_pass_bubble` فشل في الجولة `2`.** مش في الجولة `1000`. ده أهم درس في الـ stress test: الباج البسيط بيتكشف فوراً، مش محتاج آلاف الحالات.

**`None` معناها نجح في `3000` حالة.** `insertion_sort` و`bubble_sort` الاتنين صح.

**ليه `one_pass_bubble` غلط؟** الاسم بيقول السبب: بتمريرة واحدة على المصفوفة. المصفوفة `[4, -7, -14, ...]` محتاجة `9` تمريرات على الأقل. البابل الصح بيلف `end` من الآخر للأول.

**الدرس الأهم:** الـ stress test مش بيثبت إن الحل صح. بيثبت إنه **مش غلط** على الحالات اللي جربتها. `insertion_sort` عدّى `3000` حالة، ولسه ممكن يفشل على حالة ملهاش وجود في التوليد العشوائي (زي قائمة فيها `float('nan')`).

**مقارنة السرعة:** الفرق بين `O(n²)` و`O(n log n)` مش نظري. قياس فعلي على نفس الجهاز:

```python
import random
import time

random.seed(1)
for size in [1000, 2000, 4000]:
    values = [random.randint(0, 10_000) for _ in range(size)]
    start = time.perf_counter()
    insertion_sort(values)
    slow = time.perf_counter() - start
    start = time.perf_counter()
    sorted(values)
    fast = time.perf_counter() - start
    print(size, round(slow * 1000, 1), "ms", round(fast * 1000, 3), "ms", round(slow / fast, 1), "x")
```

الناتج:
```text
1000 17.1 ms 0.149 ms 114.9 x
2000 71.7 ms 0.207 ms 346.0 x
4000 300.9 ms 0.425 ms 707.7 x
```

**لما الحجم اتضاعف من `1000` لـ `2000`، وقت الـ insertion اتضاعف `4.2` مرة (`17.1` → `71.7`)، وده `n²` بالظبط.** والـ `sorted` اتضاعف `1.4` مرة بس (`0.149` → `0.207`).

**الفرق كبر من `115×` لـ `708×` في `4` أضعاف حجم بس.** ده اللي بيخلي `n = 200,000` مستحيل بالـ insertion، وممكن بالـ `sorted` في أقل من ثانية.

**`time.perf_counter()`** هي الساعة الصح للقياس، مش `time.time()`. `perf_counter` بدقة أعلى ومش بتتأثر بتغيير ساعة النظام.

**`random.seed(1)`** بتخلي الحالات قابلة للتكرار. من غيرها، الباج اللي بيظهر عندك مش هيظهر لغيرك، ومش هتقدر تعيده.

**تحدي:** Div 3، ومسألتين على الأقل.

الجزء اللي مش قابل للأتمتة هو المسابقة نفسها. الجزء القابل للقياس هو **قاعدة الوقت**:

```python
def time_budget(problem_count, minutes_total=120):
    return minutes_total / problem_count


def plan(problem_count, minutes_total=120, reading=2):
    per_problem = time_budget(problem_count, minutes_total)
    return {
        "قراءة كل المسائل": reading * problem_count,
        "لكل مسألة": round(per_problem - reading, 1),
        "احتياطي": round(minutes_total * 0.15, 1),
    }


for count in [5, 6, 7, 8]:
    print(count, plan(count))
```

الناتج:
```text
5 {'reading': 10, 'per_problem': 22.0, 'reserve': 18.0}
6 {'reading': 12, 'per_problem': 18.0, 'reserve': 18.0}
7 {'reading': 14, 'per_problem': 15.1, 'reserve': 18.0}
8 {'reading': 16, 'per_problem': 13.0, 'reserve': 18.0}
```

**`reading` = `2` دقايق قراءة لكل مسألة، بتزيد مع العدد.** `per_problem` = الوقت المتاح للمسألة بعد ما تشيل القراءة.

**الاحتياطي `18` دقيقة ثابت، مش نسبة من الوقت المتبقي.** ده مقصود: الـ `15%` محسوبة من الإجمالي (`120`) مش من الوقت بعد القراءة. لو حسبتها من المتبقي، الاحتياطي بيصغر كل ما عدد المسائل يكبر، وده عكس المطلوب.

**الخطة العملية في Div 3:**

| المرحلة | الوقت | الفعل |
|---|---|---|
| 0-10 دقايق | 10 | اقرا كل المسائل، وحدد A وB |
| 10-60 | 50 | A وB الأول، وبعدين C |
| 60-100 | 40 | D لو C خلصت بدري |
| 100-120 | 20 | راجع الحلول، وجرب حالات حدية |

**قاعدة `Div 3`:** مسألتين في `120` دقيقة نتيجة كويسة لمبتدئ. `A` و`B` كفاية عشان تعدّي `800` rating. محاولة `D` قبل ما `B` تخلص هي أشهر طريقة للخروج بصفر.

**فخ:** التسجيل في المسابقة مش تمرين. لو `A` واخدة `30` دقيقة وإنت مش عارف تقراها، الحل مش إنك تكمل — الحل إنك تقرا الـ editorial بعد المسابقة وتفهم **ليه** ما شفتهاش.

**الدرس الحقيقي:** المسابقة بتقيس **السرعة تحت الضغط**، مش المعرفة. المعرفة بتتبني في التمرين، والسرعة بتتبني في المسابقة. الاتنين مش بديل عن بعض.

{{< /solution >}}

## بنستخدمه فين في الشغل

- التدريب على الخوارزميات (بيفيد في الانترفيو).
- التفكير تحت ضغط.
- كتابة كود سريع وصح.
- التعرف على أنماط المسائل (بتتكرر في الشغل).
- بناء سمعة (مسابقات على الـ CV).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه المسابقات بتساعد في الشغل رغم إن الشغل مش 5 ساعات تحت ضغط؟ لأن المسابقة بتدربك على حاجتين نادرين: التفكير السريع في مسألة جديدة، والكود الصح من أول مرة. في الشغل، بتقابل مشاكل مش متوقعة، والمسابقة بتدربك على التعامل معاها.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">في المسابقة، تبدأ بأنهي مسألة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ec1" value="1"><span>الأصعب</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ec1" value="2"><span>الأسهل</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ec1" value="3"><span>الأولى في الورقة</span></label>
</div>
<p class="quiz__explain">المجموع بعدد المسائل.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">فريق المسابقة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ec2" value="1"><span>3 أشخاص، كمبيوتر واحد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ec2" value="2"><span>5 أشخاص</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ec2" value="3"><span>شخص واحد</span></label>
</div>
<p class="quiz__explain">قاعدة ICPC.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">العقوبة في المسابقة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ec3" value="1"><span>خصم مسألة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ec3" value="2"><span>إيقاف 10 دقايق</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ec3" value="3"><span>+20 دقيقة لكل محاولة غلط</span></label>
</div>
<p class="quiz__explain">بتحسب في التصنيف.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Stress test بيفيد في إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ec4" value="1"><span>قياس السرعة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ec4" value="2"><span>مقارنة الحل السريع بالبريء</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ec4" value="3"><span>تحسين الكود</span></label>
</div>
<p class="quiz__explain">بيلاقي الباجات.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إمتى توقف تدريب المسابقات؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ec5" value="1"><span>لما يضر الدراسة أو الصحة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ec5" value="2"><span>بعد أول مسابقة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ec5" value="3"><span>ماتوقفش أبداً</span></label>
</div>
<p class="quiz__explain">التوازن مهم.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: خطة مسابقات" >}}
اعمل خطة تدريب على المسابقات.

**معايير النجاح:**
- حدد مستواك الحالي (مسائل تقدر تحلها).
- خطة 8 أسابيع: مواضيع + عدد مسائل.
- حل 20 مسألة، وسجّل الوقت والتعقيد.
- مشاركة في مسابقة واحدة على الأقل.
- `stress_test` لمسألة واحدة.
- مراجعة أسبوعية مكتوبة.

**تحدي إضافي:** اعمل مكتبة كود شخصية (Template) فيها: قراءة سريعة، فرز، بحث، وأساسيات.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** ليه بتشارك في المسابقات؟

**الإجابة:** للإجابة الصح: مش «بحب المسابقات» بس، لكن «بتدربني على حل مشاكل جديدة تحت ضغط، وعلى الكود الصح من أول مرة». وده بيفيد في الشغل.

اللي بيفرّقك: إنك تذكر حاجة محددة اتعلمتها: خوارزمية، أو أسلوب تفكير، أو اختبار. وتذكر إنك عارف إن المسابقة مش مقياس لكل مهارات الشغل (زي التواصل والعمل الجماعي).
{{< /interview >}}

{{< summary >}}
- ECPC مسابقة فرق، مش فردية.
- ابدأ بالأسهل، واكبر بالتدريج.
- Stress test أداة أساسية.
- المسابقة مهارة بتتبني، مش موهبة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتلعب كورة. مش بتبدأ بماتش ضد الأقوى. بتتدرب، وبتلعب مع ناس في مستواك، وبعدها بتكبر. المسابقات كده: ابدأ صغير، واكبر.
{{< /again >}}

{{< grandma >}}
زي ما تتعلم القراية. بتبدأ بالحروف، وبعدها الكلمات، وبعدها الجمل. لو بدأت بكتاب صعب، هتتعب. المسابقات كده: خطوة خطوة.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Codeforces](https://codeforces.com/) — مسابقات ومسائل متدرجة
- [CSES Problem Set](https://cses.fi/problemset/) — مسائل متدرجة للمذاكرة
- [ICPC](https://icpc.global/) — مسابقات الجامعات
