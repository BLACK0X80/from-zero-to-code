---
title: "تمثيل الـ Graph"
level: "L3"
weight: 9
date: 2026-12-09
tags: ["data-structures", "graphs"]
description: "الـ Graph هو عقد وأضلاع. لكن التمثيل في الذاكرة هو اللي بيحدد سرعة كل خوارزمية عليه."
reviewed: false
---

{{< learn >}}
- تفرّق بين Adjacency Matrix وAdjacency List وEdge List.
- تحسب المساحة والوقت لكل تمثيل.
- تختار التمثيل حسب كثافة الـ Graph.
- تنفذ التمثيلات الثلاثة وتحوّل بينها.
{{< /learn >}}

{{< prereq >}}
درس نظرية الرسوم البيانية من L2، ودرس Hash Table.
{{< /prereq >}}

## المشكلة

عندك 5 آلاف مدينة و20 ألف طريق بينها. عايز تعرف إذا كان فيه طريق مباشر بين مدينتين، وتلف على كل جيران مدينة.

التمثيل اللي تختاره بيحدد: هتاخد 25 مليون خلية (كثير فاضي)، ولا 20 ألف علاقة بس؟

## محاولتك الأولى

بتستخدم مصفوفة `n×n`. مع 5000 مدينة، ده 25 مليون خلية، أغلبهم صفر. ومع 100 ألف مدينة، مستحيل.

## التشبيه

الـ Matrix زي جدول كبير فيه كل زوج. الـ List زي دفتر كل مدينة فيها صفحة مكتوب فيها جيرانها بس.

الجدول بيخليك تشوف أي زوج بسرعة، لكن بياخد مساحة أرض كبيرة. الدفتر بياخد مساحة على قد اللي موجود فعلاً.

**فين التشبيه بيقف؟** الجدول عمره ما بيكبر. الدفتر بيروح لصفحة، والوصول لصفحة معينة ممكن يكون محتاج فهرس (وده دور الـ Hash).

## الرسمة

```text
Graph:
    A ── B
    │    │
    C ── D

Adjacency Matrix (4×4):
    A B C D
A   0 1 1 0
B   1 0 0 1
C   1 0 0 1
D   0 1 1 0

Adjacency List:
A: [B, C]
B: [A, D]
C: [A, D]
D: [B, C]

Edge List:
[(A,B), (A,C), (B,D), (C,D)]
```

## التتبع بالإيد

| العملية | Matrix | List | Edge List |
|---|---|---|---|
| المساحة | O(n²) | O(n+m) | O(m) |
| هل فيه ضلع (u,v) | O(1) | O(deg(u)) | O(m) |
| لف على جيران u | O(n) | O(deg(u)) | O(m) |
| إضافة ضلع | O(1) | O(1) | O(1) |
| حذف ضلع | O(1) | O(deg(u)) | O(m) |
| لف على كل الأضلاع | O(n²) | O(n+m) | O(m) |

**مثال بالأرقام:** 5000 عقدة، 20000 ضلع.

- Matrix: 25 مليون خلية. لو كل خلية 1 بايت، ده 25 ميجا.
- List: 5000 قائمة + 40000 إدخال (كل ضلع مرتين في غير موجه). حوالي نص ميجا.

الفرق 50 ضعف.

**الكثافة (Density):** `m / (n(n-1)/2)` لغير الموجه.

| n | m | الكثافة | التمثيل الأنسب |
|---|---|---|---|
| 1000 | 500 | 0.001 | List |
| 1000 | 500000 | 1.0 | Matrix |
| 100 | 4950 | 1.0 | Matrix |
| 100000 | 200000 | 0.00004 | List |

## المعنى العلمي

**Adjacency Matrix** مناسبة لما:

- الـ Graph كثيف.
- بتسأل كتير «هل فيه ضلع؟».
- عدد العقد صغير (أقل من ألفين مثلاً).
- محتاج عمليات جبرية (مصفوفة التجاورية في رتبة، ضرب المصفوفات).

**Adjacency List** مناسبة لما:

- الـ Graph قليل الأضلاع (أغلب الحالات الحقيقية).
- بتلف على الجيران كتير (BFS/DFS/Dijkstra).
- عدد العقد كبير.

**Edge List** مناسبة لما:

- عندك خوارزمية بتلف على كل الأضلاع (Kruskal، Union-Find).
- بتقرا الـ Graph من ملف.

**الوزن:** في List، كل إدخال بيبقى `(الجار، الوزن)`. في Matrix، الخلية بتحمل الوزن، و0 أو `inf` معناها مفيش ضلع.

{{< warning title="غلطة شائعة: Matrix للشبكات الاجتماعية" >}}
في شبكة فيها مليون مستخدم، المصفوفة هتكون `10¹²` خلية. مستحيل في أي جهاز.

الشبكات الاجتماعية دايماً بتستخدم List، لأن كل مستخدم ليه مئات الأصدقاء بس.

القاعدة: لو عدد الأضلاع أقل من `n²/10`، استخدم List. غير كده، Matrix ممكن.
{{< /warning >}}

## كود

```python
from collections import defaultdict


class GraphMatrix:
    def __init__(self, n):
        self.n = n
        self.matrix = [[0] * n for _ in range(n)]

    def add_edge(self, u, v, weight=1):
        self.matrix[u][v] = weight
        self.matrix[v][u] = weight

    def has_edge(self, u, v):
        return self.matrix[u][v] != 0

    def neighbors(self, u):
        return [v for v in range(self.n) if self.matrix[u][v] != 0]


class GraphList:
    def __init__(self):
        self.adj = defaultdict(list)

    def add_edge(self, u, v, weight=1):
        self.adj[u].append((v, weight))
        self.adj[v].append((u, weight))

    def has_edge(self, u, v):
        return any(node == v for node, _ in self.adj[u])

    def neighbors(self, u):
        return list(self.adj[u])


edges = [(0, 1), (0, 2), (1, 3), (2, 3)]

matrix = GraphMatrix(4)
listed = GraphList()
for u, v in edges:
    matrix.add_edge(u, v)
    listed.add_edge(u, v)

print(matrix.has_edge(0, 1), matrix.has_edge(0, 3))
print(listed.has_edge(0, 1), listed.has_edge(0, 3))
print(matrix.neighbors(0))
print(listed.neighbors(0))


def matrix_to_list(matrix):
    result = defaultdict(list)
    for u, row in enumerate(matrix):
        for v, weight in enumerate(row):
            if weight:
                result[u].append((v, weight))
    return result


def list_to_matrix(adj, n):
    matrix = [[0] * n for _ in range(n)]
    for u in adj:
        for v, weight in adj[u]:
            matrix[u][v] = weight
    return matrix


converted = matrix_to_list(matrix.matrix)
print(dict(converted))
```

التحويل بين الاتنين O(n²)، لأنك لازم تلف على المصفوفة كلها. لو بتحول كتير، غالباً التمثيل غلط من الأول.

## التعقيد

| العملية | Matrix | List |
|---|---|---|
| مساحة | O(n²) | O(n+m) |
| has_edge | O(1) | O(deg) |
| neighbors | O(n) | O(deg) |
| BFS | O(n²) | O(n+m) |
| DFS | O(n²) | O(n+m) |
| Dijkstra (بدون Heap) | O(n²) | O(n² + m) |
| Dijkstra (بـ Heap) | O(n² log n) | O((n+m) log n) |

## تمارين

**سهل:** خد Graph فيه 5 عقد، واكتب تمثيله الثلاثة.

**متوسط:** نفّذ تحويل من Edge List لـ List، وقارن الوقت على 10 آلاف ضلع.

**تحدي:** خد Graph قليل الأضلاع، ونفّذ BFS بالتمثيلين، وقارن الوقت الحقيقي. اشرح الفرق.

{{< solution >}}

**سهل:** الـ Graph فيه 5 عقد في حلقة: A-B-C-D-E-A. التمثيلات التلاتة:

**1. Edge List** (قائمة أضلاع):

```python
edges = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("A", "E")]
print(edges)
```

**2. Adjacency List** (قائمة جيران لكل عقدة):

```python
nodes = ["A", "B", "C", "D", "E"]
adjacency = {node: [] for node in nodes}
for first, second in edges:
    adjacency[first].append(second)
    adjacency[second].append(first)
print(adjacency)
```

الناتج `{'A': ['B', 'E'], 'B': ['A', 'C'], 'C': ['B', 'D'], 'D': ['C', 'E'], 'E': ['D', 'A']}`.

**3. Adjacency Matrix** (مصفوفة):

```python
index = {node: position for position, node in enumerate(nodes)}
matrix = [[0] * len(nodes) for _ in nodes]
for first, second in edges:
    matrix[index[first]][index[second]] = 1
    matrix[index[second]][index[first]] = 1

for row in matrix:
    print(row)
```

الناتج:
```text
[0, 1, 0, 0, 1]
[1, 0, 1, 0, 0]
[0, 1, 0, 1, 0]
[0, 0, 1, 0, 1]
[1, 0, 0, 1, 0]
```

كل عقدة درجتها 2، لأن كل واحدة متصلة بجارين. المصفوفة متناظرة (`matrix[i][j] == matrix[j][i]`) لأن الـ graph غير موجهة.

**متوسط:** التحويل من Edge List لـ Adjacency List على 10 آلاف ضلع.

```python
import random
import time

random.seed(0)
edges = [(random.randrange(500), random.randrange(500)) for _ in range(10000)]

start = time.perf_counter()
adjacency = {}
for first, second in edges:
    adjacency.setdefault(first, []).append(second)
    adjacency.setdefault(second, []).append(first)
list_time = time.perf_counter() - start

start = time.perf_counter()
matrix = [[0] * 500 for _ in range(500)]
for first, second in edges:
    matrix[first][second] = 1
    matrix[second][first] = 1
matrix_time = time.perf_counter() - start

print(round(list_time, 5), round(matrix_time, 5))
print(sum(len(neighbors) for neighbors in adjacency.values()))
```

الناتج `0.0036` و`0.00265`، ومجموع الجيران `20000`.

البناء نفسه أسرع شوية في المصفوفة، بس ده مش القياس المهم. المهم الذاكرة:

```python
print(500 * 500)
print(sum(len(neighbors) for neighbors in adjacency.values()))
```

الناتج `250000` مقابل `20000`. المصفوفة بتحجز 250 ألف خانة، والـ list بتحتفظ بـ 20 ألف بس. المصفوفة بتخزن 12 ضعف اللي محتاجه.

**تحدي:** BFS بالتمثيلين على graph قليلة الأضلاع، مع قياس حقيقي.

```python
import random
import time
from collections import deque

random.seed(1)
size = 500
edges = [(random.randrange(size), random.randrange(size)) for _ in range(1000)]

adjacency = {}
for first, second in edges:
    adjacency.setdefault(first, []).append(second)
    adjacency.setdefault(second, []).append(first)

matrix = [[0] * size for _ in range(size)]
for first, second in edges:
    matrix[first][second] = 1
    matrix[second][first] = 1


def bfs_list(source, target):
    queue = deque([source])
    seen = {source}
    while queue:
        node = queue.popleft()
        if node == target:
            return True
        for neighbor in adjacency.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return False


def bfs_matrix(source, target):
    queue = deque([source])
    seen = {source}
    while queue:
        node = queue.popleft()
        if node == target:
            return True
        row = matrix[node]
        for neighbor in range(size):
            if row[neighbor] and neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return False


start = time.perf_counter()
for _ in range(200):
    bfs_list(0, size - 1)
list_time = (time.perf_counter() - start) / 200

start = time.perf_counter()
for _ in range(200):
    bfs_matrix(0, size - 1)
matrix_time = (time.perf_counter() - start) / 200

print(round(list_time, 7), round(matrix_time, 7))
print(round(matrix_time / list_time, 1))
```

الناتج `3.21e-05` و`0.0010086`، يعني المصفوفة أبطأ حوالي **31 مرة**.

**السبب:** في الـ adjacency list، كل عقدة بتلف على جيرانها الحقيقيين بس (متوسط 4 جيران). في المصفوفة، كل عقدة بتلف على **500 خانة** كل مرة، حتى لو 496 منهم صفر.

الكثافة هنا `1000 / (500×499/2) = 0.008`، يعني أقل من 1% من الأضلاع الممكنة موجودة. في الحالة دي الـ adjacency list بتكسب بفارق كبير.

**إمتى المصفوفة تكسب؟** لما الـ graph **كثيفة** (قريبة من كل الأضلاع الممكنة). المصفوفة بتبقى أسرع في فحص "هل فيه ضلع بين A وB؟" لأنها `O(1)` بقراءة خانة واحدة، والـ list محتاجة تلف على الجيران. كمان لو بتعمل عمليات على كل الأزواج (زي Floyd-Warshall)، المصفوفة أنسب.

القاعدة العملية: **أغلب الـ graphs الحقيقية قليلة الأضلاع** (شبكات اجتماعية، خرائط، تبعيات كود)، فالـ adjacency list هو الاختيار الافتراضي.

{{< /solution >}}

## بنستخدمه فين في الشغل

- الخرايط والملاحة: List.
- شبكات التواصل: List.
- تبعيات الحزم: List (DAG).
- تحليل الشبكات (PageRank): Matrix أو Sparse Matrix.
- رسومات الكمبيوتر: Matrix.
- شبكات التوصيل (Kruskal): Edge List.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Graph قليل الأضلاع بيكسر خوارزميات Matrix؟ لأن كل خوارزمية على Matrix بتلف على n² خلية، حتى لو أغلبها صفر. الـ List بتلف على اللي موجود بس. ده مش تحسين صغير: من ساعة لدقيقة، أو من يوم لثانية.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">مساحة Adjacency List؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="grt1" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="grt1" value="2"><span>O(n+m)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="grt1" value="3"><span>O(m²)</span></label>
</div>
<p class="quiz__explain">العقد والأضلاع بس.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إمتى Matrix أفضل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="grt2" value="1"><span>Graph كثيف واستعلامات ضلع كتير</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="grt2" value="2"><span>Graph فيه مليون عقدة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="grt2" value="3"><span>Graph قليل الأضلاع</span></label>
</div>
<p class="quiz__explain">الضلع في O(1).</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">لف على جيران عقدة في List تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="grt3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="grt3" value="2"><span>O(1)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="grt3" value="3"><span>O(درجة العقدة)</span></label>
</div>
<p class="quiz__explain">بس اللي متوصلين بيها.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">BFS على Matrix تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="grt4" value="1"><span>O(n+m)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="grt4" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="grt4" value="3"><span>O(m)</span></label>
</div>
<p class="quiz__explain">لأنك بتلف على كل خلية.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Edge List مناسبة لإيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="grt5" value="1"><span>خوارزميات بتلف على كل الأضلاع زي Kruskal</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="grt5" value="2"><span>البحث عن جيران عقدة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="grt5" value="3"><span>استعلام «هل فيه ضلع؟»</span></label>
</div>
<p class="quiz__explain">وإقرا الـ Graph من ملف.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مولّد Graphs" >}}
اعمل برنامج بيبني Graph عشوائي، ويمثله بثلاث طرق، ويقارن.

**معايير النجاح:**
- بيبني Graph فيه 1000 عقدة و5000 ضلع.
- بيمثله بـ Matrix وList وEdge List.
- بيقيس وقت BFS بالتمثيلين (Matrix وList).
- بيطبع المساحة التقريبية لكل تمثيل.

**تحدي إضافي:** زوّد الأضلاع لـ 500 ألف، وشوف Matrix بيموت إمتى.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم Adjacency Matrix وإمتى List؟

**الإجابة:** Matrix لو الـ Graph كثيف والاستعلام عن ضلع كتير، لأنها O(1) للضلع. List لو الـ Graph قليل الأضلاع أو العقد كتير، لتوفير المساحة.

اللي بيفرّقك: إنك تحسب المساحة برقم: Graph فيه مليون عقدة مستحيل يمشي بالـ Matrix، لأن `10¹²` خلية.
{{< /interview >}}

{{< summary >}}
- Matrix: مساحة O(n²)، ضلع O(1).
- List: مساحة O(n+m)، جيران O(deg).
- Edge List: للأضلاع بس.
- أغلب الـ Graphs الحقيقية قليلة الأضلاع، فالـ List هي الغالب.
{{< /summary >}}

{{< again >}}
تخيل خريطة طرق. لو عندك 5 مدن، ينفع ترسم جدول بكل زوج. لو عندك 5 آلاف، الجدول بيبقى أكبر من الخريطة نفسها. الأفضل يكون عندك لكل مدينة ليستة بالطرق اللي منها بس.
{{< /again >}}

{{< grandma >}}
زي ما تسأل «مين جيرانك؟» في الشارع. ممكن يكون عندك دفتر فيه كل السكان وتحط علامة على جيرانك، أو دفتر صغير فيه أسماء جيرانك بس. التاني أسهل وأصغر.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
- [CP-Algorithms](https://cp-algorithms.com/) — خوارزميات المسابقات
