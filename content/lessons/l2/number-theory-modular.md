---
title: "نظرية الأعداد والـ Modular"
level: "L2"
weight: 13
date: 2026-12-09
tags: ["math"]
description: "الباقي من القسمة مش تفصيلة، ده عالم كامل. منه جاي التشفير، والـ Hashing، وتوزيع البيانات على سيرفرات."
reviewed: false
---

{{< learn >}}
- تحسب `a mod m` بشكل صحيح مع الأرقام السالبة.
- تفهم القاسم المشترك الأكبر وخوارزمية إقليدس.
- تستخدم الأس السريع (Fast Exponentiation).
- تفهم القاسم المشترك الأكبر ومظهره في التشفير.
{{< /learn >}}

{{< prereq >}}
درس القسمة والكسور، ودرس الأسس.
{{< /prereq >}}

## المشكلة

عندك ساعة، الساعة 10، ومرت 5 ساعات. الساعة كام؟ 3، مش 15. إنت بتشتغل بنظام modulo 12 من غير ما تسميه.

نفس الفكرة في الكود: عندك 1000 صف بيانات، و5 سيرفرات. توزعهم إزاي؟ لو استخدمت `index % 5`، كل سيرفر بياخد 200 صف. إنت بتستخدم modular arithmetic.

## محاولتك الأولى

بتفتكر إن `-7 % 3 = -1` زي في لغات تانية (C, Java). في بايثون الناتج `2`. الاختلاف ده بيولّد باجات خفية لما تترجم كود.

## التشبيه

الـ Modulo زي ساعة. عقرب الساعة بيلف ويبدأ من الأول. 15 ساعة = 3، لأن 15 = 12 + 3.

في الكود، كل ما توصل لـ m، بتبدأ من صفر. الأرقام الكبيرة بتتصغر، لكن العلاقات بتفضل.

**فين التشبيه بيقف؟** الساعة ليها 12، والـ modulo ممكن يكون أي رقم. والرياضيات بتتعامل مع أرقام سالبة بشكل مختلف عن عقرب بيقف.

## الرسمة

```text
a mod m = الباقي من قسمة a على m

7 mod 3 = 1        (7 = 3×2 + 1)
-7 mod 3 = 2       (بايثون: الناتج دايماً بين 0 و m-1)

الأعداد mod 5:
... -5, 0, 5, 10, 15 ...   → 0
... -4, 1, 6, 11, 16 ...   → 1
```

## التتبع بالإيد

**خوارزمية إقليدس للقاسم المشترك الأكبر:**

```text
gcd(a, b):
  while b != 0:
    a, b = b, a mod b
  return a

gcd(48, 18)
48 mod 18 = 12
18 mod 12 = 6
12 mod 6 = 0
gcd = 6
```

| الخطوة | a | b |
|---|---|---|
| 1 | 48 | 18 |
| 2 | 18 | 12 |
| 3 | 12 | 6 |
| 4 | 6 | 0 |

**الأس السريع (Fast Exponentiation):**

لحساب `a^b mod m` لما b كبير.

```text
a^b:
  لو b زوجي: (a^(b/2))²
  لو b فردي: a × a^(b-1)

2^10:
= (2^5)²
= (2 × 2^4)²
= (2 × (2^2)²)²
= (2 × 16)²
= 32² = 1024
```

عدد الخطوات = O(log b) بدل O(b).

**مثال mod:**

حساب `2^100 mod 1000`:

```text
2^10 = 1024 ≡ 24 (mod 1000)
2^20 ≡ 24² = 576 (mod 1000)
2^40 ≡ 576² = 331776 ≡ 776 (mod 1000)
2^80 ≡ 776² = 602176 ≡ 176 (mod 1000)
2^100 = 2^80 × 2^16 × 2^4
        ≡ 176 × ... 
```

باستخدام الأس السريع، بتحسب في 7 خطوات بدل 100.

{{< fade name="modular-exponentiation" />}}

## المعنى العلمي

**نظرية الأعداد** بتدرس خصائص الأعداد الصحيحة. الـ Modulo بيقسّم الأعداد لمجموعات متكافئة (Classes)، وكل مجموعة ليها خصائص.

**خوارزمية إقليدس** من أقدم الخوارزميات، تعقيدها **O(log(min(a,b)))**.

**المعكوس الضربي (Modular Inverse):** `a⁻¹ mod m` هو الرقم x اللي `a × x ≡ 1 (mod m)`. موجود بس لو `gcd(a,m) = 1`. وده أساس **RSA**.

**نظرية فيرما الصغرى:** لو p عدد أولي وa مش من مضاعفات p، يبقى `a^(p-1) ≡ 1 (mod p)`. بتستخدم في اختبارات الأولية.

**التشفير:** RSA بيبني على إن ضرب عددين أوليين كبيرين سهل، لكن تحليل الناتج صعب. `n = p × q`. لو n كبير جداً (2048 بت)، التحليل بياخد ملايين السنين.

{{< warning title="غلطة شائعة: modulo والسالبة" >}}
```python
print(-7 % 3)
print(-7 // 3)
```

في بايثون: `2` و`-3`. في C وJava: `-1` و`-2`.

السبب: بايثون بيختار `//` إنها تقرّب للأسفل (Floor division)، واللغات التانية بتقرّب نحو الصفر.

لو بترجم كود، لازم تحترم الفرق. في بايثون القاعدة: `a == (a // b) * b + (a % b)` دايماً، والـ modulo دايماً في [0, b).
{{< /warning >}}

## كود

```python
import math

print(7 % 3)
print(-7 % 3)
print(math.gcd(48, 18))

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return a * b // gcd(a, b)

def power_mod(base, exponent, modulus):
    result = 1
    base = base % modulus
    while exponent > 0:
        if exponent % 2 == 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent //= 2
    return result

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(gcd(48, 18))
print(lcm(4, 6))
print(power_mod(2, 100, 1000))
print(is_prime(97))
```

`power_mod` هي الأس السريع. `pow(base, exp, mod)` في بايثون بتعمل نفس الحاجة وبسرعة أعلى، لأنها مكتوبة بـ C.

## التعقيد

| العملية | الوقت |
|---|---|
| modulo | O(1) |
| gcd | O(log min(a,b)) |
| power_mod | O(log exponent) |
| is_prime بالقسمة | O(√n) |

`O(√n)` كفاية لحد n = تريليون تقريباً. للأرقام الكبيرة، استخدم Miller-Rabin.

## تمارين

**سهل:** احسب `2^10 mod 7` بإيدك.

**متوسط:** اكتب دالة بتحسب `a^b mod m` باستخدام الأس السريع، وتأكد على قيم كبيرة.

**تحدي:** اكتب دالة بتحسب المعكوس الضربي بـ Extended Euclidean، واستخدمها لحل `3x ≡ 1 (mod 7)`.

{{< solution >}}

**سهل:** `2¹⁰ = 1024`. وباقي قسمة 1024 على 7: `7 × 146 = 1022`، فالباقي `2`. يعني `2¹⁰ mod 7 = 2`.

الحساب بالسطر الواحد:

```python
print(pow(2, 10, 7))
```

الناتج `2`.

`pow(a, b, m)` بتحسب `aᵇ mod m` مباشرة من غير ما تكوّن الرقم الكبير. لو حسبت `2**10 % 7` هتطلع نفس النتيجة، بس الطريقة دي بتفرق جداً لما الأس يبقى كبير.

**متوسط:** الأس السريع (Exponentiation by Squaring) بيقسّم الأس لنص كل خطوة.

```python
def mod_power(base, exponent, modulus):
    result = 1
    base = base % modulus
    while exponent > 0:
        if exponent % 2 == 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent //= 2
    return result


print(mod_power(2, 10, 7))
print(mod_power(3, 200, 1000000007))
print(pow(3, 200, 1000000007))
```

الناتج `2` و`136318165` و`136318165`. الحالة التانية مطابقة للدالة المدمجة `pow`.

الفكرة: `a^8` مش محتاج 8 ضربات، محتاج 3 (`a²`، ثم `(a²)² = a⁴`، ثم `(a⁴)² = a⁸`). والحالة الفردية بتضرب واحد زيادة.

التعقيد اتغير من `O(b)` لـ `O(log b)`. الفرق مش نظري: `200` مش رقم كبير، بس `2^200` رقم فيه 60 خانة. لو حسبت `3**200 % 1000000007` بالطريقة الساذجة، بايثون هيحسب رقم فلكي أولاً، وده بطيء وممكن ياخد ذاكرة كبيرة.

سبب `base = base % modulus` في الأول: لو الـ base أكبر من الـ modulus، الـ modulo بتصغّره من غير ما تغير النتيجة.

**تحدي:** Extended Euclidean بيلاقي الأرقام `x` و`y` اللي بتحقق `a·x + b·y = gcd(a, b)`.

```python
def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    gcd_value, x1, y1 = extended_gcd(b, a % b)
    return gcd_value, y1, x1 - (a // b) * y1


def modular_inverse(a, modulus):
    gcd_value, x, _ = extended_gcd(a, modulus)
    if gcd_value != 1:
        return None
    return x % modulus


print(extended_gcd(3, 7))
print(modular_inverse(3, 7))
```

الناتج `(1, -2, 1)` و`5`.

تحقق: `3 × (-2) + 7 × 1 = -6 + 7 = 1`. فالمعكوس هو `-2`، وبالـ modulo 7 بيبقى `-2 + 7 = 5`.

```python
print((3 * 5) % 7)
```

الناتج `1`، يعني `3 × 5 ≡ 1 (mod 7)`. فحل `3x ≡ 1 (mod 7)` هو `x = 5` (وأي `x = 5 + 7k`).

فيه شرط مهم: المعكوس موجود بس لو `gcd(a, m) = 1`. لو `a` و`m` بينهم قاسم مشترك أكبر من 1، مفيش معكوس، والدالة بترجع `None`. ده أحد الأسباب اللي بتخلي `a` لازم يكون أولي مع الـ modulus في خوارزميات التشفير.

حالات خاصة: `modular_inverse(2, 4)` بترجع `None`، لأن `gcd(2, 4) = 2`، و`2x ≡ 1 (mod 4)` مالهاش حل، لأن الطرف الشمال زوجي دايماً واليمين فردي.

{{< /solution >}}

## بنستخدمه فين في الشغل

- التشفير (RSA، Diffie-Hellman).
- Hashing وتوزيع البيانات.
- أرقام عشوائية (Linear Congruential Generator).
- التحقق من صحة البيانات (Checksums).
- مسابقات البرمجة: مشاكل العدّ والتبقيات.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `hash(key) % bucket_count` بتوزع بشكل جيد؟ لأن الـ hash بيطلع أرقام موزعة عشوائياً، والـ modulo بيقصّهم لحجم الجدول. المشكلة لما bucket_count مش أولي: البتات المشتركة بتخلي توزيع وحش. عشان كده كتير من الجداول بتستخدم عدد أولي.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`-7 % 3` في بايثون؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nt1" value="1"><span>-1</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nt1" value="2"><span>2</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nt1" value="3"><span>-2</span></label>
</div>
<p class="quiz__explain">بايثون بيرجع قيمة في [0,3).</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`gcd(48, 18)`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nt2" value="1"><span>6</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nt2" value="2"><span>3</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nt2" value="3"><span>9</span></label>
</div>
<p class="quiz__explain">خوارزمية إقليدس بترجع 6.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">تعقيد خوارزمية إقليدس؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nt3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nt3" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nt3" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">بينقص بسرعة مع كل خطوة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">الأس السريع بيحسب `a^b` في كام خطوة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nt4" value="1"><span>O(b)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nt4" value="2"><span>O(log b)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nt4" value="3"><span>O(1)</span></label>
</div>
<p class="quiz__explain">بيقسم الأس على 2 كل مرة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">RSA مبني على إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nt5" value="1"><span>صعوبة تحليل الأعداد الكبيرة لعواملها</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nt5" value="2"><span>سرعة الضرب</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nt5" value="3"><span>صعوبة الجمع</span></label>
</div>
<p class="quiz__explain">ضرب سهل، تحليل صعب.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مكتبة أعداد" >}}
اعمل ملف فيه دوال نظرية أعداد أساسية، مع اختبارات.

**معايير النجاح:**
- gcd، lcm، power_mod، is_prime.
- اختبارات `assert` لكل دالة على 5 حالات على الأقل.
- مقارنة الأداء بين الأس العادي والسريع.
- بيطبع أول 100 عدد أولي.

**تحدي إضافي:** ضيف دالة Miller-Rabin لاختبار الأولية على أرقام كبيرة.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تحسب `a^b mod m` بكفاءة؟

**الإجابة:** بالأس السريع (Exponentiation by Squaring): كل خطوة بتقسم الأس على 2، وبتربّع الأساس. التعقيد O(log b) بدل O(b).

اللي بيفرّقك: إنك تذكر إنك لازم تاخد modulo في كل خطوة، وإلا الأرقام هتكبر لدرجة إن العملية نفسها تبقى بطيئة.
{{< /interview >}}

{{< summary >}}
- `a mod m` في بايثون دايماً في [0,m).
- إقليدس بيحسب gcd في O(log n).
- الأس السريع O(log b).
- RSA مبني على صعوبة التحليل.
{{< /summary >}}

{{< again >}}
تخيل إنك بتوزع أوراق على 5 أشخاص. كل ورقة لشخص، وبعد 5 بتبدأ من الأول. الطريقة دي بتضمن إن التوزيع متساوي (تقريباً)، ولو غيّرت عدد الأشخاص، التوزيع بيتغير. ده الـ modulo.
{{< /again >}}

{{< grandma >}}
زي ما تقول «بعد 3 أيام من النهاردة» وإنت مش عارف الشهر فيه كام يوم. الحساب بيرجع للأساس، والباقي هو اللي يهم.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
- [CP-Algorithms](https://cp-algorithms.com/) — خوارزميات المسابقات
