---
title: "Dijkstra"
level: "L4"
weight: 15
date: 2026-12-09
tags: ["algorithms", "graphs"]
description: "Dijkstra بيلاقي أقصر مسار في Graph بأوزان موجبة. الفكرة: دايماً خد أقرب عقدة لسه ما اتأكدتش، وحدّث جيرانها."
---

{{< learn >}}
- تفهم فكرة Relaxation.
- تنفذ Dijkstra بـ Priority Queue.
- تعرف ليه الأوزان السالبة بتكسرها.
- تحسب التعقيد بالتمثيلين.
{{< /learn >}}

{{< prereq >}}
درس BFS وDFS ودرس Heap ودرس تمثيل الـ Graph.
{{< /prereq >}}

## المشكلة

عندك خريطة مدن، والمسافات بينها مختلفة. عايز أقصر مسافة من مدينة معينة لكل المدن.

BFS بيشتغل بس لما كل الأضلاع نفس الوزن. لو فيه طريق 100 كم وطريق 10 كم، BFS مش هياخد ده في الحساب.

Dijkstra بتاخد الأوزان في الحساب، وبتديك أقصر مسافة صح.

## محاولتك الأولى

بتستخدم BFS وبتجمع الأوزان. المشكلة إن BFS بيمشي بعدد الأضلاع، مش بالوزن. ممكن يوصل لعقدة بواسطة طريق فيه 5 أضلاع مجموعهم 50، ويسجلها قبل طريق فيه 2 أضلاع مجموعهم 10.

الحل: بدل Queue عادية، استخدم Priority Queue (Heap) بتطلع أقرب عقدة بالمسافة الكلية.

## التشبيه

تخيل إنك بترش مية من نقطة في أنبوب. المية بتمشي أسرع في الأنابيب الواسعة. عايز تعرف المية بتوصل فين الأول.

Dijkstra كده: بتطلع أقرب نقطة لسه ما وصلناهاش، بتتأكد إنها نهائية، وبعدها بتستخدمها عشان تحدّث جيرانها.

**فين التشبيه بيقف؟** المية بتمشي فعلياً. Dijkstra بتفترض إن الوزن ثابت ومعروف، وإن مفيش سالب.

## الرسمة

```text
Graph:
    A ─5─ B
    │     │
    1     2
    │     │
    C ─1─ D

من A:
المسافات المبدئية: A=0، الباقي ∞

خطوة 1: خد A (0)
  B = 5، C = 1

خطوة 2: خد C (1)
  D = 1 + 1 = 2

خطوة 3: خد D (2)
  B = min(5, 2 + 2) = 4

خطوة 4: خد B (4)

النتيجة: A=0، C=1، D=2، B=4
المسار لـ B: A → C → D → B = 1+1+2 = 4 (أقصر من A→B=5)
```

## التتبع بالإيد

**الخطوات:**

```text
1. المسافة لكل العقد = ∞، والبداية = 0.
2. حط كل العقد في Min-Heap بمفتاح المسافة.
3. اطلع أقرب عقدة لم تتأكد.
4. علّمها نهائية.
5. لكل جار: لو مسافة الحالي + الوزن < المسافة المسجلة، حدّثها.
6. كرر لحد ما الـ Heap يفضى.
```

**الـ Relaxation:** ده اسم عملية التحديث. بتقول: «لقيت طريق أرخص، خد الجديد».

**مثال تاني:**

```text
A=0
B=10 (عبر A)
C=3 (عبر A)
من C: B = 3 + 1 = 4 ← أقل من 10
لما نطلع B من الـ Heap، مسافتها 4، ونعلّمها نهائية
```

**استخراج المسار:** بنحفظ `parent` لكل عقدة. لما نحدّث الجار، بنسجل إنه جاي من العقدة الحالية. في الآخر، بنمشي بالـ parent من الهدف للبداية ونعكس.

## المعنى العلمي

Dijkstra بتشتغل بشرط أساسي: **كل الأوزان موجبة** (أو صفر).

**ليه؟** لأنها بتأكد العقدة أول ما تطلع من الـ Heap. البرهان: لو المسافة المسجلة للعقدة هي الأصغر بين المتبقي، مفيش طريق تاني يوصلها بأرخص، لأن أي طريق لازم يعدّي بعقدة لسه في الـ Heap، ومسافتها ≥ الحالية، والأوزان موجبة، فالمجموع مش هينقص.

**لو فيه وزن سالب:** ممكن توصل لعقدة بعد ما أعلنتها نهائية، وتكتشف طريق أرخص ليها. البرهان بيسقط. الأوزان السالبة محتاجة **Bellman-Ford**.

**التعقيد:**

| التمثيل | الوقت |
|---|---|
| Adjacency List + Binary Heap | O((n+m) log n) |
| Adjacency Matrix (بدون Heap) | O(n²) |
| Fibonacci Heap | O(n log n + m) |

في Graph قليل الأضلاع، الـ Heap أنسب. في Graph كثيف (m قريب من n²)، المصفوفة قد تكون أسرع عملياً، لأن `n²` أقل من `n² log n`.

**المتغيرات:** A* هي Dijkstra مع Heuristic (تقدير المسافة للهدف)، وبتستخدم في الخرايط والألعاب. لما الـ Heuristic = 0، بترجع Dijkstra عادي.

{{< warning title="غلطة شائعة: Dijkstra بأوزان سالبة" >}}
لو فيه حتى ضلع واحد بوزن سالب، Dijkstra ممكن ترجع مسافات غلط. مش هترمي error، هتطلع أرقام غلط.

```text
A → B وزن 2
A → C وزن 5
C → B وزن -10

Dijkstra: B = 2 (نهائية)
الحقيقة: A → C → B = 5 - 10 = -5
```

Dijkstra هتقول 2، والحقيقة -5.

القاعدة: لو فيه سالب، استخدم Bellman-Ford. ولو فيه دايرة سالبة، مفيش أقصر مسار أصلاً (بتلف وتنقص للأبد).
{{< /warning >}}

## كود

```python
import heapq


def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    parents = {node: None for node in graph}
    heap = [(0, start)]

    while heap:
        current_distance, node = heapq.heappop(heap)
        if current_distance > distances[node]:
            continue
        for neighbor, weight in graph[node]:
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                parents[neighbor] = node
                heapq.heappush(heap, (new_distance, neighbor))

    return distances, parents


def reconstruct_path(parents, target):
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = parents[node]
    return list(reversed(path))


graph = {
    "A": [("B", 5), ("C", 1)],
    "B": [("A", 5), ("D", 2)],
    "C": [("A", 1), ("D", 1)],
    "D": [("B", 2), ("C", 1)],
}

distances, parents = dijkstra(graph, "A")
print(distances)
print(reconstruct_path(parents, "B"))
print(reconstruct_path(parents, "D"))
```

`if current_distance > distances[node]: continue` بتتجاهل الإدخالات القديمة في الـ Heap. من غير السطر ده، الكود بيشتغل، بس بيعدي على إدخالات مكررة.

`reconstruct_path` بتمشي بالـ parent من الهدف لحد البداية، وبعدها بتعكس. النتيجة مسار من البداية للهدف.

## التعقيد

| العملية | التعقيد |
|---|---|
| كل عقدة تطلع من Heap | O(n log n) |
| كل ضلع يتفحص مرة | O(m log n) |
| الإجمالي | O((n + m) log n) |
| المساحة | O(n) |

## تمارين

**سهل:** نفّذ Dijkstra على Graph فيه 6 عقد، واطبع المسافات من عقدة معينة.

**متوسط:** عدّل Dijkstra بحيث تحسب **عدد المسارات الأقصر** لكل عقدة، مش المسافة بس.

**تحدي:** نفّذ A*، وقارنه بـ Dijkstra على شبكة كبيرة، وقيس عدد العقد اللي كل واحد بيزارها.

## بنستخدمه فين في الشغل

- تطبيقات الملاحة (Google Maps، Waze).
- Routing في الشبكات (OSPF).
- ألعاب: تحريك الشخصيات على خرايط.
- توصيل الحزم في الشبكات.
- تحليل التكاليف في سلاسل التوريد.
- أنظمة النقل العام (أقصر وقت).
- أي مسألة «أقصر مسار بأوزان موجبة».

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Dijkstra مش بتشتغل لو فيه سالب حتى لو مفيش دايرة سالبة؟ لأن الفكرة بتعتمد على إن أول ما عقدة تطلع من الـ Heap، مسافتها نهائية. مع السالب، ممكن طريق أطول عدد أضلاع يكون أرخص، فالنهائية بتتكسر. ده مش باج في التنفيذ، ده حد في البرهان نفسه.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">شرط Dijkstra الأساسي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dj1" value="1"><span>Graph مش موجه</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dj1" value="2"><span>كل الأوزان موجبة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dj1" value="3"><span>Graph متصل</span></label>
</div>
<p class="quiz__explain">السالب بيكسر البرهان.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Dijkstra بتستخدم أنهي هيكل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dj2" value="1"><span>Queue</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dj2" value="2"><span>Stack</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dj2" value="3"><span>Min-Heap</span></label>
</div>
<p class="quiz__explain">عشان تاخد أقرب مسافة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">تعقيد Dijkstra بـ List وHeap؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dj3" value="1"><span>O((n + m) log n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dj3" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dj3" value="3"><span>O(n + m)</span></label>
</div>
<p class="quiz__explain">Heap + فحص أضلاع.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Relaxation بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dj4" value="1"><span>بيحذف الأضلاع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dj4" value="2"><span>بيحدّث المسافة لو لقى طريق أرخص</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dj4" value="3"><span>بيرتب العقد</span></label>
</div>
<p class="quiz__explain">أرخص، خد الجديد.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">لو فيه وزن سالب، بديل Dijkstra؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dj5" value="1"><span>BFS</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dj5" value="2"><span>DFS</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dj5" value="3"><span>Bellman-Ford</span></label>
</div>
<p class="quiz__explain">بيتحمل السالب، وبيكشف الدوائر السالبة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: ملاحة" >}}
اعمل برنامج بيحسب أقصر مسار في خريطة مدن.

**معايير النجاح:**
- قراءة خريطة من ملف (مدينة، مدينة، مسافة).
- Dijkstra بيطلع المسافة والمسار لأي مدينة.
- طباعة المسار بالترتيب، مع مجموع المسافات.
- مقارنة مع BFS على خريطة كل أوزانها 1.

**تحدي إضافي:** ضيف قيد «طريق مقفول»، وخلّي البرنامج يحدّد أفضل مسار بديل.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تحسب أقصر مسار من عقدة لكل العقد في Graph بأوزان موجبة؟

**الإجابة:** Dijkstra بـ Min-Heap. المسافة لكل عقدة ∞ ما عدا البداية 0. اطلع أقرب عقدة، علّمها نهائية، وحدّث جيرانها لو لقيت طريق أرخص. التعقيد O((n+m) log n).

اللي بيفرّقك: إنك تذكر إنه مش بيشتغل مع الأوزان السالبة، وإن Bellman-Ford هو البديل اللي بيكشف الدوائر السالبة كمان.
{{< /interview >}}

{{< summary >}}
- Dijkstra = أقصر مسار بأوزان موجبة.
- Min-Heap + Relaxation.
- O((n+m) log n).
- السالب بيكسرها، فاستخدم Bellman-Ford.
{{< /summary >}}

{{< again >}}
تخيل إنك بتوصّل مية من صنبور لعدة حنفيات. بتفتح أقرب حنفية الأول، وبعدها اللي بعدها، لأنك بتعرف إنها وصلت. Dijkstra كده: دايماً بتتأكد من أقرب نقطة، وبعدها بتستخدمها.
{{< /again >}}

{{< grandma >}}
زي ما تروح السوق بأقصر طريق. مش بتمشي على طول وتقول «وصلت»، إنت بتشوف كل طريق ومسافته، وبتختار الأسرع. لو فيه طريق طويل بس قريب، ممكن تختاره لو أسرع فعلاً. دايماً بتقارن، ومش بتفترض.
{{< /grandma >}}
