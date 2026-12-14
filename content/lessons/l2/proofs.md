---
title: "الإثبات: إزاي تتأكد إنك صح"
level: "L2"
weight: 6
date: 2026-12-09
tags: ["math", "proof"]
description: "الإثبات مش رفاهية أكاديمية. هو الطريقة الوحيدة اللي تعرف بيها إن الكود بتاعك شغال لكل الحالات، مش للحالات اللي جربتها."
reviewed: false
---

{{< learn >}}
- تفرّق بين مثال وإثبات.
- تستخدم الإثبات المباشر والبرهان بالتناقض.
- تعرف إمتى يكفي مثال مضاد لنفي حاجة.
- تكتب إثبات بسيط بشكل منظم.
{{< /learn >}}

{{< prereq >}}
درس المنطق ودرس العلاقات والدوال.
{{< /prereq >}}

## المشكلة

جرّبت دالتك على 10 مدخلات، وكلهم طلعوا صح. بنيت عليها شغل، وبعد أسبوع اكتشفت إنها بتفشل على مدخل معين.

المشكلة إن التجربة بتثبت وجود حالة، مش بتثبت إن كل الحالات صح. الإثبات هو اللي بيثبت العموم.

## محاولتك الأولى

بتقول «جربت كتير ومحصلش مشكلة، يبقى صح». ده اسمه **الإيمان بالتجربة**، وهو مش إثبات.

في المقابل، **مثال واحد مضاد** بيكفي لنفي أي ادعاء. لو قلت «كل الأعداد الفردية أولية»، الرقم 9 بيكفي لنفي الادعاء.

## التشبيه

تخيل إنك بتقول «كل البيوت في الشارع ليها باب أحمر». لو مشيت على 10 بيوت وشفت أحمر، ده مش إثبات. لو لقيت بيت واحد بلون تاني، ده نفي قاطع.

الإثبات هو إنك تقرا مخطط الشارع وتلاقي إن القرار الرسمي بيلزم كل البيوت.

**فين التشبيه بيقف؟**في الرياضيات مفيش «قرار رسمي»، في قواعد منطقية بتشتغل من المسلمات.

## الرسمة

```text
ادعاء: كل عدد زوجي مجموعه زوجي

إثبات مباشر:
  خد أي عددين زوجيين: a = 2m, b = 2n
  a + b = 2m + 2n = 2(m+n)
  2(m+n) عدد زوجي
  يبقى المجموع زوجي دايماً.  ∎

نفي:
  ادعاء: كل الأعداد الفردية أولية
  مثال مضاد: 9 (فردي، 9 = 3×3)
  يبقى الادعاء غلط.
```

## التتبع بالإيد

**النوع الأول: الإثبات المباشر.**

ادعاء: مجموع أي عددين فرديين زوجي.

```text
a = 2m + 1
b = 2n + 1
a + b = 2m + 2n + 2 = 2(m + n + 1)
```

`2 × (أي عدد)` زوجي. يبقى المجموع زوجي. خلص.

**النوع التاني: البرهان بالتناقض (Contradiction).**

ادعاء: `√2` عدد غير نسبي.

```text
افترض العكس: √2 = p/q، و p/q في أبسط صورة
2 = p²/q²
2q² = p²
يبقى p² زوجي، يبقى p زوجي، يبقى p = 2k
2q² = 4k²
q² = 2k²
يبقى q² زوجي، يبقى q زوجي
```

لو p وq الاتنين زوجيين، يبقى الكسر مش في أبسط صورة. تناقض. يبقى الافتراض غلط.

**النوع التالت: الإثبات بالحالات.**

ادعاء: `n² + n` زوجي لأي عدد صحيح n.

```text
لو n زوجي: n² زوجي + n زوجي = زوجي
لو n فردي: n² فردي + n فردي = زوجي
```

الحالتين بيغطوا كل الأعداد. خلص.

## المعنى العلمي

الإثبات في الرياضيات هو سلسلة من الاستنتاجات، كل واحدة بتتبع من اللي قبلها بقاعدة منطقية.

الأدوات الأساسية:

| الأداة | بتستخدم إمتى |
|---|---|
| إثبات مباشر | لو تقدر توصل للنتيجة بالجبر |
| تناقض | لو نفي الادعاء بيؤدي لحاجة مستحيلة |
| حالات | لو المدخلات بتنقسم لمجموعات |
| استقراء | لو الادعاء على الأعداد الطبيعية |
| مثال مضاد | لنفي ادعاء (مش لإثباته) |

في علوم الكمبيوتر، الإثبات بيتحول لـ **Formal Verification**: أدوات بتثبت إن البرنامج بيتصرف صح. أدوات زي TLA+ وCoq بتستخدمها شركات زي AWS وIntel في الأنظمة الحرجة.

في الممارسة اليومية، أقرب حاجة للإثبات هي **Property-Based Testing**: بدل ما تجرب 10 أمثلة، بتحدد خاصية وتولّد مئات المدخلات تلقائياً وتتحقق.

```python
from hypothesis import given, strategies as st

@given(st.integers(), st.integers())
def test_add_commutative(a, b):
    assert a + b == b + a
```

{{< warning title="غلطة شائعة: أمثلة كتير = إثبات" >}}
جربت دالة على 1000 مدخل وكلهم صح. ده **دليل** قوي، مش إثبات.

في اختبار البرمجيات، ده مقبول لأنك مش بتثبت رياضياً، إنت بتقلل احتمال الخطأ. لكن في المسائل الرياضية وفي الخوارزميات، لازم تميّز بين الاثنين.

وفي الانترفيو، لو قالك «أثبت إن الحل صح»، الأمثلة مش إجابة.
{{< /warning >}}

## كود

```python
def is_even(n):
    return n % 2 == 0

def claim_sum_of_evens(a, b):
    assert is_even(a) and is_even(b)
    return is_even(a + b)

def find_counterexample(claim, limit):
    for n in range(2, limit):
        if not claim(n):
            return n
    return None

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

bad = find_counterexample(lambda n: is_prime(n) or n % 2 == 0, 50)
print("المثال المضاد:", bad)
```

`find_counterexample` بتدوّر على أول حالة بتكسر الادعاء. ده أسلوب عملي: بدل ما تثبت، دوّر على النقيض. لو مالقيتوش، عندك ثقة معقولة.

## التعقيد

التحقق من ادعاء على مدى n بياخد **O(n)**. التحقق من ادعاء على كل الأعداد مستحيل بالقوة الغاشمة، ومحتاج إثبات رياضي.

عشان كده في الخوارزميات بنستخدم **Invariants** (ثوابت) وإثباتات، مش تجربة.

## تمارين

**سهل:** أثبت إن مجموع عدد زوجي وعدد فردي فردي.

**متوسط:** أثبت بالتناقض إن مفيش أكبر عدد أولي، أو استخدم حجة إقليدس.

**تحدي:** خد دالة من مشروعك، حدد خاصية (زي إن الطول بيفضل زي ما هو بعد الترتيب)، واكتب Property-Based Test.

{{< solution >}}

**سهل:** أي عدد زوجي شكله `2k`، وأي عدد فردي شكله `2m+1`، حيث `k` و`m` أعداد صحيحة.

```text
زوجي + فردي = 2k + (2m + 1)
            = 2k + 2m + 1
            = 2(k + m) + 1
```

و`2(k+m)+1` شكله شكل العدد الفردي بالظبط (ضعف عدد صحيح زائد 1)، فهو فردي. البرهان تم.

```python
def check(limit=1000):
    for even in range(0, limit, 2):
        for odd in range(1, limit, 2):
            if (even + odd) % 2 != 1:
                return False, even, odd
    return True, None, None


print(check())
```

الناتج `(True, None, None)`، يعني مفيش حالة واحدة خالفت في نطاق الألف.

البرهان مش محتاج الكود، بس الكود بيديك ثقة إنك مش غلطان في الفهم. الفرق مهم: الكود بيختبر حالات محدودة، والبرهان بيغطي كل الأعداد. عشان كده الرياضيات أقوى من الاختبار.

**متوسط:** إثبات إن مفيش أكبر عدد أولي، بحجة إقليدس.

**البرهان بالتناقض:** افترض إن فيه عدد نهائي من الأعداد الأولية، وسمّيهم `p₁, p₂, ..., pₙ`، وإن `pₙ` هو الأكبر.

كوّن الرقم:

```text
N = p₁ × p₂ × ... × pₙ + 1
```

دلوقتي `N` أكبر من `pₙ` (لأنه حاصل ضرب كل الأعداد الأولية زائد 1)، فلو كان `N` أولي، يبقى فيه عدد أولي أكبر من `pₙ`، وده يناقض الافتراض.

ولو `N` مش أولي، يبقى ليه قاسم أولي `p`. بس `p` لازم يكون واحد من `p₁...pₙ` (لأن دي كل الأعداد الأولية المفترضة). ولو `p` بيقسم `N`، وبيقسم حاصل الضرب `p₁ × ... × pₙ` كمان، يبقى بيقسم الفرق بينهم، والفرق هو `1`. مفيش عدد أولي بيقسم `1`، فتناقض.

فالافتراض غلط، والأعداد الأولية لا نهائية.

```python
def first_primes_after(value):
    candidate = value + 1
    while True:
        if all(candidate % d for d in range(2, int(candidate ** 0.5) + 1)):
            return candidate
        candidate += 1


primes = [2, 3, 5, 7, 11, 13]
product = 1
for prime in primes:
    product *= prime

n = product + 1
print(product, n, first_primes_after(n))
```

الناتج `30030` و`30031` و`30047`.

`30031` مش أولي (زي ما هنشوف تحت)، فأول عدد أولي بعده هو `30047` وهو أكبر من 13. الفكرة اتحققت: دايماً فيه عدد أولي أكبر من أكبر عدد أولي افترضته.

تحذير مهم: حجة إقليدس **مش** بتقول إن `N` نفسه أولي. `30031` مثلاً = `59 × 509`، والاتنين أوليين وأكبر من 13، وده كفاية للتناقض. البرهان سليم رغم إن `N` مش أولي دايماً.

**تحدي:** Property-Based Test: بدل ما تكتب حالات إدخال محددة، بتكتب **خاصية** لازم تتحقق لكل مدخل.

```python
import random


def sort_values(values):
    return sorted(values)


def property_length_preserved(values):
    return len(sort_values(values)) == len(values)


def property_sorted(values):
    result = sort_values(values)
    return all(result[i] <= result[i + 1] for i in range(len(result) - 1))


def property_same_elements(values):
    return sorted(sort_values(values)) == sorted(values)


random.seed(42)
failures = []

for _ in range(1000):
    size = random.randint(0, 20)
    sample = [random.randint(-50, 50) for _ in range(size)]
    if not property_length_preserved(sample):
        failures.append(("length", sample))
    if not property_sorted(sample):
        failures.append(("sorted", sample))
    if not property_same_elements(sample):
        failures.append(("elements", sample))

print(len(failures))
```

الناتج `0`، يعني الخواص التلاتة اتحققت في ألف حالة عشوائية.

الفرق عن الاختبار العادي: بدل ما تكتب `assert sort_values([3,1,2]) == [1,2,3]`، بتكتب "الطول بيفضل زي ما هو" و"الناتج مرتب" و"نفس العناصر موجودة". الخواص دي بتغطي مدخلات إنت مكنتش هتفكر فيها، زي القائمة الفاضية (`size = 0`) والعناصر المكررة والسلبية.

أهم خاصية هنا هي التالتة: لو `sorted` فيها باج بيحذف عنصر مكرر، خاصية الطول والتساوي هتكشفها. الاختبار العادي بـ 3 عناصر ممكن يعدي.

للإنتاج، مكتبة `hypothesis` بتعمل ده بشكل أقوى، وبتصغّر المدخل اللي بيفشل تلقائياً لحالة بسيطة تفهمها.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تصميم الخوارزميات: إثبات إن الحل بيشتغل لكل الحالات.
- الأنظمة الحرجة: Formal Verification.
- قواعد البيانات: إثبات التطبيع.
- اختبار البرمجيات: Property-Based Testing.
- مراجعة الكود: سؤال «إيه اللي ممكن يكسر ده؟»

{{< bit state="thinking" >}}
حاجة بتفرّق المبرمج عن غيره: لما حد يقول «الكود ده شغال»، بيسأل «شغال على إيه؟ وإيه اللي مش مغطى؟». السؤال ده أقوى من أي تجربة، لأنه بيدوّر على الحالة اللي محدش فكر فيها.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">لنفي ادعاء رياضي، محتاج إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pf1" value="1"><span>1000 مثال صح</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pf1" value="2"><span>إثبات مباشر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pf1" value="3"><span>مثال مضاد واحد</span></label>
</div>
<p class="quiz__explain">مثال واحد بيكسر الادعاء.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">البرهان بالتناقض بيبدأ بإيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pf2" value="1"><span>افتراض عكس الادعاء</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pf2" value="2"><span>مثال مضاد</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pf2" value="3"><span>إثبات الحالات</span></label>
</div>
<p class="quiz__explain">وبعدين توصل لحاجة مستحيلة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`n² + n` لأي n صحيح، إيه نوعه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pf3" value="1"><span>فردي دايماً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pf3" value="2"><span>زوجي دايماً</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pf3" value="3"><span>مش ثابت</span></label>
</div>
<p class="quiz__explain">n(n+1) حاصل ضرب عددين متتاليين، فيهم زوجي دايماً.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Property-Based Testing بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pf4" value="1"><span>بتثبت رياضياً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pf4" value="2"><span>بتختبر مثال واحد</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pf4" value="3"><span>بتولّد مدخلات كتير وتتحقق من خاصية</span></label>
</div>
<p class="quiz__explain">تقليل احتمال الخطأ، مش إثبات.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إثبات الحالات بيشتغل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pf5" value="1"><span>لما المدخلات بتنقسم لمجموعات تغطي الكل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pf5" value="2"><span>لما يكون فيه أمثلة كتير</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pf5" value="3"><span>لما الادعاء بسيط</span></label>
</div>
<p class="quiz__explain">لازم الحالات تغطي كل الاحتمالات.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: صائد الأمثلة المضادة" >}}
اكتب برنامج بياخد ادعاء رياضي كنص (من قائمة جاهزة)، ويدوّر على مثال مضاد في نطاق.

**معايير النجاح:**
- فيه 5 ادعاءات على الأقل.
- كل ادعاء ليه دالة تحقق.
- بيطبع أول مثال مضاد أو يقول «ملقيتش في النطاق».
- بيرفض النطاق السالب.

**تحدي إضافي:** خليه يجرّب نطاقات أكبر تدريجياً ويوقف لو لقى مثال.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تثبت إن الخوارزمية بتاعة الترتيب بتطلع نتيجة مرتبة؟

**الإجابة:** بتثبت **Invariant**: بعد كل خطوة في اللفة، الجزء الأول من المصفوفة مرتب. في كل تكرار، بتضيف عنصر واحد للجزء المرتب، وبتثبت إنه في مكانه الصح. لما اللفة تخلص، الجزء المرتب هو المصفوفة كلها.

اللي بيفرّقك: إنك تفرّق بين إثبات الصحة (بترتب) وإثبات التعقيد (بتخلص في كام خطوة). الاتنين مطلوبين.
{{< /interview >}}

{{< summary >}}
- مثال واحد مضاد بينفي، أمثلة كتير مش بتثبت.
- إثبات مباشر، تناقض، حالات، استقراء.
- Property-Based Testing أقرب حاجة عملية للإثبات.
- Invariant هو إثبات للخوارزميات.
{{< /summary >}}

{{< again >}}
تخيل إنك بتقول «كل الطرق بتوصل للبحر». لو حد قالك «أنا مشيت في طريق ووصلت»، ده مثال. لو حد قالك «فيه طريق مسدود»، ده نفي. الإثبات هو إنك تشوف خريطة كل الطرق مرة واحدة.
{{< /again >}}

{{< grandma >}}
زي ما الدكتور بيقولك الدوا بيشتغل. لو واحد جرّبه واتحسن، ده مش دليل. الدليل هو التجربة اللي بتشمل ألف واحد، والنتائج بتتكتب.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
