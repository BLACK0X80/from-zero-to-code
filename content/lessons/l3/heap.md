---
title: "Heap"
level: "L3"
weight: 8
date: 2026-12-09
tags: ["data-structures"]
description: "Heap هي شجرة بتخلي أكبر عنصر (أو أصغر) دايماً فوق. منها جاي Priority Queue، وكل مكان بيحتاج «الأهم الأول»."
reviewed: false
---

{{< learn >}}
- تفهم خصائص Min-Heap وMax-Heap.
- تنفذ Heap بمصفوفة من غير مؤشرات.
- تعرف تعقيد الإضافة والحذف والبناء.
- تفهم Heap Sort وTop K.
{{< /learn >}}

{{< prereq >}}
درس الشجر ودرس المصفوفات.
{{< /prereq >}}

## المشكلة

عندك طابور مهام، وكل مهمة ليها أولوية. عايز دايماً تنفّذ المهمة الأعلى أولوية.

لو استخدمت قائمة مرتبة، الإضافة O(n). لو استخدمت مصفوفة غير مرتبة، البحث عن الأعلى O(n).

Heap بيديك الاتنين O(log n): إضافة O(log n)، وإخراج الأعلى O(log n).

## محاولتك الأولى

بتستخدم مصفوفة و`max()` كل مرة. ده O(n) لكل استخراج. مع 100 ألف مهمة، ده بطيء.

الـ Heap بتحفظ الترتيب داخلياً، فالأعلى دايماً في الجذر، وبتوصل له في O(1).

## التشبيه

الـ Heap زي هرم فيه موظفين. المدير فوق، وتحته ناس، وكل واحد مسؤول عن اللي تحته. المدير دايماً أعلى واحد، لكن الموظف اللي تحت مش بالضرورة مرتب.

لو المدير مشي، بيطلع اللي بعده من فوق، وياخد مكانه حد من تحت.

**فين التشبيه بيقف؟** الهرم مش شجرة ثنائية بالضرورة. الـ Binary Heap شجرة ثنائية، بس مش مرتبة بالكامل، فيها شرط واحد بس.

## الرسمة

```text
Max-Heap:
        50
       /  \
      30   40
     / \  / \
    10 20 35 5

كل عقدة أكبر من أطفالها.

مصفوفة:
[50, 30, 40, 10, 20, 35, 5]

للعقدة في الفهرس i:
أطفالها: 2i+1 و2i+2
أبوها: (i-1)//2

i=1 (30): أطفال 3, 4 → 10, 20
i=2 (40): أطفال 5, 6 → 35, 5
```

## التتبع بالإيد

**الإضافة (Push):** ضيف في الآخر، وطلّع لفوق (Bubble Up) لحد ما يبقى في مكانه.

```text
أضف 45 في Max-Heap:

[50, 30, 40, 10, 20, 35, 5, 45]

45 في الفهرس 7، أبوها في (7-1)//2 = 3 (قيمته 10)
45 > 10 → بدّل
[50, 30, 40, 45, 20, 35, 5, 10]

45 في الفهرس 3، أبوها في (3-1)//2 = 1 (قيمته 30)
45 > 30 → بدّل
[50, 45, 40, 30, 20, 35, 5, 10]

45 في الفهرس 1، أبوها في 0 (قيمته 50)
45 < 50 → وقف
```

**الحذف (Pop):** شيل الجذر، حط آخر عنصر مكانه، ونزّله (Bubble Down).

```text
شيل 50 من [50, 45, 40, 30, 20, 35, 5, 10]:

حط 10 مكان الجذر:
[10, 45, 40, 30, 20, 35, 5]

10 < أكبر طفل (45) → بدّل
[45, 10, 40, 30, 20, 35, 5]

10 < أكبر طفل (30) → بدّل
[45, 30, 40, 10, 20, 35, 5]
```

| العملية | التعقيد |
|---|---|
| top | O(1) |
| push | O(log n) |
| pop | O(log n) |
| بناء Heap من مصفوفة | O(n) |

## المعنى العلمي

الـ Heap هو شجرة ثنائية كاملة (كل المستويات مليانة ما عدا الأخير، ومليان من الشمال)، وفيها شرط الـ heap:

- **Min-Heap**: الأب أصغر من أطفاله.
- **Max-Heap**: الأب أكبر من أطفاله.

الشكل الكامل هو اللي بيسمح بالتمثيل في مصفوفة من غير مؤشرات. الطفل الشمال في `2i+1`، واليمين في `2i+2`. مفيش فراغات.

**بناء Heap من مصفوفة:** لو عندك n عنصر، مش محتاج تضيفهم واحد واحد (O(n log n)). بتعمل Bubble Down على نص العناصر من الآخر (O(n)). ده اسمه **Heapify**.

**التطبيقات:**

1. **Priority Queue**: أشهر استخدام.
2. **Heap Sort**: O(n log n)، وبـ O(1) ذاكرة إضافية.
3. **Top K**: أكبر k عنصر في O(n log k).
4. **Dijkstra**: بيستخدم Priority Queue.
5. **Median Finder**: بتربط بين Min-Heap وMax-Heap.
6. **Merge K Sorted Lists**.

في بايثون، `heapq` هي Min-Heap. مفيش Max-Heap جاهزة، بس في حيلة: خزّن الأرقام بالسالب.

{{< warning title="غلطة شائعة: Heap مرتبة" >}}
الـ Heap **مش مرتبة**. الشرط الوحيد إن الأب أكبر (أو أصغر) من أطفاله.

`[50, 30, 40, 10, 20, 35, 5]` مصفوفة Heap صحيحة، لكنها مش مرتبة. لو لفيت عليها من الأول للآخر، هتلاقي أرقام مش بالترتيب.

لو عايز مرتب، اطلع من الـ Heap واحد واحد، أو استخدم Heap Sort.
{{< /warning >}}

## كود

```python
import heapq


def max_heap_push(heap, value):
    heapq.heappush(heap, -value)


def max_heap_pop(heap):
    return -heapq.heappop(heap)


def top_k(values, k):
    if k <= 0:
        return []
    return heapq.nlargest(k, values)


def kth_largest(values, k):
    return heapq.nsmallest(k, values)[-1]


numbers = [5, 1, 9, 3, 7, 2, 8]
print(top_k(numbers, 3))
print(kth_largest(numbers, 2))


class MinHeap:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)
        self._bubble_up(len(self.items) - 1)

    def pop(self):
        if not self.items:
            raise IndexError("Heap فاضي")
        top = self.items[0]
        last = self.items.pop()
        if self.items:
            self.items[0] = last
            self._bubble_down(0)
        return top

    def peek(self):
        if not self.items:
            raise IndexError("Heap فاضي")
        return self.items[0]

    def _bubble_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.items[index] >= self.items[parent]:
                break
            self.items[index], self.items[parent] = self.items[parent], self.items[index]
            index = parent

    def _bubble_down(self, index):
        size = len(self.items)
        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2
            if left < size and self.items[left] < self.items[smallest]:
                smallest = left
            if right < size and self.items[right] < self.items[smallest]:
                smallest = right
            if smallest == index:
                break
            self.items[index], self.items[smallest] = self.items[smallest], self.items[index]
            index = smallest


heap = MinHeap()
for value in [5, 1, 9, 3, 7]:
    heap.push(value)

print(heap.pop(), heap.pop(), heap.peek())
```

`heapq` في بايثون بتشتغل على قائمة عادية، ومش بتحتاج كلاس. `heappush` و`heappop` بيحافظوا على شرط الـ heap.

## التعقيد

| العملية | التعقيد |
|---|---|
| peek | O(1) |
| push | O(log n) |
| pop | O(log n) |
| build heap | O(n) |
| Heap Sort | O(n log n) |
| Top K (n عنصر، k مطلوب) | O(n log k) |

## تمارين

**سهل:** استخدم `heapq` لجمع 5 أكبر أرقام في قائمة من 100 رقم.

**متوسط:** نفّذ Max-Heap بإيدك، وقارن النتيجة بـ `heapq` بالسالب.

**تحدي:** نفّذ Median Finder: دالة `add(x)` و`median()` في O(log n). استخدم Min-Heap وMax-Heap.

{{< solution >}}

**سهل:** `heapq.nlargest` بتجيب أكبر 5 أرقام من غير ما ترتب القائمة كلها.

```python
import heapq
import random

random.seed(0)
numbers = [random.randint(1, 1000) for _ in range(100)]

top_five = heapq.nlargest(5, numbers)
print(top_five)
print(sorted(numbers)[-5:])
```

السطرين بيدوا نفس الأرقام، بس `nlargest` بتشتغل `O(n log k)` والترتيب الكامل `O(n log n)`. لما `k` صغيرة و`n` كبيرة، الفرق كبير.

`nlargest` بترجع القايمة **بترتيب تنازلي** (الأكبر الأول)، عكس `sorted()[-5:]` اللي بيدي تصاعدي.

**متوسط:** Max-Heap بإيدك.

```python
class MaxHeap:
    def __init__(self):
        self.data = []

    def push(self, value):
        self.data.append(value)
        index = len(self.data) - 1
        while index > 0:
            parent = (index - 1) // 2
            if self.data[parent] >= self.data[index]:
                break
            self.data[parent], self.data[index] = self.data[index], self.data[parent]
            index = parent

    def pop(self):
        if not self.data:
            raise IndexError("الـ heap فاضي")
        top = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            index = 0
            while True:
                left = 2 * index + 1
                right = 2 * index + 2
                biggest = index
                if left < len(self.data) and self.data[left] > self.data[biggest]:
                    biggest = left
                if right < len(self.data) and self.data[right] > self.data[biggest]:
                    biggest = right
                if biggest == index:
                    break
                self.data[index], self.data[biggest] = self.data[biggest], self.data[index]
                index = biggest
        return top


heap = MaxHeap()
for value in [5, 3, 9, 1, 7, 2]:
    heap.push(value)

print([heap.pop() for _ in range(6)])
```

الناتج `[9, 7, 5, 3, 2, 1]`، يعني تنازلي، وده الصح لـ Max-Heap.

المقارنة بـ `heapq` بالسالب:

```python
import heapq

values = [5, 3, 9, 1, 7, 2]
negated = [-value for value in values]
heapq.heapify(negated)
result = [-heapq.heappop(negated) for _ in range(len(negated))]
print(result)
```

الناتج `[9, 7, 5, 3, 2, 1]`، نفس النتيجة.

`heapq` في بايثون **Min-Heap** بس. عشان تحصل على Max-Heap، بتخزن الأرقام بالسالب. أصغر سالب (`-9`) بيمثل أكبر رقم (`9`)، فلما تسحب وتنفي السالب، بتطلع الأكبر.

`heapify` بتعمل heap من قائمة موجودة في `O(n)` بدل `O(n log n)` لو ضفتهم واحد واحد. لو عندك القائمة جاهزة، استخدمها دايماً.

الفروق بين التنفيذين: تنفيذي بيحتفظ بـ `data` مرتبة كـ heap دايماً، و`heapq` بتعمل نفس الحاجة بس بكود محسّن بـ C. للاستخدام الحقيقي، `heapq` أسرع وأضمن.

**تحدي:** Median Finder بـ Min-Heap وMax-Heap.

```python
import heapq


class MedianFinder:
    def __init__(self):
        self.lower = []
        self.upper = []

    def add(self, value):
        heapq.heappush(self.lower, -value)
        heapq.heappush(self.upper, -heapq.heappop(self.lower))
        if len(self.upper) > len(self.lower):
            heapq.heappush(self.lower, -heapq.heappop(self.upper))

    def median(self):
        if len(self.lower) > len(self.upper):
            return -self.lower[0]
        return (-self.lower[0] + self.upper[0]) / 2


finder = MedianFinder()
for value in [5, 2, 9, 1, 7, 3]:
    finder.add(value)
    print(value, finder.median())
```

الناتج:
```text
5 5
2 3.5
9 5
1 3.5
7 5
3 4.0
```

تحقق: بعد `[5, 2]` الوسيط `(2+5)/2 = 3.5`. بعد `[5,2,9]` الوسيط `5`. بعد `[5,2,9,1]` الوسيط `(2+5)/2 = 3.5`. بعد `[5,2,9,1,7]` الوسيط `5`. بعد `[5,2,9,1,7,3]` الوسيط `(3+5)/2 = 4.0`. كله صح.

**المنطق:** `lower` بيحتفظ بالنص الأصغر (كـ Max-Heap بالسالب)، و`upper` بالنص الأكبر (Min-Heap).

عشان الوسيط في `O(1)`، لازم:
1. `lower` فيه نفس عدد `upper`، أو واحد زيادة.
2. كل عنصر في `lower` أصغر أو يساوي كل عنصر في `upper`.

الخطوات في `add`:
1. ضيف في `lower`.
2. انقل الأكبر من `lower` لـ `upper` (وده بيضمن الشرط التاني).
3. لو `upper` بقى أطول، رجّع الأصغر منه لـ `lower` (وده بيضمن الشرط الأول).

النتيجة: الوسيط دايماً في قمة `lower`، أو متوسط قمتي الاتنين.

الوقت: `add` = `O(log n)` لأن كل عملية heap لوجاريتمية. `median` = `O(1)`.

**ليه ده مهم؟** لو حسبت الوسيط بـ `sorted` في كل مرة، كان `O(n log n)` لكل إضافة. مع مليون إضافة، الفرق بين ثانية وسنة تقريباً.

{{< /solution >}}

## بنستخدمه فين في الشغل

- Priority Queue في أنظمة التشغيل.
- Dijkstra وA* (أقصر مسار).
- Task Scheduler (المهام الأعلى أولوية).
- Top K (بحث، توصيات، إحصائيات).
- Bandwidth Management في الشبكات.
- Simulation (الأحداث الأقرب وقتاً).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه بناء Heap من مصفوفة O(n) مش O(n log n)؟ لأن أغلب العقد في المستويات الأخيرة، وهي مش محتاجة تنزل كتير. الحساب: الشغل = مجموع (n/2^h × h) = O(n). ده من أجمل النتايج في تحليل الخوارزميات.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="1">
<p class="quiz__question">في Max-Heap، الجذر هو؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="hp1" value="1"><span>أكبر عنصر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="hp1" value="2"><span>أصغر عنصر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="hp1" value="3"><span>العنصر الأوسط</span></label>
</div>
<p class="quiz__explain">ده شرط الـ heap.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`push` في Heap تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="hp2" value="1"><span>O(1)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="hp2" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="hp2" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">بيطلع لفوق في الارتفاع.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">بناء Heap من n عنصر تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="hp3" value="1"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="hp3" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="hp3" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">Heapify من النص.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`heapq` في بايثون هي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="hp4" value="1"><span>Min-Heap</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="hp4" value="2"><span>Max-Heap</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="hp4" value="3"><span>شجرة متوازنة</span></label>
</div>
<p class="quiz__explain">للـ Max، استخدم السالب.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Heap مرتبة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="hp5" value="1"><span>أيوه دايماً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="hp5" value="2"><span>أيوه لو Max</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="hp5" value="3"><span>لأ، فيها شرط الأب بس</span></label>
</div>
<p class="quiz__explain">الترتيب الكامل مش مطلوب.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مهام بأولويات" >}}
اعمل مدير مهام بيستخدم Heap، وبيطبع المهام بالترتيب.

**معايير النجاح:**
- إضافة مهمة (اسم، أولوية).
- تنفيذ أعلى مهمة.
- عرض أعلى 3 مهام.
- مقارنة الأداء مع قائمة مرتبة على 10 آلاف مهمة.

**تحدي إضافي:** ضيف تأجيل مهمة (إعادة إضافتها بأولوية أقل).
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تلاقي متوسط تيار من أرقام في O(log n) لكل رقم جديد؟

**الإجابة:** بـ Heapين: Max-Heap للنص الأصغر، وMin-Heap للنص الأكبر. بتخلي الفرق بين حجمهم 1 على الأكثر. المتوسط من أعلى الـ Max أو من متوسط الاتنين.

اللي بيفرّقك: إنك تذكر إن التوزيع لازم يفضل متوازن بعد كل إضافة، وإن ده بيضمن إن العنصر الأوسط دايماً في الجذر.
{{< /interview >}}

{{< summary >}}
- Heap = شجرة كاملة + شرط الأب.
- top O(1)، push/pop O(log n).
- بناء O(n)، مش O(n log n).
- `heapq` Min-Heap، وMax بالسالب.
{{< /summary >}}

{{< again >}}
تخيل إنك بتختار أطول طالب في الفصل. لو الفصل مرتب بالطول، أول واحد هو الجواب. الـ Heap مش مرتبة بالكامل، بس بتضمن إن الأطول واقف في الأول دايماً. عشان كده أعلى أولوية دايماً جاهزة.
{{< /again >}}

{{< grandma >}}
زي ما تحط أكبر طبق فوق في الدولاب. مش مهم ترتيب الأطباق كلها، المهم اللي عايزه دايماً فوق.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [VisuAlgo — NUS](https://visualgo.net/) — تشغيل الهياكل خطوة بخطوة
- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
