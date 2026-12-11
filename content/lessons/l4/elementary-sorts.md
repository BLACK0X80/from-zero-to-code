---
title: "Bubble وSelection وInsertion"
level: "L4"
weight: 4
date: 2026-04-25
tags: ["algorithms", "sorting"]
description: "ثلاث خوارزميات ترتيب بسيطة، كلها O(n²)، لكن كل واحدة بتعلّمك فكرة مختلفة. وInsertion بتغلب الكبار على البيانات الصغيرة."
---

{{< learn >}}
- تنفذ Bubble وSelection وInsertion بإيدك.
- تفهم الفكرة ورا كل واحدة.
- تعرف ليه كلهم O(n²) وإمتى ينفعوا.
- تعرف إن Insertion Sort الأسرع فيهم عملياً.
{{< /learn >}}

{{< prereq >}}
درس Big O.
{{< /prereq >}}

## المشكلة

عندك 10 أرقام وعايز ترتبهم. محتاج خوارزمية تفهمها من الأول، قبل ما تدخل على Merge وQuick.

الخوارزميات البسيطة دي هي الأساس. منها بتفهم فكرة التبادل، وفكرة الاختيار، وفكرة الإدخال في المكان الصح.

## محاولتك الأولى

بتستخدم `sorted()` في بايثون. ده شغال، بس إنت مش عارف إيه اللي بيحصل جوه. ولما تحتاج ترتّب حاجة مش مصفوفة (زي ملفات ضخمة على القرص)، هتحتاج الخوارزمية نفسها.

## التشبيه

- **Bubble**: زي فقاعات في مية، الأكبر بيطلع لفوق شوية كل مرة.
- **Selection**: زي ما تختار أحسن لاعب من مجموعة، وتحطه في الفريق، وتكرر.
- **Insertion**: زي ما ترتب كوتشينة في إيدك، بتاخد كارت وتحشره في مكانه.

**فين التشبيه بيقف؟** كلهم بيدوا نفس النتيجة، لكن بتكلفة مختلفة. الفقاعات بطيئة جداً حتى مع n صغير.

## الرسمة

```text
Bubble: [5,3,8,1] → [3,5,1,8] → [3,1,5,8] → [1,3,5,8]
Selection: [5,3,8,1] → [1,3,8,5] → [1,3,8,5] → [1,3,5,8]
Insertion: [5,3,8,1] → [3,5,8,1] → [3,5,8,1] → [1,3,5,8]
```

## التتبع بالإيد

**Bubble Sort:**

```text
[5, 3, 8, 1]

مقارنة 5 و3: 3 أصغر → بدّل  [3, 5, 8, 1]
مقارنة 5 و8: 5 أصغر → سيب   [3, 5, 8, 1]
مقارنة 8 و1: 1 أصغر → بدّل  [3, 5, 1, 8]

اللفة الأولى خلصت، أكبر عنصر (8) وصل الآخر.

اللفة التانية:
[3, 5, 1, 8] → [3, 1, 5, 8]

اللفة التالتة:
[3, 1, 5, 8] → [1, 3, 5, 8]

خلص. 6 مقارنات على 4 عناصر.
```

عدد المقارنات = `n(n-1)/2`، يعني **O(n²)**.

**Selection Sort:**

```text
[5, 3, 8, 1]

دور على الأصغر في الكل: 1
بدّل مع أول عنصر: [1, 3, 8, 5]

دور على الأصغر في الباقي: 3 (في مكانه)
[1, 3, 8, 5]

دور على الأصغر في الباقي: 5
بدّل مع 8: [1, 3, 5, 8]
```

دائماً `n(n-1)/2` مقارنة، لكن عدد التبديلات أقل (n-1 بالكتير). مفيد لو التبديل مكلف.

**Insertion Sort:**

```text
[5, 3, 8, 1]

خد 3، حشره قبل 5: [3, 5, 8, 1]
خد 8، مكانه صح: [3, 5, 8, 1]
خد 1، حشره في الأول: [1, 3, 5, 8]
```

في المتوسط `n²/4` مقارنة، وفي أفضل حالة (مرتب) **O(n)**.

| الخوارزمية | أفضل | متوسط | أسوأ | ذاكرة | مستقر |
|---|---|---|---|---|---|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | نعم |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | لا |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | نعم |

## المعنى العلمي

**الاستقرار (Stability):** لو عندك عنصرين متساويين في القيمة، الترتيب المستقر بيحافظ على ترتيبهم الأصلي. ده مهم لما ترتب بعنصرين (زي الاسم والسعر).

**متى تستخدمهم؟**

- **Insertion Sort** هو الأسرع عملياً فيهم، ومع البيانات الصغيرة (أقل من 20-30 عنصر) بيغلب Merge Sort. عشان كده Merge Sort في المكتبات بيستخدم Insertion للحجم الصغير.
- **Selection Sort** لو التبديل مكلف (مثلاً عناصر كبيرة الحجم بتتنقل) — بيعمل أقل عدد تبديلات.
- **Bubble Sort** للتعليم بس. مفيش حالة إنتاج بتحتاجه.

في بايثون، `sorted()` بتستخدم **Timsort**، وهي مزيج من Merge وInsertion. بتستفيد من إن البيانات غالباً فيها أجزاء مرتبة، وبتوصل لـ O(n) على بيانات مرتبة.

{{< warning title="غلطة شائعة: Bubble سريعة على بيانات شبه مرتبة" >}}
Bubble Sort ليها تحسين: لو اللفة مرت من غير أي تبديل، يبقى مرتب وخلص. ده بيخليها O(n) لو البيانات مرتبة أصلاً.

لكن حتى مع التحسين، Bubble بطيئة على البيانات العشوائية لأن التبديلات كتيرة. Insertion Sort بنفس التحسين أسرع بكتير، لأنها بتحرك عنصر واحد لمسافة قصيرة بدل تبديلات متتالية.
{{< /warning >}}

## كود

```python
def bubble_sort(items):
    data = list(items)
    n = len(data)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break
    return data


def selection_sort(items):
    data = list(items)
    n = len(data)
    for i in range(n):
        smallest = i
        for j in range(i + 1, n):
            if data[j] < data[smallest]:
                smallest = j
        data[i], data[smallest] = data[smallest], data[i]
    return data


def insertion_sort(items):
    data = list(items)
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data


sample = [5, 3, 8, 1, 9, 2, 7, 4, 6]
print(bubble_sort(sample))
print(selection_sort(sample))
print(insertion_sort(sample))
```

`insertion_sort` بتحرك العناصر بدل ما تبدّلها، وده بيخليها أسرع. `data[j + 1] = data[j]` بتزحزح، وفي الآخر بتحط `key` في المكان الصح.

## التعقيد

| الخوارزمية | المقارنات (أسوأ) | التبديلات (أسوأ) |
|---|---|---|
| Bubble | n(n-1)/2 | n(n-1)/2 |
| Selection | n(n-1)/2 | n-1 |
| Insertion | n(n-1)/2 | n(n-1)/2 (تحريك) |

كلهم O(n²) في أسوأ حالة، وO(1) ذاكرة. لكن الثوابت مختلفة، وده اللي بيفرّق عملياً.

## تمارين

**سهل:** ارتب [4, 2, 7, 1] يدوياً بالثلاث طرق، وعدّ المقارنات.

**متوسط:** عدّل Bubble Sort بحيث تقف بدري لو خلصت. وقيس على بيانات مرتبة.

**تحدي:** اعمل Hybrid Sort: استخدم Insertion لو الحجم أقل من 16، وMerge لو أكبر. قارن بـ Merge لوحده.

## جرّب بنفسك

{{< game name="sorting" title="جرّب الترتيب خطوة بخطوة" >}}
نفس المقارنات والتبديلات اللي حسبتها فوق، بس متحركة. عدّ الخطوات وقارنها بالتعقيد.
{{< /game >}}

## بنستخدمه فين في الشغل

- ترتيب بيانات صغيرة في الواجهات.
- Insertion Sort جوه Merge Sort في المكتبات.
- ترتيب بيانات شبه مرتبة (Insertion ممتاز فيها).
- تعليم أساسيات الترتيب.
- أي مكان بتترتب فيه أعداد قليلة في كل مرة.

{{< bit state="normal" >}}
حاجة بتفرّقك: Insertion Sort بتكسب على Merge Sort لما البيانات شبه مرتبة. لأن كل عنصر بيكون قريب من مكانه، فبتعمل حركة صغيرة بس. ودي مش حالة نادرة: أغلب البيانات الحقيقية بتيجي شبه مرتبة (لوجات، سجلات، تحديثات).
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">أنهي واحدة أسرع عملياً على البيانات الصغيرة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es1" value="1"><span>Bubble</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es1" value="2"><span>Insertion</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es1" value="3"><span>Selection</span></label>
</div>
<p class="quiz__explain">ثوابتها أصغر وبتستفيد من الشبه مرتب.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">أنهي واحدة بتعمل أقل عدد تبديلات؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es2" value="1"><span>Selection</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es2" value="2"><span>Bubble</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es2" value="3"><span>Insertion</span></label>
</div>
<p class="quiz__explain">n-1 تبديلة بالكتير.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">أسوأ حالة لكلهم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es3" value="2"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es3" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">حلقتين متداخلتين.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Insertion في أفضل حالة (مرتب)؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es4" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es4" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es4" value="3"><span>O(1)</span></label>
</div>
<p class="quiz__explain">مقارنة واحدة لكل عنصر.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">الترتيب المستقر (Stable) معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="es5" value="1"><span>بيحافظ على ترتيب المتساويين</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="es5" value="2"><span>بيشتغل على أي نوع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="es5" value="3"><span>مايستخدمش ذاكرة</span></label>
</div>
<p class="quiz__explain">مهم لما ترتب بأكثر من مفتاح.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: سباق الترتيب" >}}
اعمل برنامج بيقارن الثلاث خوارزميات على أحجام مختلفة.

**معايير النجاح:**
- قياس الثلاث على 100، 500، 1000، 2000.
- جدول فيه: الحجم، الزمن، عدد المقارنات.
- بيطبع نسبة الزيادة لما الحجم يتضاعف.
- تجربة على بيانات مرتبة وعشوائية ومعكوسة.

**تحدي إضافي:** ضيف Merge Sort ولاحظ من أنهي حجم بيبدأ يغلب.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** ليه Insertion Sort أسرع من Bubble حتى لو الاتنين O(n²)؟

**الإجابة:** لأن Insertion بتحرك كل عنصر لمسافة أقرب لمكانه، والباقي مش بيتحرك. Bubble بتبدّل جيران، فالعنصر الصغير في الآخر محتاج n تبديلات كل لفة. عدد الحركات الفعلي في Insertion أقل.

اللي بيفرّقك: إنك تذكر إن O بتخفي الثوابت، وإن الثوابت دي بتفرق بشكل حقيقي على البيانات الصغيرة.
{{< /interview >}}

{{< summary >}}
- Bubble وSelection وInsertion كلهم O(n²).
- Insertion الأسرع عملياً، وبتوصل O(n) على مرتب.
- Selection أقل تبديلات.
- Bubble للتعليم بس.
{{< /summary >}}

{{< again >}}
تخيل إنك بترتب كوتشينة في إيدك. لو بتاخد كل كارت وتحشره في مكانه، ده Insertion. لو بتدور على أصغر كارت وتحطه في الأول، ده Selection. لو بتقارن كل كوبل جنب بعض وتفضل تبدّل، ده Bubble — وأبطأهم.
{{< /again >}}

{{< grandma >}}
زي ما ترتب كتب على رف. لو خدت كل كتاب وحطيته في مكانه بين اللي موجودين، ده أسرع من إنك تفضل تبدّل كل كتابين جنب بعض لحد ما يترتبوا.
{{< /grandma >}}
