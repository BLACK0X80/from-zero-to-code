---
title: "نظرية الرسوم البيانية"
level: "L2"
weight: 16
date: 2026-12-09
tags: ["math", "graphs"]
description: "الـ Graph هو أبسط تمثيل للعلاقات: نقاط وخطوط بينها. منه جاي الخرايط، والشبكات الاجتماعية، والإنترنت نفسه."
reviewed: false
---

{{< learn >}}
- تفرّق بين Directed وUndirected، وWeighted وUnweighted.
- تفهم الدرجة، والمسار، والدورة.
- تعرف الشجرة كحالة خاصة من الـ Graph.
- تحسب عدد الأضلاع والمكونات المتصلة.
{{< /learn >}}

{{< prereq >}}
درس المجموعات.
{{< /prereq >}}

## المشكلة

عندك 5 مدن متوصلة بطرق، وعايز تعرف أقصر طريق بين أي مدينتين. أو عايز تعرف إذا كانت الشبكة كلها متصلة.

تمثيل البيانات كقائمة مدن وقائمة طرق مش كافي. لازم تمثيل فيه العلاقات بوضوح.

## محاولتك الأولى

بتستخدم مصفوفة كبيرة، خلية لكل زوج. مع 10,000 مدينة، المصفوفة بتبقى 100 مليون خلية، أغلبها فاضي. ده هدر.

قائمة الجيران (Adjacency List) بتحل ده: كل عقدة ليها قائمة اللي متوصلة بيها بس.

## التشبيه

الـ Graph زي خريطة مترو. المحطات نقاط، والخطوط أضلاع.

بعض الخطوط اتجاه واحد (زي المترو)، وبعضها اتجاهين (زي الطرق العادية). بعض الخطوط ليها مسافة، وبعضها لأ.

**فين التشبيه بيقف؟** المترو ليه رسم هندسي. الـ Graph ممكن يكون مجرّد تماماً، زي شبكة تبعيات في مشروع برمجي.

## الرسمة

```text
       A
      / \
     B   C
     |   |
     D---E

V = {A, B, C, D, E}     5 عقد
E = {A-B, A-C, B-D, C-E, D-E}     5 أضلاع

درجة A = 2
درجة D = 2
```

## التتبع بالإيد

| المصطلح | المعنى |
|---|---|
| Vertex / Node | نقطة |
| Edge | ضلع بين نقطتين |
| Degree | عدد الأضلاع المتصلة بعقدة |
| Path | مسار من عقدة لعقدة |
| Cycle | مسار بيرجع لنقطة البداية |
| Connected | فيه مسار بين أي عقدتين |
| Tree | متصل، مفيش دورات، عدد الأضلاع = العقد − 1 |

**عدد الأضلاع في الـ Graph الكامل:** `n(n-1)/2` لغير الموجه، و`n(n-1)` للموجه.

| n | غير موجه | موجه |
|---|---|---|
| 5 | 10 | 20 |
| 10 | 45 | 90 |
| 100 | 4950 | 9900 |

**التمثيل:**

```text
Adjacency Matrix:
    A B C D E
A   0 1 1 0 0
B   1 0 0 1 0
C   1 0 0 0 1
D   0 1 0 0 1
E   0 0 1 1 0

Adjacency List:
A: [B, C]
B: [A, D]
C: [A, E]
D: [B, E]
E: [C, D]
```

**المقارنة:**

| | Matrix | List |
|---|---|---|
| المساحة | O(n²) | O(n+m) |
| هل فيه ضلع؟ | O(1) | O(degree) |
| اللف على الجيران | O(n) | O(degree) |

{{< fade name="graphs-bfs" />}}

## المعنى العلمي

الـ Graph هو زوج `(V, E)` حيث V مجموعة العقد وE مجموعة الأضلاع.

**أنواع خاصة:**

| النوع | الخاصية |
|---|---|
| Tree | متصل + مفيش دورات |
| DAG | موجه + مفيش دورات (Direct Acyclic) |
| Bipartite | العقد بتنقسم لمجموعتين، الأضلاع بينهم بس |
| Complete | كل عقدة متصلة بكل عقدة |

**نظرية مهمة:** في أي Graph، مجموع الدرجات = 2 × عدد الأضلاع. لأن كل ضلع بيتحسب مرتين (مرة لكل طرف).

**DAG** مهم جداً في البرمجة: تبعيات الحزم، ترتيب المهام، جدولة البناء. لو فيه دورة، يبقى فيه تبعية دائرية، وده مستحيل يتنفذ.

{{< warning title="غلطة شائعة: Tree ≠ Graph عام" >}}
كل شجرة هي Graph، لكن مش كل Graph شجرة.

الشجرة لازم تكون:
1. متصلة.
2. مفيش دورات.
3. عدد الأضلاع = عدد العقد − 1.

لو عندك Graph فيه دورة، أو مش متصل، مش شجرة. لو استخدمت خوارزمية شجرة على Graph عام، هتفشل أو هتلف حوالين نفسها.
{{< /warning >}}

## كود

```python
from collections import defaultdict, deque


class Graph:
    def __init__(self, directed=False):
        self.adj = defaultdict(list)
        self.directed = directed

    def add_edge(self, u, v):
        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)

    def nodes(self):
        return set(self.adj.keys())

    def degree(self, node):
        return len(self.adj[node])

    def neighbors(self, node):
        return self.adj[node]

    def is_connected(self):
        if not self.adj:
            return True
        start = next(iter(self.adj))
        seen = set()
        queue = deque([start])
        while queue:
            current = queue.popleft()
            if current in seen:
                continue
            seen.add(current)
            queue.extend(self.adj[current])
        return seen == self.nodes()

    def has_cycle_undirected(self):
        seen = set()
        for start in self.adj:
            if start in seen:
                continue
            stack = [(start, None)]
            while stack:
                node, parent = stack.pop()
                if node in seen:
                    return True
                seen.add(node)
                for nxt in self.adj[node]:
                    if nxt != parent:
                        stack.append((nxt, node))
        return False


g = Graph()
for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E"), ("D", "E")]:
    g.add_edge(u, v)

print("متصلة؟", g.is_connected())
print("فيها دورة؟", g.has_cycle_undirected())
print("درجة D:", g.degree("D"))
print("عدد الأضلاع:", sum(g.degree(n) for n in g.nodes()) // 2)
```

## التعقيد

| العملية | Matrix | List |
|---|---|---|
| مساحة | O(n²) | O(n+m) |
| إضافة ضلع | O(1) | O(1) |
| هل فيه ضلع | O(1) | O(d) |
| BFS/DFS | O(n²) | O(n+m) |

اختيار التمثيل بيعتمد على كثافة الـ Graph. للشبكات الاجتماعية (كثيرة الأضلاع)، المصفوفة ممكن تبقى منطقية. للطرق (قليلة الأضلاع)، القائمة أفضل.

## تمارين

**سهل:** ارسم Graph فيه 4 عقد و5 أضلاع، واحسب درجة كل عقدة.

**متوسط:** خد Graph وقول إذا كان شجرة ولا لأ.

**تحدي:** اكتب دالة بتلاقي أقصر مسار بين عقدتين بـ BFS (بدون أوزان).

{{< solution >}}

**سهل:** ارسم 4 عقد: A، B، C، D. الأضلاع: A-B، B-C، C-A (مثلث)، وA-D، B-D.

```text
    D
   / \
  A---B
   \ /
    C
```

درجات العقد: A = 3 (متصل بـ B وC وD)، B = 3 (A وC وD)، C = 2 (A وB)، D = 2 (A وB).

```python
graph = {
    "A": ["B", "C", "D"],
    "B": ["A", "C", "D"],
    "C": ["A", "B"],
    "D": ["A", "B"],
}

for node, neighbors in graph.items():
    print(node, len(neighbors))

total = sum(len(neighbors) for neighbors in graph.values())
print("مجموع الدرجات:", total, "عدد الأضلاع:", total // 2)
```

الناتج درجات `3 3 2 2`، والمجموع `10`، وعدد الأضلاع `5`.

قانون مهم: مجموع الدرجات = ضعف عدد الأضلاع، لأن كل ضلع بيتحسب مرتين (من الطرفين). ده بيديك طريقة سريعة تتحقق بيها: لو جمعت الدرجات وطلع فردي، فيه غلطة في رسمك.

الحساب: `3 + 3 + 2 + 2 = 10`، و`10 / 2 = 5` ضلع. مطابق.

**متوسط:** الـ Graph بتبقى شجرة لو (1) متصلة (كل العقد متوصلة ببعض)، و(2) مفيش Cycle، و(3) عدد الأضلاع = عدد العقد − 1.

```python
def is_tree(graph):
    nodes = set(graph)
    for neighbors in graph.values():
        nodes.update(neighbors)

    if not nodes:
        return False

    start = next(iter(nodes))
    seen = {start}
    stack = [start]
    while stack:
        node = stack.pop()
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)

    if seen != nodes:
        return False

    edges = sum(len(neighbors) for neighbors in graph.values()) // 2
    return edges == len(nodes) - 1


tree = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B"]}
cycle = {"A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"]}

print(is_tree(tree))
print(is_tree(cycle))
```

الناتج `True` و`False`.

الـ tree فيها 4 عقد و3 أضلاع (`4 - 1 = 3`)، ومتصلة، فشجرة. الـ cycle فيها 4 عقد? لأ، 3 عقد و3 أضلاع، فعدد الأضلاع أكبر من `3 - 1 = 2`، وفيها دورة، فمش شجرة.

شرط الاتصال لوحده مش كفاية. ممكن يكون عندك graph متصلة وفيها دورة، زي `A-B-C-A`. عدد الأضلاع بيكشف ده: أي graph متصلة فيها `n` عقد و`n` ضلع أو أكتر فيها دورة.

**تحدي:** BFS بتلاقي أقصر مسار في graph من غير أوزان، لأنها بتستكشف طبقة طبقة.

```python
from collections import deque


def shortest_path(graph, start, target):
    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        node, path = queue.popleft()
        if node == target:
            return path
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None


graph = {
    "A": ["B", "C"],
    "B": ["D"],
    "C": ["D"],
    "D": [],
}

print(shortest_path(graph, "A", "D"))
print(shortest_path(graph, "D", "A"))
```

الناتج `['A', 'B', 'D']` و`None`.

المسار `A -> D` ممكن يكون `A-B-D` أو `A-C-D`، والاتنين نفس الطول (2 أضلاع). BFS رجّعت `A-B-D` لأن `B` دخل الـ queue قبل `C` (ترتيب قائمة الجيران).

`shortest_path(graph, "D", "A")` رجّعت `None` لأن الـ graph **موجهة** (directed): الضلع من A لـ D بس، مفيش ضلع عكسي. ده فرق مهم عن الـ graph غير الموجهة، ولو عايز الاتجاهين لازم تضيف أسهم عكسية في البيانات.

خد بالك: رجّعت `None` مش قائمة فاضية، عشان تفرّق بين "مفيش مسار" و"المسار فاضي" (لما start == target).

`visited` بتتحط وقت الإضافة للـ queue مش وقت السحب منها. لو حطيتها وقت السحب، نفس العقدة ممكن تتضاف أكتر من مرة وتشتغل ببطء أكتر.

{{< /solution >}}

## بنستخدمه فين في الشغل

- الخرايط والملاحة.
- الشبكات الاجتماعية.
- تبعيات الحزم (npm، pip).
- الإنترنت (راوترات).
- تحليل الشبكات الموزعة.
- Chemoinformatics (جزيئات).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `pip install` بيرفض حزم ليها تبعية دائرية؟ لأن التبعيات لازم تكون DAG عشان تقدر ترتب البناء. لو A محتاج B وB محتاج A، مفيش ترتيب صحيح. الخوارزمية اللي بتكتشف ده هي Topological Sort، وهتدرسها في L4.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">في شجرة بـ 7 عقد، كام ضلع؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr1" value="1"><span>7</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr1" value="2"><span>6</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr1" value="3"><span>8</span></label>
</div>
<p class="quiz__explain">n − 1.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">مجموع الدرجات في Graph فيه 5 أضلاع (غير موجه)؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr2" value="1"><span>5</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr2" value="2"><span>15</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr2" value="3"><span>10</span></label>
</div>
<p class="quiz__explain">2 × 5 = 10.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Graph موجه فيه دورة، ينفع نبني منه ترتيب مهام؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr3" value="1"><span>لأ، لأن التبعيات دائرية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr3" value="2"><span>أيوه</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr3" value="3"><span>حسب عدد العقد</span></label>
</div>
<p class="quiz__explain">لازم DAG.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Adjacency List مساحتها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr4" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr4" value="2"><span>O(n+m)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr4" value="3"><span>O(n)</span></label>
</div>
<p class="quiz__explain">حسب عدد العقد والأضلاع.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Graph كامل فيه 10 عقد، كام ضلع (غير موجه)؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gr5" value="1"><span>90</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gr5" value="2"><span>100</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gr5" value="3"><span>45</span></label>
</div>
<p class="quiz__explain">10×9/2 = 45.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: محلل شبكة" >}}
اعمل كلاس Graph وتحليل شبكة طرق بين مدن.

**معايير النجاح:**
- بتضيف عقد وأضلاع (موجه وغير موجه).
- بتطبع درجة كل عقدة.
- بتتحقق إن الشبكة متصلة.
- بتكتشف الدوري.

**تحدي إضافي:** ضيف خاصية للوزن، واحسب المسار الأقل تكلفة بخوارزمية بسيطة.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم Adjacency Matrix بدل List؟

**الإجابة:** Matrix لما الـ Graph كثيف والاستعلامات «هل فيه ضلع؟» كتيرة، لأنها O(1). List لما الـ Graph قليل الأضلاع أو عدد العقد كبير، لتوفير المساحة.

اللي بيفرّقك: إنك تذكر إن المساحة في Matrix O(n²) وده بيفشل مع ملايين العقد، وإن BFS/DFS على List أسرع O(n+m).
{{< /interview >}}

{{< summary >}}
- Graph = عقد + أضلاع.
- Tree = متصل، مفيش دورات، n−1 ضلع.
- مجموع الدرجات = 2× الأضلاع.
- DAG أساس تبعيات الحزم.
{{< /summary >}}

{{< again >}}
تخيل شبكة مواصلات: المحطات نقاط، والخطوط أضلاع. لو فيه خط بيرجعك لنفس المحطة، ده دورة. لو كل محطة تقدر توصلها من أي محطة، الشبكة متصلة. لو مفيش دورات ومتصلة، ده شجرة.
{{< /again >}}

{{< grandma >}}
زي ما تقول «أنا أعرف فلان، وفلان يعرف فلان». الناس نقاط، والمعرفة خطوط. لو عايز تعرف إذا كان اثنين يعرفوا بعض بشكل غير مباشر، بتمشي على الخطوط. ده Graph.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
