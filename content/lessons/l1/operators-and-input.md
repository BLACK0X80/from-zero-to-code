---
title: "العمليات والمدخلات"
level: "L1"
weight: 2
date: 2026-12-12
tags: ["python"]
description: "الحساب مش بس + و-. هنا العمليات كلها، وأولوياتها، وإزاي المدخل بيغيّر كل حاجة."
---

{{< learn >}}
- العمليات الحسابية كلها في بايثون.
- ترتيب الأولويات وإزاي الأقواس بتغيّر النتيجة.
- العمليات على النصوص والقوائم.
- إزاي تحوّل المدخلات لشكل ينفع تشتغل عليه.
{{< /learn >}}

{{< prereq >}}
درس المتغيرات والأنواع.
{{< /prereq >}}

## المشكلة

طلبت من المستخدم رقمين، وجمعتهم، وطلع الناتج غلط.

```python
a = input("الرقم الأول: ")
b = input("الرقم التاني: ")
print(a + b)
```

لو دخل `3` و`4`، الناتج `34` مش `7`. البرنامج شغال صح، إنت اللي مش واخد بالك إن `input` بترجع نص.

## محاولتك الأولى

بتقول «أنا كاتب `+`، المفروض يجمع». بايثون بيجمع، بس هو بيعرف نوع المدخلات الأول. نص + نص = لزق.

الحل مش إنك تغيّر `+`، الحل إنك تحوّل المدخلات لرقم.

## التشبيه

لو قلت لطفل «اجمع 3 و4»، هيجمع. لو قلت له «اجمع التلاتة والأربعة اللي مكتوبين على الورقة»، هيلزقهم جنب بعض.

بايثون مش بيعرف النية، بيعرف النوع.

**فين التشبيه بيقف؟** الطفل ممكن يسألك «تقصد إيه؟». بايثون مش بيسأل، بينفذ على طول. عشان كده لازم تكون صريح.

## الرسمة

```
الأولوية من الأعلى للأقل:
1. ()           الأقواس
2. **           الأس
3. * / // %     الضرب والقسمة
4. + -          الجمع والطرح
5. == != < >    المقارنات
6. not          النفي
7. and          و
8. or           أو
```

## التتبع بالإيد

| التعبير | الخطوات | الناتج |
|---|---|---|
| `2 + 3 * 4` | 3×4=12، 2+12 | 14 |
| `(2 + 3) * 4` | 2+3=5، 5×4 | 20 |
| `2 ** 3 ** 2` | 3²=9، 2⁹ | 512 |
| `17 // 5` | القسمة الصحيحة | 3 |
| `17 % 5` | الباقي | 2 |
| `-7 // 2` | التقريب لتحت | -4 |
| `2 ** 0.5` | جذر تربيعي | 1.414... |

لاحظ `2 ** 3 ** 2` = 512 مش 64، لأن الأس بيتحسب من اليمين للشمال.

و`-7 // 2` = -4 مش -3، لأن `//` بتقرّب للأسفل دايماً، مش نحو الصفر.

```python
print(17 / 5)
print(17 // 5)
print(17 % 5)
print(divmod(17, 5))
```

`divmod` بترجع الاتنين مرة واحدة: `(3, 2)`.

## المعنى العلمي

`%` اسمه **modulo**، وبيرجع الباقي من القسمة. مفيد جداً في:

- معرفة لو رقم زوجي: `n % 2 == 0`
- لف على دورية: `index % len(items)`
- تحويل ثواني لدقايق: `total % 60`

العمليات على النصوص:

| العملية | النتيجة |
|---|---|
| `"أ" + "ب"` | `"أب"` |
| `"أ" * 3` | `"أأأ"` |
| `"سلام"[0]` | `"س"` |
| `len("سلام")` | 4 |
| `"سلام".upper()` | `"سلام"` (العربي مالوش حالة) |

العمليات على القوائم:

| العملية | النتيجة |
|---|---|
| `[1,2] + [3]` | `[1,2,3]` |
| `[0] * 3` | `[0,0,0]` |
| `3 in [1,2,3]` | `True` |

{{< warning title="غلطة شائعة: القسمة على صفر" >}}
`10 / 0` بيرمي `ZeroDivisionError`.

لكن `10 % 0` بيرمي نفس الخطأ.

في الرياضة القسمة على صفر غير معرّفة. البرنامج بيعكس ده بخطأ واضح. لو بتقسم على متغير، اتأكد إنه مش صفر قبل القسمة.
{{< /warning >}}

## كود

```python
a = int(input("الرقم الأول: "))
b = int(input("الرقم التاني: "))

print("الجمع:", a + b)
print("الطرح:", a - b)
print("الضرب:", a * b)
print("القسمة:", a / b)
print("القسمة الصحيحة:", a // b)
print("الباقي:", a % b)
print("الأس:", a ** b)

print("متوسط:", (a + b) / 2)
```

لاحظ إن `(a + b) / 2` محتاج أقواس. من غيرهم `a + b / 2` بيحسب `b/2` الأول.

{{< playground title="جرّب العمليات بنفسك" >}}
a = int(input())
b = int(input())

print("الجمع:", a + b)
print("الطرح:", a - b)
print("الضرب:", a * b)
print("القسمة:", a / b)
print("القسمة الصحيحة:", a // b)
print("الباقي:", a % b)
print("الأس:", a ** b)

print("متوسط:", (a + b) / 2)
{{< /playground >}}

افتح «لو الكود بياخد مدخلات» وحط رقمين، سطر لكل رقم. جرّب بعدها تحط `0` في التاني وشوف الخطأ بنفسك.

## التعقيد

كل العمليات الحسابية الأساسية **O(1)**.

الاستثناء: العمليات على الأعداد الكبيرة جداً (big integers) بتكلف حسب عدد الخانات، و`**` بتكلف **O(log n)** في الأس.

## تمارين

**سهل:** اطبع الباقي من قسمة أي رقم على 7.

**متوسط:** برنامج بيحوّل ثواني لساعات ودقايق وثواني.

**تحدي:** برنامج بيحسب الفائدة المركبة، ويطبع المبلغ كل سنة.

## بنستخدمه فين في الشغل

- `%` في التشفير والـ Hashing.
- `//` في تحويل الوحدات والصفحات.
- الأولويات مهمة في أي معادلة مالية.
- التحويل الصريح للمدخلات هو أول سطر في أي برنامج بيقرا من المستخدم.

{{< bit state="thinking" >}}
سؤال: ليه `-7 // 2` بيساوي -4؟ فكر فيها كده: `//` معناها «أكبر عدد صحيح × 2 أصغر من أو يساوي -7». جرب -3: -3×2=-6، وده أكبر من -7. جرب -4: -4×2=-8، وده أصغر. يبقى -4.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`17 % 5` بيساوي كام؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c2q1" value="1"><span>3</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c2q1" value="2"><span>2</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c2q1" value="3"><span>3.4</span></label>
</div>
<p class="quiz__explain">17 = 5×3 + 2، فالباقي 2.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`2 + 3 * 4` بيساوي كام؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c2q2" value="1"><span>14</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c2q2" value="2"><span>20</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c2q2" value="3"><span>24</span></label>
</div>
<p class="quiz__explain">الضرب الأول: 12، وبعدين 2+12=14.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`input` بترجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c2q3" value="1"><span>رقم</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c2q3" value="2"><span>bool</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c2q3" value="3"><span>نص</span></label>
</div>
<p class="quiz__explain">عشان كده لازم int() أو float() لو عايز تحسب.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`"أ" * 3` بيساوي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c2q4" value="1"><span>خطأ</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c2q4" value="2"><span>"أأأ"</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c2q4" value="3"><span>3</span></label>
</div>
<p class="quiz__explain">ضرب نص في رقم بيكرره.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`-7 // 2` بيساوي كام؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="c2q5" value="1"><span>-4</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="c2q5" value="2"><span>-3</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="c2q5" value="3"><span>3</span></label>
</div>
<p class="quiz__explain">// بتقرّب للأسفل دايماً، مش نحو الصفر.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: آلة حاسبة" >}}
اعمل آلة حاسبة بتاخد رقمين وعملية، وتطبع الناتج.

**معايير النجاح:**
- بتدعم + - * / // % **.
- بترفض القسمة على صفر برسالة واضحة.
- بترفض العملية اللي مش معروفة.
- بتطبع الناتج بصيغة مقروءة (مثلاً 2.0 تبقى 2).

**تحدي إضافي:** خليها تفضل شغالة لحد ما المستخدم يكتب `خروج`.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تعرف لو رقم زوجي من غير `if`؟

**الإجابة:** `n % 2 == 0` بترجع bool جاهزة. لو عايز تطبع، `print("زوجي" if n % 2 == 0 else "فردي")`.

اللي بيفرّقك: إنك تعرف إن `%` عملية O(1) وإن الحل ده أنضف من `if/else` كامل.
{{< /interview >}}

{{< summary >}}
- `input` نص دايماً، حوّلها قبل الحساب.
- `//` قسمة صحيحة، `%` باقي.
- الأولويات: أقواس، أس، ضرب، جمع.
- `*` على النص بتكرره.
{{< /summary >}}

{{< again >}}
تخيل إنك بتشتري بـ 17 جنيه وحاجة بـ 5 جنيه. لو سألت «كام مرة الخمسة تدخل في السبعتاشر؟» الجواب 3، وفاضل 2. ده بالظبط `17 // 5 = 3` و`17 % 5 = 2`.

الفكرة إن القسمة الصحيحة والباقي وجهين لعملة واحدة، ودايماً مع بعض: `a = (a // b) * b + (a % b)`.
{{< /again >}}

{{< grandma >}}
زي ما بتقسم فلوس على ولادك: كل واحد ياخد كام، وفاضل كام. الأول هو القسمة الصحيحة، والتاني هو الباقي.
{{< /grandma >}}
