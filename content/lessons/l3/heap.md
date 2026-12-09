---
title: "Heap"
level: "L3"
weight: 8
date: 2026-04-11
tags: ["data-structures"]
description: "Heap هي شجرة بتخلي أكبر عنصر (أو أصغر) دايماً فوق. منها جاي Priority Queue، وكل مكان بيحتاج «الأهم الأول»."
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
