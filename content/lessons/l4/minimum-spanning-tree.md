---
title: "Minimum Spanning Tree"
level: "L4"
weight: 17
date: 2026-12-09
tags: ["algorithms", "graphs"]
description: "MST هي أقل شبكة بتربط كل العقد بدون دوائر. Kruskal بياخد أرخص ضلع، وPrim بيكبر الشجرة من عقدة."
reviewed: false
---

{{< learn >}}
- تفهم يعني إيه شجرة ممتدة وأقل شجرة ممتدة.
- تنفذ Kruskal باستخدام Union-Find.
- تنفذ Prim باستخدام Heap.
- تعرف إمتى تختار كل واحد.
{{< /learn >}}

{{< prereq >}}
درس تمثيل الـ Graph ودرس Greedy ودرس Heap.
{{< /prereq >}}

## المشكلة

عندك 8 أحياء، وعايز توصلهم بكابلات كهرباء بأقل تكلفة. ممكن توصّل كل حي بكل حي تاني، بس ده مكلف جداً، وأغلب الكابلات مش محتاجة.

محتاج شبكة تربط كل الأحياء، بأقل مجموع أطوال، وبدون دوائر (دايرة معناها كابل زايد).

ده بالظبط **Minimum Spanning Tree**.

## محاولتك الأولى

بتاخد أرخص ضلع، وبعدين اللي بعده، لحد ما كل حاجة متوصلة. ده Greedy. بس لازم تتجنب تكوين دايرة: لو الضلع اللي بترميه بيوصل عقدتين متوصلتين بالفعل، ارميه.

المشكلة: إزاي تعرف بسرعة إن عقدتين متوصلتين؟ في Graph كبير، اللف على المسار بيبقى بطيء.

الحل: **Union-Find** (Disjoint Set)، بيعرفك في O(α(n)) تقريباً O(1).

## التشبيه

تخيل إنك بتوصل قرى بطرق. كل طريق ليه تكلفة. عايز أقل تكلفة تربط الكل.

**Kruskal**: بترتّب كل الطرق من الأرخص، وبتفتح الأرخص لو مش بيعمل دايرة. زي ما تختار الطرق بالترتيب.

**Prim**: بتبدأ من قرية، وبتختار أرخص طريق يوصلك لقرية جديدة. زي ما الشجرة بتكبر.

**فين التشبيه بيقف؟** القرى ثابتة. في MST، ممكن يكون فيه أكتر من شجرة بأقل تكلفة (لو فيه أضلاع متساوية)، لكن **التكلفة** واحدة.

## الرسمة

```text
Graph:
    A ──1── B
    │ ╲     │
    4  3    2
    │   ╲   │
    C ──5── D

الأضلاع مرتبة: (A,B,1), (B,D,2), (A,D,3), (A,C,4), (C,D,5)

Kruskal:
خد (A,B,1) → مفيش دايرة
خد (B,D,2) → مفيش دايرة
خد (A,D,3) → دايرة A-B-D-A، ارميه
خد (A,C,4) → مفيش دايرة
النتيجة: 3 أضلاع، مجموع 1+2+4 = 7

الشجرة:
    A ──1── B
    │       │
    4       2
    │       │
    C       D
```

## التتبع بالإيد

**Kruskal:**

```text
1. رتّب كل الأضلاع بالوزن.
2. لكل ضلع:
     لو العقدتين في مجموعتين مختلفتين (Union-Find):
        خده، ووحّد المجموعتين.
3. وقف لما يبقى عندك n-1 ضلع.
```

**مثال بالأرقام:**

```text
العقد: A, B, C, D
الأضلاع: (A,B,1), (B,D,2), (A,D,3), (A,C,4), (C,D,5)

البداية: كل عقدة مجموعتها لوحدها {A}, {B}, {C}, {D}

(A,B,1): A وB مختلفين → خده، دمج {A,B}
(B,D,2): {A,B} و{D} مختلفين → خده، دمج {A,B,D}
(A,D,3): A وD في نفس المجموعة → ارميه
(A,C,4): {A,B,D} و{C} مختلفين → خده، دمج الكل
النتيجة: 3 أضلاع. وقف.
```

**Prim:**

```text
1. ابدأ من أي عقدة.
2. حط كل أضلاعها في Heap.
3. اطلع أرخص ضلع يوصل لعقدة جديدة.
4. ضيف العقدة وأضلاعها للـ Heap.
5. كرر لحد ما كل العقد تبقى في الشجرة.
```

**مثال:**

```text
البداية: A
Heap: (A,B,1), (A,C,4), (A,D,3)  ← مرتب: 1, 3, 4

اطلع (A,B,1): B جديد → ضيف B، وأضلاعه: (B,D,2)
Heap: (B,D,2), (A,D,3), (A,C,4)

اطلع (B,D,2): D جديد → ضيف D
Heap: (A,D,3), (A,C,4), (C,D,5)

اطلع (A,D,3): D موجود → ارميه
اطلع (A,C,4): C جديد → ضيف C
خلصت. المجموع 1+2+4 = 7.
```

## المعنى العلمي

الشجرة الممتدة (Spanning Tree) هي شجرة بتوصل كل عقد Graph. الشجرة فيها n-1 ضلع بالظبط، ومفيش دوائر.

**MST** هي الشجرة اللي مجموع أوزانها أقل ما يمكن.

**Kruskal** و**Prim** كلاهما Greedy، والاتنين بيدوا نفس التكلفة (ممكن يختلفوا في الشكل لو فيه أضلاع متساوية). البرهان بيعتمد على **Cut Property**: أرخص ضلع بيقطع أي قسم من الـ Graph لازم يكون في MST.

**التعقيد:**

| الخوارزمية | الوقت | مناسب لـ |
|---|---|---|
| Kruskal | O(m log m) | Graph قليل الأضلاع |
| Prim (Heap) | O((n+m) log n) | Graph كثيف |
| Prim (Matrix) | O(n²) | Graph كثيف جداً |

**Union-Find (Disjoint Set):** هيكل بيحفظ مجموعات منفصلة. عمليتين: `find(x)` بترجع ممثل المجموعة، و`union(a, b)` بتدمج مجموعتين. مع Union by Rank وPath Compression، التعقيد O(α(n))، وهي دالة بتكبر ببطء شديد، عملياً ثابتة.

**التطبيقات:** شبكات الكهرباء، الطرق، الكابلات، تصميم الدوائر، Clustering (Hierarchical)، تحليل الصور.

{{< warning title="غلطة شائعة: MST لأقصر مسار" >}}
MST بتقلل مجموع **كل** الأضلاع في الشبكة، مش المسافة بين عقدتين. المسافة بين عقدتين في MST ممكن تبقى أطول من المسافة بينهم في الـ Graph الأصلي.

مثال: عقدتين A وB بينهم ضلع مباشر طوله 5، وفيه طريق تاني A-C-D-B بطول 2+2+2=6. ممكن MST تختار A-C-D-B (لأنها بتبني الشبكة الكلية)، فالمسافة من A لـ B في MST = 6، مع إن فيه ضلع مباشر 5.

القاعدة: MST لربط الكل بأقل تكلفة كلية. أقصر مسار بين عقدتين = Dijkstra.
{{< /warning >}}

## كود

```python
class UnionFind:
    def __init__(self, nodes):
        self.parent = {node: node for node in nodes}
        self.rank = {node: 0 for node in nodes}

    def find(self, node):
        while self.parent[node] != node:
            self.parent[node] = self.parent[self.parent[node]]
            node = self.parent[node]
        return node

    def union(self, first, second):
        root_first = self.find(first)
        root_second = self.find(second)
        if root_first == root_second:
            return False
        if self.rank[root_first] < self.rank[root_second]:
            root_first, root_second = root_second, root_first
        self.parent[root_second] = root_first
        if self.rank[root_first] == self.rank[root_second]:
            self.rank[root_first] += 1
        return True


def kruskal(nodes, edges):
    uf = UnionFind(nodes)
    mst = []
    total = 0
    for u, v, weight in sorted(edges, key=lambda edge: edge[2]):
        if uf.union(u, v):
            mst.append((u, v, weight))
            total += weight
            if len(mst) == len(nodes) - 1:
                break
    return mst, total


import heapq


def prim(graph, start):
    visited = {start}
    heap = [(weight, start, neighbor) for neighbor, weight in graph[start]]
    heapq.heapify(heap)
    mst = []
    total = 0
    while heap and len(visited) < len(graph):
        weight, u, v = heapq.heappop(heap)
        if v in visited:
            continue
        visited.add(v)
        mst.append((u, v, weight))
        total += weight
        for neighbor, edge_weight in graph[v]:
            if neighbor not in visited:
                heapq.heappush(heap, (edge_weight, v, neighbor))
    return mst, total


nodes = ["A", "B", "C", "D"]
edges = [
    ("A", "B", 1),
    ("B", "D", 2),
    ("A", "D", 3),
    ("A", "C", 4),
    ("C", "D", 5),
]

print(kruskal(nodes, edges))

graph = {
    "A": [("B", 1), ("C", 4), ("D", 3)],
    "B": [("A", 1), ("D", 2)],
    "C": [("A", 4), ("D", 5)],
    "D": [("A", 3), ("B", 2), ("C", 5)],
}
print(prim(graph, "A"))
```

`UnionFind.find` بتستخدم Path Compression: بتخلي كل عقدة تشاور على الجذر مباشرة، فالبحث بعد كده بيبقى أسرع.

`kruskal` بترتّب الأضلاع مرة واحدة، وبعدها بتلف عليها. `prim` بتبني الشجرة بزيادة عقدة واحدة في كل خطوة.

## التعقيد

| الخوارزمية | الوقت | المساحة |
|---|---|---|
| Kruskal | O(m log m) | O(n) |
| Prim (Heap) | O((n + m) log n) | O(n) |
| Union-Find (عملية) | O(α(n)) ≈ O(1) | O(n) |

## تمارين

**سهل:** نفّذ Kruskal على Graph فيه 5 عقد، واطبع الشجرة والمجموع.

**متوسط:** نفّذ Prim، وقارن النتيجة بـ Kruskal على نفس الـ Graph.

**تحدي:** عندك شبكة مدن وتكاليف كابلات. لقّي MST، وبعدها زوّد قيد «ممنوع كابل بين مدينتين»، ولقّي MST تاني.

{{< solution >}}

**سهل:** Kruskal على graph فيه 5 عقد.

```python
class DisjointSet:
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size
        self.components = size

    def find(self, node):
        while self.parent[node] != node:
            self.parent[node] = self.parent[self.parent[node]]
            node = self.parent[node]
        return node

    def union(self, first, second):
        root_first = self.find(first)
        root_second = self.find(second)
        if root_first == root_second:
            return False
        if self.rank[root_first] < self.rank[root_second]:
            root_first, root_second = root_second, root_first
        self.parent[root_second] = root_first
        if self.rank[root_first] == self.rank[root_second]:
            self.rank[root_first] += 1
        self.components -= 1
        return True


nodes = ["A", "B", "C", "D", "E"]
edges = [
    ("A", "B", 1), ("A", "C", 3), ("B", "C", 1), ("B", "D", 4),
    ("C", "D", 1), ("D", "E", 2), ("C", "E", 5),
]
position = {name: index for index, name in enumerate(nodes)}


def kruskal(nodes, edges):
    forest = DisjointSet(len(nodes))
    chosen = []
    total = 0
    for start, end, weight in sorted(edges, key=lambda edge: edge[2]):
        if forest.union(position[start], position[end]):
            chosen.append((start, end, weight))
            total += weight
    return chosen, total


tree, total = kruskal(nodes, edges)
print(tree)
print(total)
```

الناتج:
```text
[('A', 'B', 1), ('B', 'C', 1), ('C', 'D', 1), ('D', 'E', 2)]
5
```

**الشجرة:** `A-B` (1)، `B-C` (1)، `C-D` (1)، `D-E` (2). المجموع `5`.

**التحقق:** الشجرة فيها 4 أضلاع لـ 5 عقد (`n-1`). الأضلاع المستبعدة: `A-C` (3)، `B-D` (4)، `C-E` (5). كلها كانت هتخلق دايرة:

- `A-C`: `A-B-C` موجودة، فإضافة `A-C` بتقفل الدايرة.
- `B-D`: `B-C-D` موجودة.
- `C-E`: `C-D-E` موجودة.

**إزاي Kruskal بيشتغل؟** بيرتب كل الأضلاع بالوزن، وبيمشي عليها. بيضيف الضلع لو مش بيكوّن دايرة (طرفينه في مجموعتين مختلفتين). بيوقف لما يبقى عنده `n-1` ضلع.

**إزاي Union-Find بيكتشف الدايرة؟** `find` بترجع "الجذر" (ممثل المجموعة) لكل عقدة. لو `find(a) == find(b)`، يبقى الاتنين في نفس المجموعة، وإضافة الضلع بتقفل دايرة.

**`path compression` في `find`:** `self.parent[node] = self.parent[self.parent[node]]` بتخلي العقدة تشاور على جدها، مش على أبوها. ده بيقصّر الشجرة، فالبحث التالي أسرع. التعقيد بيبقى `O(α(n))`، حيث `α` هي دالة Ackermann العكسية، ودي عملياً أقل من 5 لأي `n` حقيقي.

**`union by rank`:** بتخلي الشجرة الأقصر تتعلق بالأطول، فبتقلل ارتفاع الشجرة. من غيرها، ممكن الشجرة تبقى خط مستقيم والبحث `O(n)`.

**متوسط:** Prim ومقارنته بـ Kruskal على نفس الـ graph.

```python
import heapq


def prim(nodes, edges, start):
    adjacency = {name: [] for name in nodes}
    for first, second, weight in edges:
        adjacency[first].append((weight, second))
        adjacency[second].append((weight, first))

    visited = {start}
    queue = [(weight, neighbor) for weight, neighbor in adjacency[start]]
    heapq.heapify(queue)
    chosen = []
    total = 0

    while queue and len(visited) < len(nodes):
        weight, node = heapq.heappop(queue)
        if node in visited:
            continue
        visited.add(node)
        chosen.append((node, weight))
        total += weight
        for next_weight, neighbor in adjacency[node]:
            if neighbor not in visited:
                heapq.heappush(queue, (next_weight, neighbor))

    return chosen, total


print(prim(nodes, edges, "A"))
```

الناتج:
```text
([(1, 'B'), (1, 'C'), (1, 'D'), (2, 'E')], 5)
```

**المجموع `5`، نفس Kruskal.** ده متوقع: الـ MST **وحيد** لو كل الأوزان مختلفة، ومجموعه ثابت مهما كانت الخوارزمية.

**الشكل مختلف:** Prim طلّع `B`، `C`، `D`، `E` بالترتيب، والـ Kruskal طلّع الأضلاع بترتيب الوزن. لكن مجموع الأوزان واحد.

**الفرق بينهم:**

- **Kruskal**: بيفكر في **الأضلاع**. بيرتب كل الأضلاع، وبيضيف الأرخص اللي مش بيعمل دايرة. مناسب للـ **graphs القليلة الأضلاع** (sparse)، لأنه بيرتب `E` ضلع: `O(E log E)`.
- **Prim**: بيفكر في **العقد**. بيبدأ من عقدة، وبيضيف أرخص ضلع بيوصل عقدة جديدة. مناسب للـ **graphs الكثيفة** (dense)، لأنه بيلف على الجيران: `O(E + V log V)` بـ heap، أو `O(V²)` من غير heap.

**النتيجة نفسها دايماً** (لو الـ graph موصولة). لو مش موصولة، الاتنين بيدوا **minimum spanning forest**، وده اللي بيحصل لو فيه عقد معزولة.

**تحدي:** شبكة مدن، MST، وبعدين قيد «ممنوع كابل بين مدينتين».

```python
def kruskal_without(nodes, edges, forbidden):
    forest = DisjointSet(len(nodes))
    chosen = []
    total = 0
    for start, end, weight in sorted(edges, key=lambda edge: edge[2]):
        if {start, end} == forbidden:
            continue
        if forest.union(position[start], position[end]):
            chosen.append((start, end, weight))
            total += weight
    return chosen, total, forest.components == 1


print(kruskal_without(nodes, edges, {"C", "D"}))
print(kruskal_without(nodes, edges, {"A", "B"}))
```

الناتج:
```text
([('A', 'B', 1), ('B', 'C', 1), ('D', 'E', 2), ('B', 'D', 4)], 8, True)
([('B', 'C', 1), ('C', 'D', 1), ('D', 'E', 2), ('A', 'C', 3)], 7, True)
```

**من غير `C-D` (وزن 1):** الـ MST الجديد مجموع **8** بدل 5. لازم نستخدم `B-D` بوزن 4 بدل `C-D` بوزن 1. الفرق `+3`.

**من غير `A-B` (وزن 1):** الـ MST الجديد مجموع **7** بدل 5. لازم نستخدم `A-C` بوزن 3 بدل `A-B` بوزن 1. الفرق `+2`.

**التحقق:** في الحالة الأولى، الأضلاع `A-B` (1)، `B-C` (1)، `D-E` (2)، `B-D` (4). مجموعها `8`. الشجرة موصولة (`components == 1`). لو حاولنا `C-E` (5) بدل `B-D`، كان المجموع `1+1+2+5 = 9`، أطول. فـ `8` هو الأمثل.

**الحالة التانية:** `B-C` (1)، `C-D` (1)، `D-E` (2)، `A-C` (3). مجموعها `7`. `A` متوصلة بـ `C`، والباقي متوصل. صح.

**إزاي بتتعامل مع القيود؟** الحل ده **بيستبعد** الضلع الممنوع من القائمة، وبعدين بيشغّل Kruskal عادي. ده صحيح لأن الـ MST على graph **بدون** الضلع ده هو الحل الأمثل تحت القيد.

**بس ده مش الحل الصح لكل أنواع القيود.** لو القيد "ممنوع كابل بين مدينتين" بس، الاستبعاد كفاية. لو القيد "لازم كابل بين مدينتين"، لازم **تضيف** الضلع أولاً، وبعدين تكمل Kruskal. لو القيد "عدد الكابلات الأزرق ≤ 3"، المسألة بقت **Constrained MST**، ومحتاجة DP على الحالات، مش Kruskal عادي.

**ملاحظة على التعقيد:** كل ما تضيف قيد، بتعيد Kruskal من الأول: `O(E log E)`. لو عندك 100 قيد، ده `O(100 × E log E)`. في أنظمة حقيقية، بتحاول تحسب MST مرة واحدة، وبعدين تعيد الحساب بس لو القيد بيأثر فعلاً على الشجرة.

{{< /solution >}}

## بنستخدمه فين في الشغل

- شبكات الكهرباء والمياه والإنترنت.
- تصميم الطرق والسكك الحديدية.
- تصميم الدوائر الإلكترونية.
- Clustering في تحليل البيانات.
- تحليل الصور (Image Segmentation).
- توصيل شبكات الحاسوب.
- تصميم شبكات التوزيع.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه MST مش أقصر مسار؟ لأن MST بتقلل مجموع كل الأضلاع، ممكن تضحي بمسار معين عشان المسار الكلي يبقى أرخص. ده زي ما توصل كل بيوت الشارع بماس كهربا بأقل طول، مش بتقلل المسافة من بيت لبيت.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Kruskal بتستخدم أنهي هيكل للدوائر؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mst1" value="1"><span>Heap</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mst1" value="2"><span>Union-Find</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mst1" value="3"><span>Stack</span></label>
</div>
<p class="quiz__explain">عشان تعرف المتوصلين.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">MST فيها كم ضلع؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mst2" value="1"><span>n - 1</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mst2" value="2"><span>n</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mst2" value="3"><span>n²</span></label>
</div>
<p class="quiz__explain">شجرة دايماً n-1.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Prim بتبدأ إزاي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mst3" value="1"><span>بأرخص ضلع في الكل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mst3" value="2"><span>بترتيب كل الأضلاع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mst3" value="3"><span>بعقدة واحدة، وبتكبر</span></label>
</div>
<p class="quiz__explain">الشجرة بتكبر من عقدة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">التعقيد Kruskal؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mst4" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mst4" value="2"><span>O(m log m)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mst4" value="3"><span>O(n + m)</span></label>
</div>
<p class="quiz__explain">ترتيب الأضلاع.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">MST بتقلل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mst5" value="1"><span>مجموع أوزان الأضلاع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mst5" value="2"><span>المسافة بين عقدتين</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mst5" value="3"><span>أقصر مسار</span></label>
</div>
<p class="quiz__explain">مش أقصر مسار.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: شبكة كابلات" >}}
اعمل برنامج بيصمم أرخص شبكة كابلات لمدن.

**معايير النجاح:**
- قراءة المدن وتكاليف الكابلات.
- Kruskal يطلع الشجرة والتكلفة.
- Prim يطلع نفس التكلفة (مش بالضرورة نفس الشكل).
- رسم نصي للشبكة.
- مقارنة الوقت على 1000 مدينة.

**تحدي إضافي:** ضيف قيد «عدد الكابلات لكل مدينة ≤ 3»، وشوف الحل بيتغير إزاي.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تربط n عقد بأقل تكلفة؟

**الإجابة:** بـ MST. Kruskal: رتّب الأضلاع، وخد الأرخص اللي مش بيعمل دايرة (بـ Union-Find). أو Prim: ابدأ من عقدة، وبكبر الشجرة بأرخص ضلع. الاتنين بيدوا نفس التكلفة.

اللي بيفرّقك: إنك تفرّق بين MST وأقصر مسار. MST بتقلل مجموع كل الأضلاع، والمشكلة مش مسافة بين عقدتين. ولو عايز أقصر مسار، دي Dijkstra.
{{< /interview >}}

{{< summary >}}
- MST = أقل شبكة تربط كل العقد.
- Kruskal: ترتيب + Union-Find.
- Prim: كبر الشجرة بـ Heap.
- n-1 ضلع، مفيش دوائر.
{{< /summary >}}

{{< again >}}
تخيل إنك بتوصل كل بيوت فيلم بكابل كهربا. مش بتوصل كل بيت بكل بيت، بتوصل شبكة بأقل طول، وكل بيت بياخد كهربا من الشبكة. MST كده: أقل كابلات، وكل حاجة متوصلة.
{{< /again >}}

{{< grandma >}}
زي ما توصل كل الأوض بالبيت بماس كهربا. مش بتعمل خط لكل أوضة من كل أوضة، بتوصلهم بسلك واحد بيعدّي على الكل، وبأقل طول. ده الـ MST بالظبط.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [CP-Algorithms](https://cp-algorithms.com/) — خوارزميات المسابقات
- [Algorithms — Princeton](https://algs4.cs.princeton.edu/) — الخوارزميات والـ Graph
