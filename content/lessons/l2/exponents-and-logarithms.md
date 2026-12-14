---
title: "الأسس واللوغاريتمات"
level: "L2"
weight: 2
date: 2026-12-09
tags: ["math"]
description: "الأس بيكبر الأرقام، واللوغاريتم بيسأل «كام مرة ضربت؟». الاتنين هما لغة التعقيد في كل كتاب خوارزميات."
reviewed: false
---

{{< learn >}}
- تتعامل مع الأسس والقوانين الأساسية.
- تحسب اللوغاريتم وتفهم معناه العملي.
- تربط بين `log n` وعدد الخطوات في البحث الثنائي.
- تحوّل بين القواعد (base 2, 10, e).
{{< /learn >}}

{{< prereq >}}
درس الكسور والنسب.
{{< /prereq >}}

## المشكلة

بتقرا إن البحث الثنائي تعقيده `O(log n)`. بتبص على n = مليون، وعايز تعرف يعني كام خطوة بالظبط.

ومرة تانية بتقرا إن hash table بياخد مساحة `O(n)` ووقت `O(1)`. الأرقام دي من فين؟

## محاولتك الأولى

بتفتكر إن `log` حاجة في الآلة الحاسبة بس. الحقيقة إن `log` بيجاوب على سؤال بسيط جداً: «كام مرة أضرب 2 في نفسه عشان أوصل لـ n؟»

## التشبيه

الأس زي إنك بتطبق الورقة. ورقة، تنطبق بقت ورقتين، تاني 4، تاني 8. العدد بيتضاعف كل مرة.

اللوغاريتم بيسأل السؤال بالعكس: عندي 8 ورقات، كام مرة طبقت؟ 3 مرات.

**فين التشبيه بيقف؟** تطبيق الورق مهما كبر مش بياخد وقت. في الكود، كل خطوة بتاخد وقت فعلي، واللوغاريتم بيعدّها.

## الرسمة

```text
2⁰=1   2¹=2   2²=4   2³=8   2⁴=16   2⁵=32
log2(1)=0  log2(2)=1  log2(4)=2  log2(8)=3  log2(16)=4

الأس بيكبر:   n → 2ⁿ
اللوغاريتم بيصغّر:  n → log n
```

## التتبع بالإيد

| التعبير | الحساب | الناتج |
|---|---|---|
| `2⁵` | 2×2×2×2×2 | 32 |
| `2⁻²` | 1 / 2² | 0.25 |
| `2⁰` | أي رقم أس صفر | 1 |
| `log2(1024)` | 2 كام مرة = 1024 | 10 |
| `log10(1000)` | 10 كام مرة = 1000 | 3 |
| `log2(1,000,000)` | 2²⁰ ≈ مليون | ≈ 20 |

**قوانين الأسس:**

| القانون | مثال |
|---|---|
| `aᵐ × aⁿ = aᵐ⁺ⁿ` | 2³×2² = 2⁵ = 32 |
| `aᵐ / aⁿ = aᵐ⁻ⁿ` | 2⁵/2² = 2³ = 8 |
| `(aᵐ)ⁿ = aᵐⁿ` | (2³)² = 2⁶ = 64 |
| `a⁰ = 1` | لأي a ≠ 0 |
| `a⁻ⁿ = 1/aⁿ` | 2⁻³ = 1/8 |

**قوانين اللوغاريتم:**

| القانون | مثال |
|---|---|
| `log(a×b) = log a + log b` | log(8×4) = 3+2 = 5 |
| `log(a/b) = log a - log b` | log(8/4) = 3-2 = 1 |
| `log(aⁿ) = n × log a` | log(2⁵) = 5 |
| `log₂(n) = log(n)/log(2)` | تحويل القاعدة |

## المعنى العلمي

`log₂(n)` هو عدد المرات اللي تقدر تقسم فيها n على 2 لحد ما توصل لـ 1.

```text
n = 16
16 → 8 → 4 → 2 → 1     (4 خطوات)
log₂(16) = 4
```

ودي بالظبط فكرة البحث الثنائي: كل خطوة بتقصّ نصف الاحتمالات. عشان كده تعقيده `O(log n)`.

في الخوارزميات، قاعدة اللوغاريتم **مش مهمة** في Big O، لأن تغيير القاعدة بيغيّر النتيجة بثابت:

```text
log₂(n) = log₁₀(n) / log₁₀(2)
```

`1/log₁₀(2)` ثابت (حوالي 3.32)، والثوابت بتتشال في Big O. عشان كده بنكتب `O(log n)` من غير قاعدة.

**النمو الأسّي** هو عكس اللوغاريتم، وده أخطر نمو:

| n | n² | 2ⁿ |
|---|---|---|
| 10 | 100 | 1024 |
| 20 | 400 | مليون |
| 30 | 900 | مليار |
| 40 | 1600 | ترليون |

الفرق بين n² و2ⁿ بيصبح مستحيل عملياً بسرعة. عشان كده المشاكل الأسّية (زي TSP بالقوة الغاشمة) مستحيلة على مدخلات كبيرة.

{{< warning title="غلطة شائعة: log(n) + log(n)" >}}
`log(a) + log(b) = log(a×b)`، وده مهم في تحليل الخوارزميات.

لكن غلطة شائعة: `log(a+b) ≠ log(a) + log(b)`. جرب `a=1` و`b=1`: `log(2) = 1`، لكن `log(1)+log(1) = 0`.

الفرق بيفرق في حساب التعقيد، وفيه مسائل انترفيو مبنية على الغلطة دي.
{{< /warning >}}

## كود

```python
import math

print(2 ** 10)
print(math.log2(1024))
print(math.log10(1000))
print(math.log(100, 10))

n = 1_000_000
print("خطوات البحث الثنائي:", math.ceil(math.log2(n)))

def steps_linear(n):
    return n

def steps_binary(n):
    count = 0
    while n > 1:
        n = n // 2
        count += 1
    return count

print(steps_linear(n))
print(steps_binary(n))
```

`math.log(x, base)` بتحسب لوغاريتم بأي قاعدة. `math.log2` أدق للقاعدة 2.

`steps_binary` بتعدّ الخطوات فعلياً، وهتشوف الرقم 20 لمليون. ده مش تقدير نظري، ده الحقيقة.

## التعقيد

| النمو | مثال | n=1000 |
|---|---|---|
| O(1) | وصول لمصفوفة | 1 |
| O(log n) | بحث ثنائي | ~10 |
| O(n) | لفة عادية | 1000 |
| O(n log n) | Merge Sort | ~10,000 |
| O(n²) | لفتين متداخلتين | 1,000,000 |
| O(2ⁿ) | كل المجموعات الفرعية | مستحيل |

## تمارين

**سهل:** احسب `2¹⁰` و`log₂(256)` بإيدك.

**متوسط:** عندك خوارزمية بتقسم المشكلة لنص كل خطوة. كام خطوة لمدخل مليون؟ اكتب برنامج يتأكد.

**تحدي:** أثبت إن `log₂(n) × log₂(n) = log₂(n^log₂(n))`، وبعدين اكتب دالة بتتحقق من القانون لأي n.

{{< solution >}}

**سهل:** `2¹⁰ = 1024` (بتضاعف عشر مرات). `log₂(256)` هو "كام مرة أضرب 2 في نفسه عشان أوصل 256"، و`2⁸ = 256`، فالإجابة `8`.

```python
import math

print(2 ** 10)
print(math.log2(256))
```

الناتج `1024` و`8.0`. لاحظ إن `log2` بترجع float دايماً، حتى لو الناتج رقم صحيح.

**متوسط:** لو بتقسم على 2 كل خطوة، عدد الخطوات للوصول لـ 1 هو `log₂(n)`. لمليون: `log₂(10⁶) ≈ 19.93`، يعني **20 خطوة** تقريباً.

```python
import math

n = 10 ** 6
print(math.log2(n))

steps = 0
value = n
while value > 1:
    value = value // 2
    steps += 1
print(steps)
```

الناتج `19.931568569324174` و`19`.

الفرق بين 19.93 و19 مقصود: `log2` بتعطيك الرقم النظري، والعد الفعلي بياخد `floor` لأنك بتقف عند 1 ومابتكملش. لو حسبت `2**19 = 524288` و`2**20 = 1048576`، هتشوف إن مليون بينهم، فمحتاج 20 مستوى نظرياً و19 قسمة فعلية للوصول لـ 1.

النقطة اللي بتتنسى: عشرين خطوة لمليون عنصر. مقارنة بالبحث الخطي اللي محتاج مليون خطوة، ده الفرق بين لحظة وعمر. عشان كده البحث الثنائي والـ trees بتشتغل.

**تحدي:** المطلوب إثبات `log₂(n) × log₂(n) = log₂(n^log₂(n))`.

الطرف الأيمن: بخاصية القوى في اللوغاريتم، `log₂(x^y) = y × log₂(x)`. لو حطينا `x = n` و`y = log₂(n)`:

```text
log₂(n^log₂(n)) = log₂(n) × log₂(n)
```

وده بالظبط الطرف الأيسر. الإثبات مباشر من خاصية واحدة.

```python
import math


def verify(n):
    left = math.log2(n) ** 2
    right = math.log2(n ** math.log2(n))
    return left, right, math.isclose(left, right, rel_tol=1e-9)


for n in [2, 10, 100, 1024, 10 ** 6]:
    left, right, same = verify(n)
    print(n, round(left, 6), round(right, 6), same)
```

كل الحالات طلعت `True`. على `n = 10` الاتنين `11.035206`. على `n = 10⁶` الاتنين `397.26` تقريباً.

تحذير عملي واحد: `n ** log2(n)` بتكبر بسرعة رهيبة. `10 ** 19.93` رقم فلكي، وبايثون بيحسبه كـ float فبيبقى فيه خطأ تقريب. عشان كده استخدمت `isclose` مش `==`. على أرقام أكبر، الحساب هيبقى غير دقيق أو هيطلع `inf`، والإثبات الرياضي هو اللي بيضمن القانون مش الكود.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تحليل التعقيد.
- حساب عدد البتات اللازمة لتمثيل رقم: `log₂(n)`.
- ضغط البيانات (Entropy بيعتمد على log).
- معدلات النمو في تحليل البيانات.
- الـ Binary Search وSegment Tree.

{{< bit state="thinking" >}}
حاجة تخليك تحس بالفرق: لو عندك مليار عنصر، البحث الخطي محتاج مليار خطوة. البحث الثنائي محتاج 30. الفرق مش تحسين، ده الفرق بين ثانية وثلاثين سنة على نفس السرعة.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`log₂(64)` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lg1" value="1"><span>32</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lg1" value="2"><span>6</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lg1" value="3"><span>8</span></label>
</div>
<p class="quiz__explain">2⁶ = 64.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`2⁰` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lg2" value="1"><span>1</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lg2" value="2"><span>0</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lg2" value="3"><span>2</span></label>
</div>
<p class="quiz__explain">أي رقم غير الصفر أس صفر = 1.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">البحث الثنائي على مليون عنصر، كام خطوة تقريباً؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lg3" value="1"><span>1000</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lg3" value="2"><span>100</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lg3" value="3"><span>20</span></label>
</div>
<p class="quiz__explain">2²⁰ ≈ مليون.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`log(a+b)` بيساوي `log a + log b`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lg4" value="1"><span>أيوه دايماً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lg4" value="2"><span>لأ، القانون للضرب مش للجمع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lg4" value="3"><span>أيوه لو a=b</span></label>
</div>
<p class="quiz__explain">log(a×b) = log a + log b.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه قاعدة اللوغاريتم مش مهمة في Big O؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="lg5" value="1"><span>لأن تغيير القاعدة بضرب في ثابت</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="lg5" value="2"><span>لأن كل اللوغاريتمات متساوية</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="lg5" value="3"><span>لأن Big O بيتجاهل الأسس</span></label>
</div>
<p class="quiz__explain">الثوابت بتتشال في Big O.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: عدّاد الخطوات" >}}
اكتب برنامج بيقارن عدد خطوات البحث الخطي والثنائي على أحجام مختلفة.

**معايير النجاح:**
- بيجرب n من 10 لـ مليون.
- بيطبع n، خطوات الخطي، خطوات الثنائي، والنسبة.
- بيرسم جدول مرتب.
- بيثبت بالأرقام إن الثنائي لوغاريتمي.

**تحدي إضافي:** ضيف خوارزمية تالتة بتقسم لـ 3 أجزاء وقارن.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين O(log n) وO(n) بشكل عملي؟

**الإجابة:** O(log n) بتقسم المشكلة لنص كل خطوة، فعدد الخطوات صغير جداً حتى للمدخلات الضخمة. O(n) بتمشي على كل عنصر.

اللي بيفرّقك: إنك تدي مثال رقمي: مليون عنصر = 20 خطوة في اللوغاريتمي، ومليون في الخطي، وتقول إن ده الفرق بين قابل للاستخدام وغير قابل.
{{< /interview >}}

{{< summary >}}
- log بيسأل «كام مرة ضربت في الأساس؟»
- log₂(n) هو عدد مرات القسمة على 2.
- قاعدة اللوغاريتم مش مهمة في Big O.
- النمو الأسّي مستحيل عملياً بسرعة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتدوّر على كلمة في قاموس. لو بدأت من أول صفحة، ده O(n). لو فتحت في النص وشفت الكلمة قبل ولا بعد، وكررت، ده O(log n). نفس القاموس، طريقة مختلفة، فرق هائل في الوقت.
{{< /again >}}

{{< grandma >}}
زي ما بتقسم فلوس على ولادك: لو عندك 1000 جنيه وبتقسمهم على 2 كل يوم، هتوصل لجنيه واحد في 10 أيام. اللوغاريتم بيقولك كام يوم، مش كام جنيه.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
