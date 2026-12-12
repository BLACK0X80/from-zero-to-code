---
title: "Greedy"
level: "L4"
weight: 10
date: 2026-12-11
tags: ["algorithms"]
description: "Greedy بتاخد أحسن قرار دلوقتي وبتكمل. سريعة وبسيطة، لكن فيها فخ: القرار المحلي مش دايماً بيوصل للأحسن العام."
---

{{< learn >}}
- تفهم فكرة الاختيار المحلي.
- تعرف شرطين صحة Greedy: خاصية الاختيار الجشع والبنية التحتية المثلى.
- تفهم ليه Greedy بتفشل في مسائل معينة.
- تنفذ مسائل مشهورة: Activity Selection، Fractional Knapsack، Huffman.
{{< /learn >}}

{{< prereq >}}
درس Big O ودرس Divide and Conquer.
{{< /prereq >}}

## المشكلة

عندك مجموعة أنشطة، كل واحد ليه وقت بداية ونهاية، وعايز تختار أكبر عدد منهم بحيث ما يتعارضوش.

الحل الساذج: جرّب كل التوليفات، `2ⁿ`. مع 50 نشاط، مستحيل.

Greedy بتحلها في O(n log n)، بس بشرط: الترتيب الصح.

## محاولتك الأولى

بتختار الأنشطة بالترتيب اللي جت بيه، وبتاخد أي واحد مش متعارض مع اللي قبله. النتيجة بتعتمد على الترتيب، ومش مضمونة تكون الأكبر.

لو رتّبت بالبداية، بتفشل. لو رتّبت بالمدة، بتفشل. الترتيب الوحيد اللي بيشتغل: **وقت النهاية**.

## التشبيه

تخيل إنك بتصطف في طابور عيش. اللي بيخلص بسرعة، بيسيب المكان، والطابور بيتقدّم. لو كل واحد اختار «أسرع واحد بيخلص»، الطابور بيتحرك كله أسرع.

**فين التشبيه بيقف؟** الناس في الطابور كلهم عايزين نفس الحاجة. في المسائل، الأنشطة ممكن تتعارض بطرق مختلفة، والاختيار الصح مش بديهي.

## الرسمة

| النشاط | البداية | النهاية |
| --- | --- | --- |
| A | 1 | 4 |
| B | 3 | 5 |
| C | 0 | 6 |
| D | 5 | 7 |
| E | 3 | 9 |
| F | 5 | 9 |
| G | 6 | 10 |
| H | 8 | 11 |
| I | 8 | 12 |
| J | 2 | 14 |

الترتيب بالنهاية: A[1,4]، B[3,5]، C[0,6]، D[5,7]، E[3,9]، F[5,9]، G[6,10]، H[8,11]، I[8,12]، J[2,14].

اختيار Greedy:

- خد A، لأنه بينتهي عند 4.
- خد D، لأنه بيبدأ عند 5، و5 أكبر من أو يساوي 4.
- خد H، لأنه بيبدأ عند 8، و8 أكبر من أو يساوي 7.

النتيجة: 3 أنشطة.

## التتبع بالإيد

**Activity Selection:**

```text
1. رتّب الأنشطة بوقت النهاية.
2. خد الأول.
3. لكل اللي بعده: لو بدايته ≥ نهاية آخر واحد مختار، خده.
```

**ليه الترتيب بالنهاية؟** لأن النشاط اللي بيخلص بدري بيسيب وقت أطول للباقي. القرار ده بيثبت إنه مش بيضيّع حل أحسن: أي حل أحسن لازم يحتوي على نشاط بيخلص بدري أو أبدل.

**مثال الفشل:** لو رتّبت بالمدة:

```text
C: [0, 6] مدة 6
A: [1, 4] مدة 3
D: [5, 7] مدة 2

لو خدت الأقصر: D (مدة 2)، وبعدها مفيش.
النتيجة: 1
بس الأفضل: A وD = 2
```

**Fractional Knapsack (يقبل الكسر):**

عندك شنطة بسعة 50، وعندك مواد بأوزان وقيم. عايز أعلى قيمة.

الحل Greedy: رتّب بالنسبة (قيمة/وزن) تنازلياً، وخد من الأعلى لحد ما الشنطة تمتلي، وخد جزء من الأخير لو محتاج.

**0/1 Knapsack (مش بيقبل الكسر):**

نفس المسألة بس لازم تاخد المادة كاملة أو تسيبها. Greedy **بتفشل** هنا. المثال:

```text
سعة 10، مواد: (وزن 6، قيمة 7)، (وزن 5، قيمة 5)، (وزن 5، قيمة 5)

بالنسبة: 7/6 ≈ 1.17، 5/5 = 1
Greedy: خد الأولى (7)، فاضل 4، مفيش مادة تنفع → 7
الأفضل: خد التانية والتالتة → 10
```

ده الفرق: 0/1 Knapsack محتاج DP.

**Huffman Coding:**

عايز تضغط نص. الحروف المتكررة تاخد كود قصير، والنادرة تاخد كود طويل.

```text
1. حط كل حرف في عقدة بوزنه.
2. خد أقل عقدتين، ادمجهم في عقدة وزنها مجموعهما.
3. كرر لحد ما تبقى عقدة واحدة.
```

كل خطوة بتاخد أقل عنصرين، وده Greedy. النتيجة شجرة الكود، وهي مثالية. والـ Heap هي اللي بتخليها O(n log n).

## المعنى العلمي

Greedy بتشتغل لو الشرطين دول متحققين:

1. **خاصية الاختيار الجشع (Greedy Choice Property):** القرار المحلي الأمثل بيوصل لحل أمثل عام. يعني مفيش حاجة تكسب لو رجعت في القرار.
2. **البنية التحتية المثلى (Optimal Substructure):** الحل الأمثل للمسألة بيحتوي على حلول أمثل للمسائل الفرعية.

**إزاي تتأكد؟** الطريقة الرسمية: **Exchange Argument**. بتقول: لو فيه حل أمثل مش بياخد القرار الجشع، بتبدّل عنصر فيه بالقرار الجشع، وبتثبت إن الحل مش بيبقى أسوأ. لو ده اشتغل، يبقى Greedy صح.

**أشهر المسائل اللي Greedy بتنجح فيها:**

| المسألة | القرار الجشع | التعقيد |
|---|---|---|
| Activity Selection | الأسرع انتهاءً | O(n log n) |
| Fractional Knapsack | أعلى قيمة/وزن | O(n log n) |
| Huffman | أقل وزن | O(n log n) |
| Dijkstra | أقل مسافة | O((n+m) log n) |
| MST (Kruskal) | أقل ضلع | O(m log m) |
| Interval Scheduling | الأقرب انتهاءً | O(n log n) |
| Coin Change (نظام معين) | أكبر عملة | O(k) |

**مسائل بتفشل فيها Greedy:** 0/1 Knapsack، Coin Change بأنظمة عملات عشوائية (زي 1,3,4 وعايز 6: Greedy بياخد 4+1+1=3 عملات، والأفضل 3+3=2)، Longest Path، Graph Coloring.

{{< warning title="غلطة شائعة: Greedy دايماً بتنجح" >}}
Greedy مابتفشلش بصوت عالي. بترجع نتيجة **تبان صح**، بس مش الأفضل. الأصعب إنك تكتشف إنها غلط.

قبل ما تستخدم Greedy، اسأل: «ممكن قرار محلي يمنعني من حل أحسن بعدين؟» لو ممكن، يبقى Greedy غلط، ومحتاج DP.

في Coin Change: مع نظام [1, 3, 4] وعايز 6، Greedy بتاخد 4+1+1 (3 عملات). الأفضل 3+3 (عملتين). الفرق مش واضح على أي نظام عملات.
{{< /warning >}}

## كود

```python
import heapq


def activity_selection(activities):
    ordered = sorted(activities, key=lambda item: item[1])
    chosen = []
    last_end = float("-inf")
    for start, end in ordered:
        if start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def fractional_knapsack(items, capacity):
    ratio_order = sorted(items, key=lambda item: item[1] / item[0], reverse=True)
    total = 0.0
    for weight, value in ratio_order:
        if capacity >= weight:
            total += value
            capacity -= weight
        else:
            total += value * (capacity / weight)
            break
    return total


def coin_change_greedy(coins, amount):
    coins = sorted(coins, reverse=True)
    used = []
    for coin in coins:
        while amount >= coin:
            amount -= coin
            used.append(coin)
    return used if amount == 0 else None


def huffman_codes(frequencies):
    heap = [(weight, index, [char]) for index, (char, weight) in enumerate(frequencies.items())]
    heapq.heapify(heap)
    counter = len(heap)
    codes = {char: "" for char in frequencies}

    while len(heap) > 1:
        left_weight, _, left_chars = heapq.heappop(heap)
        right_weight, _, right_chars = heapq.heappop(heap)
        for char in left_chars:
            codes[char] = "0" + codes[char]
        for char in right_chars:
            codes[char] = "1" + codes[char]
        heapq.heappush(heap, (left_weight + right_weight, counter, left_chars + right_chars))
        counter += 1

    return codes


print(activity_selection([(1, 4), (3, 5), (0, 6), (5, 7), (8, 9), (5, 9)]))
print(fractional_knapsack([(10, 60), (20, 100), (30, 120)], 50))
print(coin_change_greedy([1, 3, 4], 6))
print(huffman_codes({"a": 5, "b": 9, "c": 12, "d": 13, "e": 16, "f": 45}))
```

`coin_change_greedy` بترجع `[4, 1, 1]` لـ 6، وده **مش** الأمثل. ده مثال حي على فشل Greedy. الحل الصح: 3+3.

`huffman_codes` بتبني الشجرة بـ Heap، وكل حرف بياخد الكود بتاعه بالسير من الجذر. الحروف الأكثر تكراراً بتاخد كود أقصر تلقائياً.

## التعقيد

| المسألة | الوقت | الذاكرة |
|---|---|---|
| Activity Selection | O(n log n) ترتيب | O(1) |
| Fractional Knapsack | O(n log n) ترتيب | O(1) |
| Huffman | O(n log n) Heap | O(n) |
| Coin Change Greedy | O(n) | O(1) |

## تمارين

**سهل:** خد 6 أنشطة، واختار الأكبر يدوياً، وتأكد إن الترتيب بالنهاية بيدي نفس النتيجة.

**متوسط:** نفّذ Huffman، واختبر على نص حقيقي، وقارن حجم الضغط بالـ ASCII.

**تحدي:** خد مسألة Coin Change، وأثبت بمثال إن Greedy بتفشل مع نظام [1, 5, 6] وعايز 9. بعدها نفّذ DP، وقارن.

## بنستخدمه فين في الشغل

- جدولة المهام والمواعيد.
- ضغط البيانات (Huffman، DEFLATE، ZIP).
- توزيع الموارد (CPU، bandwidth) بأولويات.
- تحسين الشبكات (MST).
- Routing (Dijkstra، A*).
- تخصيص الذاكرة (First Fit، Best Fit).
- أنظمة الدفع والـ Coin Change في الصرافات.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Dijkstra بتعتبر Greedy؟ لأنها بتاخد أقل عقدة مسافة من الـ Heap، وبتثبت إنها نهائية. البرهان إن لو فيه مسار أقصر ليها، كان اكتشفناه قبل كده. الأوزان السالبة بتكسر البرهان ده، لأن مسار أطول ممكن يبقى أرخص بعدين — عشان كده محتاج Bellman-Ford.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">في Activity Selection، الترتيب الصح؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr1" value="1"><span>بوقت البداية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr1" value="2"><span>بالمدة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr1" value="3"><span>بوقت النهاية</span></label>
</div>
<p class="quiz__explain">الأسرع انتهاءً بيسيب وقت أطول.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">أشهر مسألة Greedy بتفشل فيها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr2" value="1"><span>Fractional Knapsack</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr2" value="2"><span>0/1 Knapsack</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr2" value="3"><span>Huffman</span></label>
</div>
<p class="quiz__explain">لازم DP.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">شرط صحة Greedy؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr3" value="1"><span>القرار المحلي بيوصل لحل أمثل عام</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr3" value="2"><span>البيانات مرتبة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr3" value="3"><span>المسألة صغيرة</span></label>
</div>
<p class="quiz__explain">Greedy Choice Property.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Huffman بتستخدم أنهي هيكل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr4" value="1"><span>Stack</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr4" value="2"><span>Queue</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr4" value="3"><span>Heap</span></label>
</div>
<p class="quiz__explain">عشان تاخد أقل وزن كل مرة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Coin Change [1,3,4] وعايز 6، Greedy بترجع كام عملة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr5" value="1"><span>2</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr5" value="2"><span>3</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr5" value="3"><span>4</span></label>
</div>
<p class="quiz__explain">4+1+1، والأفضل 3+3.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مجدول المواعيد" >}}
اعمل برنامج بياخد مواعيد اجتماعات، ويختار أكبر عدد ممكن.

**معايير النجاح:**
- قراءة المواعيد من ملف (بداية، نهاية، اسم).
- اختيار أكبر عدد من غير تعارض.
- طباعة المواعيد المختارة والوقت الفاضي بينهم.
- مقارنة بـ DP على 20 موعد للتأكد من الأمثلية.

**تحدي إضافي:** كل موعد ليه قيمة، وعايز أعلى قيمة مش أكبر عدد (Weighted Interval Scheduling). هنا Greedy بتفشل، فمحتاج DP.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تعرف إن Greedy هتشتغل على مسألة؟

**الإجابة:** بتحاول تلاقي مثال بيّنها غلط. لو مالقيتش، بتحاول تثبت بـ Exchange Argument: تاخد أي حل أمثل، وتبدّل عنصر بالقرار الجشع، وتشوف لو الحل اتدهور. لو مابيتدهورش، يبقى Greedy صح.

اللي بيفرّقك: إنك تقول إن المحاولة مش حظ، هي إثبات. والفرق بين Greedy وDP عملياً: DP آمن دايماً بس أغلى، Greedy رخيص بس محتاج برهان.
{{< /interview >}}

{{< summary >}}
- Greedy بتاخد قرار محلي وبتكمل.
- بتحتاج خاصية الاختيار الجشع والبنية التحتية المثلى.
- الترتيب الصح هو كل الحكاية.
- بتفشل في 0/1 Knapsack وCoin Change العادي.
{{< /summary >}}

{{< again >}}
تخيل إنك بتصطف في طابور. لو كل واحد اختار أسرع شباك فاضي، الطابور بيتحرك. الفكرة بسيطة، لكن لو فيه شباك ليه شروط، الاختيار الأسرع ممكن يوقفك. Greedy كده: اختيار سريع، ونتيجته بتعتمد على إن القرار بيّن سليم.
{{< /again >}}

{{< grandma >}}
زي ما تحط أكبر حاجة في الشنطة الأول. لو الشنطة بتاخد أي حاجة بأي حجم، ده أحسن. لو الحاجات كاملة ومابتتجزأش، ممكن تختار حاجة كبيرة وتندم، لأن حاجتين صغيرين كانوا أنفع.
{{< /grandma >}}
