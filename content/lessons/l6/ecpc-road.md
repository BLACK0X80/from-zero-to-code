---
title: "طريق ECPC"
level: "L6"
weight: 10
date: 2026-07-19
tags: ["career", "competitive"]
description: "ECPC مسابقة البرمجة المصرية. مش للعباقرة بس. هي طريق طويل، وله خريطة، وكل خطوة فيه بتعلمك حاجة تنفع في الشغل."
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
