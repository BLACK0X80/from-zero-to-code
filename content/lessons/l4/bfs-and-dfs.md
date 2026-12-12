---
title: "BFS وDFS"
level: "L4"
weight: 14
date: 2026-12-11
tags: ["algorithms", "graphs"]
description: "BFS بيمشي مستوى مستوى، وDFS بيمشي غرقان في الطريق. الاتنين O(n+m)، والفرق في اللي بيسألوا عنه."
---

{{< learn >}}
- تنفذ BFS بـ Queue وDFS بـ Stack/Recursion.
- تعرف إمتى تستخدم كل واحد.
- تفرّق بين DFS على شجرة وDFS على Graph.
- تستخدم BFS لأقصر مسار في Graph بدون أوزان.
{{< /learn >}}

{{< prereq >}}
درس تمثيل الـ Graph ودرس Queue وStack.
{{< /prereq >}}

## المشكلة

عندك خريطة متاهة على شكل شبكة، وعايز تعرف أقصر مسار من نقطة البداية للنهاية. أو عايز تعرف كل الغرف اللي ممكن توصلها.

لو جربت كل الطرق بـ recursion، ممكن تلف في دايرة وتعلّق. ومش هتضمن أقصر طريق.

## محاولتك الأولى

بتستخدم DFS، وبتسجّل كل مسار كامل، وبعدين تختار الأقصر. ده O(كل المسارات)، وده أسّي في شبكة كبيرة. وممكن يعلق لو فيه دايرة.

الحل: BFS بيضمن أقصر مسار في Graph **بدون أوزان**، لأنه بيمشي مستوى مستوى.

## التشبيه

**BFS** زي ما ترمي حجر في مية. الموجة بتنتشر في كل الاتجاهات بنفس السرعة. بتوصل لأقرب نقطة الأول.

**DFS** زي ما تمشي في متاهة وتحط إيدك على الحيطة وتكمل لحد ما توصل لآخر. لو لقيت سد، بترجع.

**فين التشبيه بيقف؟** الموجة بتمشي في مية واحدة. في Graph، العقد ممكن تكون مترابطة بشكل معقد، ومحتاج تعلّم اللي زرته.

## الرسمة

```text
Graph:
    A ── B ── C
    │         │
    D ── E ─────┘

BFS من A:
المستوى 0: A
المستوى 1: B, D
المستوى 2: C, E
الترتيب: A, B, D, C, E

DFS من A:
A → B → C → E → D
(بيمشي غرقان قبل ما يرجع)
```

## التتبع بالإيد

**BFS:**

```text
queue = [A]
visited = {A}

اطلع A → جيران B, D → حطهم
queue = [B, D]
visited = {A, B, D}

اطلع B → جيران C (A زرناه) → حط C
queue = [D, C]

اطلع D → جيران E (A زرناه) → حط E
queue = [C, E]

اطلع C → مفيش جديد
اطلع E → مفيش جديد
```

الترتيب: A, B, D, C, E. المستويات بالترتيب.

**DFS:**

```text
stack = [A]
visited = {}

اطلع A → زوره → حط جيرانه B, D
stack = [B, D]
visited = {A}

اطلع D → زوره → حط جيرانه E (A زرناه)
stack = [B, E]
visited = {A, D}

اطلع E → زوره → حط جيرانه C (D زرناه)
stack = [B, C]
visited = {A, D, E}

اطلع C → زوره → مفيش جديد
اطلع B → زوره
```

الترتيب: A, D, E, C, B. ده مش الترتيب الوحيد، بيعتمد على ترتيب الجيران.

**BFS لأقصر مسار:**

```python
from collections import deque

def bfs_shortest(graph, start, target):
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        node, distance = queue.popleft()
        if node == target:
            return distance
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
    return -1
```

كل عقدة بتتزار مرة واحدة، والمسافة بتتحفظ معاها. أول مرة توصل للهدف، دي أقصر مسافة.

## المعنى العلمي

الاتنين **Graph Traversal**، والفرق في ترتيب الزيارة:

| الخاصية | BFS | DFS |
|---|---|---|
| الهيكل | Queue | Stack / Recursion |
| الترتيب | مستوى مستوى | غرقان |
| أقصر مسار (بدون أوزان) | نعم، مضمون | لا |
| الذاكرة | O(عرض المستوى) | O(ارتفاع المسار) |
| المسارات | أقصر | أي مسار |
| الدوائر | يتجنبها بـ visited | لازم visited |

**التطبيقات:**

| BFS | DFS |
|---|---|
| أقصر مسار (شبكات) | كشف الدوائر |
| Social Networks (درجة القرابة) | Topological Sort |
| Web Crawlers (مستوى بمستوى) | حل المتاهات |
| أقرب جار | مكونات متصلة |
| تحليل الشبكات (BFS Layers) | Backtracking |
| Puzzle Solving (أقل حركة) | تحليل التركيب |

**الذاكرة:** BFS بياخد ذاكرة أكتر في Graphs واسعة (ممكن يحفظ مستوى كامل). DFS بياخد ذاكرة على قد ارتفاع المسار، وممكن يعلّق في Graphs عميقة بس.

**الـ visited هو الفرق بين الشجرة والـ Graph.** في الشجرة، مفيش دورات، فمش محتاج. في الـ Graph، لازم، وإلا هتلف للأبد.

{{< warning title="غلطة شائعة: BFS بأوزان" >}}
BFS بيضمن أقصر مسار بعدد **الأضلاع**، مش بالأوزان. لو الأضلاع ليها أوزان مختلفة (زي مسافات بين مدن)، BFS ممكن يرجع مسار أقصر في عدد الأضلاع لكن أطول في الوزن.

مثال: A→B وزن 100، A→C→B وزن 1+1=2. BFS بيرجع A→B (ضلع واحد)، وهو الأغلى.

الأوزان محتاجة **Dijkstra** (أوزان موجبة) أو **Bellman-Ford** (أوزان سالبة).

ولو الأوزان كلها 1، BFS هو الحل الأمثل، ومفيش داعي لـ Dijkstra.
{{< /warning >}}

## كود

```python
from collections import deque


def bfs(graph, start):
    visited = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def dfs_recursive(graph, node, visited=None, order=None):
    if visited is None:
        visited = set()
    if order is None:
        order = []
    visited.add(node)
    order.append(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, order)
    return order


def dfs_iterative(graph, start):
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        for neighbor in reversed(graph[node]):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def bfs_grid(grid, start, target):
    rows = len(grid)
    cols = len(grid[0])
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        (row, col), distance = queue.popleft()
        if (row, col) == target:
            return distance
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = row + dr, col + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append(((nr, nc), distance + 1))
    return -1


def count_components(graph):
    visited = set()
    components = 0
    for node in graph:
        if node not in visited:
            components += 1
            dfs_recursive(graph, node, visited)
    return components


graph = {
    "A": ["B", "D"],
    "B": ["A", "C"],
    "C": ["B", "E"],
    "D": ["A", "E"],
    "E": ["C", "D"],
}

print(bfs(graph, "A"))
print(dfs_recursive(graph, "A"))
print(dfs_iterative(graph, "A"))
print(count_components(graph))

grid = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0],
]
print(bfs_grid(grid, (0, 0), (2, 2)))
```

`dfs_iterative` بتستخدم Stack صريح، وبتضيف الجيران بالعكس عشان الترتيب يطلع زي الـ recursion. وبتتجاهل العقدة لو زرناها قبل كده، لأن Stack ممكن يحط نفس العقدة أكتر من مرة.

`count_components` بتعدّ المكونات المتصلة: كل عقدة مش متزارة بتبدأ مكوّن جديد.

## التعقيد

| الخوارزمية | الوقت | الذاكرة |
|---|---|---|
| BFS | O(n + m) | O(n) زائد عرض المستوى |
| DFS (recursion) | O(n + m) | O(ارتفاع المسار) |
| DFS (iterative) | O(n + m) | O(n) |
| أقصر مسار BFS | O(n + m) | O(n) |

`n` = عدد العقد، `m` = عدد الأضلاع. كل عقدة بتتزار مرة، وكل ضلع بيتفحص مرة.

## تمارين

**سهل:** نفّذ BFS وDFS على Graph فيه 8 عقد، وطباعة الترتيب.

**متوسط:** حل مسألة «عدد الجزر» في شبكة 0/1: كل مجموعة 1 متصلة = جزيرة. استخدم DFS أو BFS.

**تحدي:** نفّذ BFS بيطلع المسار نفسه (مش بس المسافة)، باستخدام جدول `parent`.

## جرّب بنفسك

{{< game name="graph-search" title="جرّب BFS و DFS" >}}
شغّل الاتنين على نفس الرسمة وقارن ترتيب الزيارة. واحد بيغرق في العمق، والتاني بيمشي مستوى مستوى.
{{< /game >}}

## بنستخدمه فين في الشغل

- الملاحة والخرايط (أقصر مسار).
- تحليل الشبكات الاجتماعية.
- كشف الدوائر في التبعيات.
- Topological Sort في البناء (Build Systems).
- تحليل المتاهات والألعاب.
- Web Crawling.
- تحليل الشبكات الكهربائية والمكونات.
- توزيع البيانات على الشبكات.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه DFS بيحتاج يعلّم اللي زرته في Graph ومش في شجرة؟ لأن الشجرة مالهاش دورات، فكل مسار بيوصل لمكان جديد. في Graph، ضلع ممكن يرجّعك لعقدة زرتها، فبدون `visited` هتلف للأبد. الفرق ده هو الفرق بين هيكلين مختلفين.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="1">
<p class="quiz__question">BFS بيستخدم أنهي هيكل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd1" value="1"><span>Queue</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd1" value="2"><span>Stack</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd1" value="3"><span>Heap</span></label>
</div>
<p class="quiz__explain">مستوى مستوى.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">مين بيضمن أقصر مسار في Graph بدون أوزان؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd2" value="1"><span>DFS</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd2" value="2"><span>الاتنين</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd2" value="3"><span>BFS</span></label>
</div>
<p class="quiz__explain">لأنه بيمشي مستوى مستوى.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">تعقيد BFS وDFS؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd3" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd3" value="2"><span>O(n + m)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd3" value="3"><span>O(n log n)</span></label>
</div>
<p class="quiz__explain">كل عقدة وضلع مرة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه DFS على Graph محتاج visited؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd4" value="1"><span>عشان يتجنب الدوائر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd4" value="2"><span>عشان يرتب</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd4" value="3"><span>عشان يحسب التعقيد</span></label>
</div>
<p class="quiz__explain">من غيرها هيلف للأبد.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">BFS على Graph بأوزان مختلفة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gd5" value="1"><span>بيضمن أقصر وزن</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gd5" value="2"><span>بيضمن أقصر عدد أضلاع بس</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gd5" value="3"><span>مابيشتغلش خالص</span></label>
</div>
<p class="quiz__explain">للأوزان: Dijkstra.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مستكشف متاهة" >}}
اعمل برنامج بيستكشف متاهة بBFS وDFS.

**معايير النجاح:**
- متاهة نصية (أصفار حواجز، فراغات مفتوحة).
- BFS يطلع أقصر مسار وطباعته.
- DFS يطلع مسار (أي مسار) وطباعة طوله.
- عدّاد يطبع عدد الخلايا المزارة في كل حالة.
- مقارنة الاتنين على متاهة 20×20.

**تحدي إضافي:** ضيف أنواع أرض (وحل بطيء، ضحلة سريعة)، وحوّل المسألة لـ Dijkstra.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم BFS وإمتى DFS؟

**الإجابة:** BFS لو عايز أقصر مسار (بدون أوزان) أو عايز تستكشف مستوى مستوى. DFS لو عايز تلف على كل المسارات، أو تكشف دوائر، أو تعمل Topological Sort، أو تحل backtracking.

اللي بيفرّقك: إنك تذكر إن BFS بياخد ذاكرة أكتر لأن بيحفظ مستوى كامل، وإن DFS ممكن يعلّق الـ Stack في Graph عميقة، فمحتاج نسخة iterative في الحالات دي.
{{< /interview >}}

{{< summary >}}
- BFS بـ Queue، مستوى مستوى، بيضمن أقصر مسار بدون أوزان.
- DFS بـ Stack، غرقان، للاستكشاف والدوائر.
- الاتنين O(n + m).
- في Graph لازم visited، في الشجرة مش لازم.
{{< /summary >}}

{{< again >}}
تخيل إنك بتدوّر على حد في مبنى. BFS: بتسأل كل أهل الدور الأول، وبعدها الدور التاني، وهكذا. DFS: بتدخل شقة، وتدور فيها كلها، وبعدها الشقة اللي جنبها. الأول بيوصل أسرع لو المكان بعيد بس، والتاني بيلف أوسع.
{{< /again >}}

{{< grandma >}}
زي ما تدور على حاجة في البيت. BFS: تدور في الأوضة اللي إنت فيها، وبعدها الصالة، وبعدها المطبخ. DFS: تدخل أوضة وتقلّبها كلها، وبعدها ترجع وتدخل اللي جنبها.
{{< /grandma >}}
