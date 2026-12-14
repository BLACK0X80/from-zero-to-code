---
title: "الاحتمال الشرطي وBayes"
level: "L2"
weight: 11
date: 2026-12-09
tags: ["math", "probability"]
description: "أهم فكرة في الإحصاء: المعلومة الجديدة بتغيّر الاحتمال. وBayes هو القانون اللي بيقولك بكام بالظبط."
reviewed: false
---

{{< learn >}}
- تحسب `P(A|B)` من البيانات.
- تستخدم قانون Bayes بشكل عملي.
- تتجنب الغلطة اللي بتخلي 99% من الناس تغلط في اختبارات طبية.
- تفهم Base Rate.
{{< /learn >}}

{{< prereq >}}
درس الاحتمال.
{{< /prereq >}}

## المشكلة

في اختبار طبي، دقته 99%. يعني لو الشخص مريض، الاختبار بيطلع إيجابي 99% من المرات. ولو الشخص سليم، الاختبار بيطلع سلبي 99%.

المرض منتشر بنسبة 1 في كل 10,000 شخص.

شخص عمل الاختبار وطلع إيجابي. إيه احتمال إنه مريض فعلاً؟

أغلب الناس هتقول 99%. الجواب الصح حوالي 1%. والسبب مش لغز، ده حساب.

## محاولتك الأولى

بتقول «الاختبار 99% دقيق، يبقى 99% مؤكد». الغلطة إنك بتخلط بين `P(إيجابي | مريض)` و`P(مريض | إيجابي)`. الاتنين مش نفس الحاجة.

## التشبيه

تخيل إنك بتصطاد سمكة في بحيرة كبيرة. في البحيرة سمكة نادرة جداً، والشبكة بتصطاد كل حاجة. لو الشبكة اصطادت سمكة، احتمال إنها النادرة مش عالي، لأن البحيرة مليانة سمك عادي.

الاختبار الإيجابي زي الشبكة: بيلقط حالات كتير، وأغلبها مش المرض النادر.

**فين التشبيه بيقف؟** الشبكة بتصطاد كل حاجة، الاختبار بيدي إشارة. لكن المنطق واحد: الندرة بتقلل الاحتمال النهائي.

## الرسمة

```text
P(A|B) = P(B|A) × P(A) / P(B)

P(B) = P(B|A)×P(A) + P(B|not A)×P(not A)
```

## التتبع بالإيد

**مثال المرض:**

- `P(مريض) = 0.0001`
- `P(سليم) = 0.9999`
- `P(إيجابي|مريض) = 0.99`
- `P(إيجابي|سليم) = 0.01` (الإيجابي الكاذب)

احتمال الإيجابي الكلي:

```text
P(إيجابي) = 0.99×0.0001 + 0.01×0.9999
         = 0.000099 + 0.009999
         = 0.010098
```

احتمال إنه مريض فعلاً:

```text
P(مريض|إيجابي) = 0.000099 / 0.010098 ≈ 0.0098 ≈ 1%
```

يعني من كل 100 شخص طلع إيجابي، واحد بس مريض. الـ 99% دقة مش بتعني 99% تأكيد.

**السبب بالأرقام:** في 10,000 شخص:
- 1 مريض، غالباً إيجابي (0.99 شخص).
- 9,999 سليم، فيهم 1% إيجابي كاذب = 100 شخص.

فالإيجابيات = 101، منهم 1 مريض. يبقى 1/101 ≈ 1%.

**قانون Bayes:**

```text
P(A|B) = P(B|A) × P(A) / P(B)
```

`P(A)` اسمه **Prior** (الاعتقاد قبل)، `P(A|B)` اسمه **Posterior** (الاعتقاد بعد).

## المعنى العلمي

الاحتمال الشرطي هو `P(A|B) = P(A ∩ B) / P(B)`، بشرط `P(B) > 0`.

منها:

```text
P(A ∩ B) = P(A|B) × P(B)
```

و`P(A|B) ≠ P(B|A)` في العموم. الخلط بينهم اسمه **Transposed Conditional**، وهو أصل كتير من المغالطات.

**Base Rate Fallacy:** تجاهل `P(A)`. لو المرض نادر جداً، حتى اختبار دقيق بيدي إيجابيات كاذبة أكتر من الإيجابيات الحقيقية.

**Naive Bayes:** خوارزمية تصنيف بتفترض إن الخصائص مستقلة، وبتستخدم قانون Bayes. بتشتغل كويس جداً في تصنيف النصوص رغم إن الافتراض غالباً مش دقيق.

{{< warning title="غلطة شائعة: P(A|B) = P(B|A)" >}}
`P(مريض | إيجابي)` مش `P(إيجابي | مريض)`.

مثال يوضّح: `P(بقرة | حيوان ليه 4 رجلين)` عالي، لكن `P(حيوان ليه 4 رجلين | بقرة)` = 1. الاتنين مختلفين تماماً.

في الكود، لو بتحسب دقة موديل، لازم تفرّق بين Precision وRecall. الأول `P(فعلاً صح | توقع إيجابي)`، والتاني `P(توقع إيجابي | فعلاً صح)`.
{{< /warning >}}

## كود

```python
def bayes(prior, sensitivity, false_positive):
    p_pos = sensitivity * prior + false_positive * (1 - prior)
    return sensitivity * prior / p_pos


print(round(bayes(0.0001, 0.99, 0.01), 4))
print(round(bayes(0.01, 0.99, 0.01), 4))
print(round(bayes(0.10, 0.99, 0.01), 4))

def update(prior, likelihood, false_alarm):
    return bayes(prior, likelihood, false_alarm)

p = 0.0001
for test_number in range(1, 4):
    p = update(p, 0.99, 0.01)
    print("بعد اختبار", test_number, ":", round(p, 4))
```

لاحظ إن الـ Prior بيتحدّث مع كل اختبار جديد. ده بالظبط اللي بيحصل في التعلّم: كل معلومة بتحدّث الاعتقاد.

## التعقيد

حساب Bayes **O(1)** لكل تحديث. لكن التحديث المتكرر على بيانات كتيرة بيكلف **O(n)**.

في الـ Naive Bayes، التدريب **O(n × d)** حيث n عدد الأمثلة وd عدد الخصائص. سريع جداً مقارنة بالموديلات المعقدة.

## تمارين

**سهل:** لو `P(A)=0.3`، `P(B|A)=0.5`، `P(B)=0.2`، احسب `P(A|B)`.

**متوسط:** اختبار حمل دقته 95%، والاحتمال الحقيقي 10%. احسب `P(حامل|إيجابي)`.

**تحدي:** موديل تصنيف بيقول إن فيه سبام. 40% من الرسايل سبام. الموديل بيمسك 90% من السبام، وبيدي إنذار كاذب 5%. احسب `P(سبام|إنذار)`.

{{< solution >}}

**سهل:** قانون بايز: `P(A|B) = P(B|A) × P(A) / P(B)`.

```text
P(A|B) = 0.5 × 0.3 / 0.2 = 0.15 / 0.2 = 0.75
```

```python
p_a = 0.3
p_b_given_a = 0.5
p_b = 0.2

print(p_b_given_a * p_a / p_b)
```

الناتج `0.75` تقريباً (الكمبيوتر بيطبع `0.7499999999999999` بسبب تمثيل الـ float، وده مش خطأ).

**متوسط:** ده مثال كلاسيكي على إن الاختبار الدقيق مش معناه إن النتيجة مؤكدة، لما المرض نادر.

```python
def posterior(prior, sensitivity, false_positive):
    p_positive = sensitivity * prior + false_positive * (1 - prior)
    return sensitivity * prior / p_positive


print(posterior(0.10, 0.95, 0.05))
```

الناتج `0.6786`، يعني حوالي **67.9%**.

ده الرقم اللي بيفاجئ الناس. الاختبار دقته 95%، بس لو المريض طلع إيجابي، احتمال إنه حامل فعلاً 68% مش 95%. السبب إن 90% من الناس مش حاملين، وفيهم 5% بيطلعوا إيجابي غلط، وده عدد كبير مقارنة بالـ 10% الحاملين.

الحساب بالتفصيل على 1000 شخص:
- 100 حامل × 95% = 95 إيجابي صحيح
- 900 مش حامل × 5% = 45 إيجابي غلط
- المجموع 140 إيجابي، منهم 95 صح = 95/140 = 67.9%

**تحدي:**

```python
def posterior(prior, sensitivity, false_positive):
    p_positive = sensitivity * prior + false_positive * (1 - prior)
    return sensitivity * prior / p_positive


spam = posterior(0.40, 0.90, 0.05)
print(round(spam, 4))
```

الناتج `0.9231`، يعني **92.3%**.

الحساب على 1000 رسالة:
- 400 سبام × 90% = 360 إنذار صح
- 600 مش سبام × 5% = 30 إنذار غلط
- المجموع 390 إنذار، منهم 360 صح = 92.3%

لاحظ الفرق بين المثالين. نفس الـ 5% إنذار كاذب، بس النتيجة اختلفت من 68% لـ 92%، والسبب الوحيد إن نسبة السبام (40%) أعلى بكتير من نسبة الحمل (10%).

القاعدة العملية: **معدل انتشار الحالة (prior) بيأثر على النتيجة أكتر من دقة الاختبار نفسه** لما الحالة نادرة. عشان كده الفحوصات الطبية للأمراض النادرة بتتعمل على مراحل، وبتتأكد باختبار تاني.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تصنيف النصوص (Spam، Sentiment).
- التشخيص الطبي.
- فلترة البريد والاحتيال.
- تحديث التوقعات في الأنظمة الذكية.
- تقييم الموديلات: Precision وRecall.

{{< bit state="thinking" >}}
حاجة تخليك تحس بالـ Base Rate: لو في مدينة مليون شخص، وكلهم عملوا اختبار دقته 99.9% لمرض نادر (1 في المليون). هتلاقي إيجابي واحد حقيقي، وحوالي 1000 إيجابي كاذب. الاختبار الممتاز بيولّد ضجيج أكتر من الحقيقة لما المرض نادر.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="1">
<p class="quiz__question">مرض نادر (1 في 10,000)، اختبار دقته 99%. إيجابي، احتمال المرض؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="by1" value="1"><span>حوالي 1%</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="by1" value="2"><span>99%</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="by1" value="3"><span>50%</span></label>
</div>
<p class="quiz__explain">الـ Base Rate بيقلل الاحتمال بشدة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`P(A|B)` بتساوي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="by2" value="1"><span>P(B|A)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="by2" value="2"><span>P(A) × P(B)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="by2" value="3"><span>P(B|A)×P(A)/P(B)</span></label>
</div>
<p class="quiz__explain">قانون Bayes.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">إيه الـ Prior؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="by3" value="1"><span>الاعتقاد بعد البيانات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="by3" value="2"><span>الاعتقاد قبل البيانات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="by3" value="3"><span>دقة الاختبار</span></label>
</div>
<p class="quiz__explain">والـ Posterior بعد.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Precision هي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="by4" value="1"><span>P(فعلاً صح | توقع إيجابي)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="by4" value="2"><span>P(توقع إيجابي | فعلاً صح)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="by4" value="3"><span>نسبة الأخطاء</span></label>
</div>
<p class="quiz__explain">التاني هو Recall.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Naive Bayes بتفترض إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="by5" value="1"><span>البيانات مرتبة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="by5" value="2"><span>الخصائص مستقلة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="by5" value="3"><span>البيانات مالهاش ضجيج</span></label>
</div>
<p class="quiz__explain">افتراض مبسّط، وبشتغل كويس عملياً.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: حاسبة Bayes" >}}
اعمل برنامج بيحسب احتمال المرض بعد اختبار، مع إدخال الـ Prior والدقة.

**معايير النجاح:**
- بياخد Prior، Sensitivity، False Positive.
- بيطبع `P(مريض|إيجابي)` و`P(سليم|إيجابي)`.
- بيطبع النتيجة في 100,000 شخص كأعداد حقيقية.
- بيتحقق إن المجموع 1.

**تحدي إضافي:** خليه يحسب بعد 3 اختبارات متتالية، ويعرض كيف Prior بيتغير.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين Precision وRecall؟

**الإجابة:** Precision = `P(صح|توقع إيجابي)`: من اللي الموديل قال إنهم إيجابي، كام واحد فعلاً إيجابي. Recall = `P(توقع إيجابي|صح)`: من الإيجابيين الحقيقيين، كام واحد الموديل لقاه.

اللي بيفرّقك: إنك تدي متى تختار كل واحدة: Precision لما الإنذار الكاذب مكلف (Spam)، Recall لما تفويت حالة مكلف (سرطان).
{{< /interview >}}

{{< summary >}}
- `P(A|B) = P(B|A)×P(A)/P(B)`.
- Prior قبل، Posterior بعد.
- Base Rate بيغيّر النتيجة جذرياً.
- Precision وRecall مش نفس الحاجة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتخمّن إذا كان شخص من مدينة كبيرة بيلعب كورة. معلومة «هو في فريق» بترفع الاحتمال كتير. بعدها معلومة «عنده كوتشي رياضي» بترفعه شوية. كل معلومة بتحدّث الاعتقاد، ومش كل معلومة بنفس القوة.
{{< /again >}}

{{< grandma >}}
زي ما الدكتور يقولك «التحليل طلع حاجة بسيطة، بس عايزين نتأكد». ممكن التحليل يطلع إشارة، والدكتور يعرف إن الإشارة دي بتحصل كتير لوحدها، فمش بيقلق على طول.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
