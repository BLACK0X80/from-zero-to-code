---
title: "Topological Sort"
level: "L4"
weight: 18
date: 2026-12-09
tags: ["algorithms", "graphs"]
description: "ترتيب المهام اللي بتعتمد على بعض. لو فيه دايرة، مفيش ترتيب ممكن. خوارزميتين: Kahn وDFS."
---

{{< learn >}}
- تفهم يعني إيه DAG وليش الترتيب ممكن فيه بس.
- تنفذ Kahn (BFS) وDFS-based topological sort.
- تكشف الدوائر.
- تعرف التطبيقات في التبعيات والبناء.
{{< /learn >}}

{{< prereq >}}
درس BFS وDFS ودرس تمثيل الـ Graph.
{{< /prereq >}}

## المشكلة

عندك 6 مهام، وكل مهمة بتعتمد على مهام قبلها. عايز ترتيب تنفيذ بحيث كل مهمة تتنفذ بعد اللي بتعتمد عليه.

لو الترتيب فيه دايرة (A يعتمد على B، B يعتمد على A)، يبقى مستحيل تنفذ. لازم تكتشف ده.

## محاولتك الأولى

بتختار أي مهمة مالهاش اعتماد، وتنفذها، وتشيل اعتمادها، وتكرر. ده شغال، بس إزاي تضمن إنك ما تعلقش لو فيه دايرة؟

Kahn بتحل ده بعدّاد: لو عدد المهام اللي نفذتها أقل من العدد الكلي، يبقى فيه دايرة.

## التشبيه

تخيل إنك بتلبس. لازم الشراب قبل الحزام، والبنطلون قبل الحزام، والحزام قبل الجزمة.

الترتيب مش أي ترتيب: شراب، بنطلون، حزام، جزمة. لو حاولت تلبس الجزمة الأول، هيبقى غلط.

**فين التشبيه بيقف؟** الهدوم مالهاش دواير. في المهام، ممكن A يعتمد على B وB يعتمد على A، وده بيوقف كل حاجة.

## الرسمة

```text
التبعيات:
  A → B
  A → C
  B → D
  C → D

الرسم:
    A
   / \
  B   C
   \ /
    D

ترتيب ممكن: A, B, C, D
ترتيب تاني: A, C, B, D
الاتنين صح (ترتيب مش فريد)
```

## التتبع بالإيد

**Kahn (BFS-based):**

```text
1. احسب in-degree (عدد الاعتمادات) لكل عقدة.
2. حط كل عقدة in-degree = 0 في Queue.
3. اطلع عقدة، ضيفها للترتيب، وقلّل in-degree لجيرانها.
4. لو جار بقى 0، حطه في الـ Queue.
5. لو الترتيب أقل من عدد العقد، فيه دايرة.
```

**مثال:**

```text
A→B, A→C, B→D, C→D

in-degree: A=0، B=1، C=1، D=2
Queue: [A]

اطلع A → الترتيب [A]
  B: 1-1=0 → Queue [B]
  C: 1-1=0 → Queue [B, C]

اطلع B → [A, B]
  D: 2-1=1

اطلع C → [A, B, C]
  D: 1-1=0 → Queue [D]

اطلع D → [A, B, C, D]

عدد = 4 = عدد العقد → مفيش دايرة
```

**DFS-based:**

```text
1. لكل عقدة مش متزارة، اعمل DFS.
2. لما تخلص من عقدة (كل جيرانها خلصوا)، ضيفها في مقدمة الترتيب.
3. لو لقيت عقدة في المسار الحالي (Gray)، فيه دايرة.
```

**مثال:**

```text
DFS من A:
  A → B → D → خلص D، ضيفه: [D]
  B خلص، ضيفه: [B, D]
  A → C → D (متزار، تخطاه)
  C خلص: [C, B, D]
A خلص: [A, C, B, D]

الترتيب: A, C, B, D
```

**إزاي نكتشف الدايرة في DFS؟** بنستخدم 3 ألوان:
- أبيض: مش متزار.
- رمادي: في المسار الحالي.
- أسود: خلص.

لو لقيت ضلع بيروح لعقدة رمادية، يبقى فيه دايرة.

## المعنى العلمي

Topological Sort بتشتغل على **DAG** (Directed Acyclic Graph). لو فيه دايرة، مفيش ترتيب ممكن.

**Kahn vs DFS:**

| الخاصية | Kahn | DFS |
|---|---|---|
| الهيكل | Queue | Recursion / Stack |
| كشف الدايرة | عدّاد | 3 ألوان |
| الترتيب | طبيعي | عكسي |
| التعديل | سهل (مثلاً الأولوية) | أصعب |
| العقد المعزولة | بتتعامل طبيعي | بتتعامل |

**التطبيقات:**

- **Build Systems**: Make، Maven، Gradle، npm (تبعيات الحزم).
- **Course Prerequisites**: ترتيب المواد الدراسية.
- **Task Scheduling**: ترتيب المهام في أنظمة التشغيل.
- **Package Managers**: ترتيب التثبيت.
- **Spreadsheet**: ترتيب حساب الخلايا.
- **Compilers**: ترتيب compilation units.
- **Data Pipelines**: ترتيب الـ jobs.

**الترتيب مش فريد.** لو فيه أكتر من عقدة in-degree = 0، ممكن تختار أي واحدة. وده مفيد لما تحب تختار حسب أولوية.

{{< warning title="غلطة شائعة: Topological Sort على Graph فيه دايرة" >}}
لو Graph فيه دايرة، مفيش ترتيب. Kahn هترجع ترتيب ناقص (أقل من n عقدة). DFS هتعلّق في recursion أو تكتشف الدايرة لو عندها 3 ألوان.

ده مش باج: ده تعريف. قبل أي topological sort، لازم تتأكد إن الـ Graph DAG.

أشهر مثال: تبعيات الحزم. لو حزمة A تعتمد على B، وB تعتمد على A، مش ممكن تثبتهم. npm بيعمل «دايرة» وبيحذّر.
{{< /warning >}}

## كود

```python
from collections import deque, defaultdict


def topological_sort_kahn(nodes, edges):
    in_degree = {node: 0 for node in nodes}
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1

    queue = deque([node for node in nodes if in_degree[node] == 0])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != len(nodes):
        return None

    return order


def topological_sort_dfs(nodes, edges):
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {node: WHITE for node in nodes}
    order = []
    has_cycle = False

    def visit(node):
        nonlocal has_cycle
        color[node] = GRAY
        for neighbor in graph[node]:
            if color[neighbor] == GRAY:
                has_cycle = True
            elif color[neighbor] == WHITE:
                visit(neighbor)
        color[node] = BLACK
        order.append(node)

    for node in nodes:
        if color[node] == WHITE:
            visit(node)

    if has_cycle:
        return None

    return list(reversed(order))


def can_finish(num_courses, prerequisites):
    nodes = list(range(num_courses))
    result = topological_sort_kahn(nodes, prerequisites)
    return result is not None


nodes = ["A", "B", "C", "D"]
edges = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D")]

print(topological_sort_kahn(nodes, edges))
print(topological_sort_dfs(nodes, edges))

cycle_edges = [("A", "B"), ("B", "C"), ("C", "A")]
print(topological_sort_kahn(nodes, cycle_edges))
print(topological_sort_dfs(nodes, cycle_edges))

print(can_finish(4, [(1, 0), (2, 0), (3, 1), (3, 2)]))
print(can_finish(2, [(1, 0), (0, 1)]))
```

`can_finish` هي مسألة LeetCode مشهورة: هل ممكن تخلص كل المواد؟ الجواب نعم لو الـ prerequisites مفيهاش دايرة.

## التعقيد

| الخوارزمية | الوقت | المساحة |
|---|---|---|
| Kahn | O(n + m) | O(n) |
| DFS | O(n + m) | O(n) |

`n` = عدد العقد، `m` = عدد الأضلاع. كل عقدة بتتزار مرة، وكل ضلع مرة.

## تمارين

**سهل:** نفّذ Kahn على 5 عقد، واطبع الترتيب.

**متوسط:** نفّذ DFS-based، وقارن الترتيب بالـ Kahn (ممكن يختلفوا).

**تحدي:** عندك قائمة تبعيات حزم. اطبع ترتيب التثبيت، ولو فيه دايرة، اطبع الدايرة نفسها.

## بنستخدمه فين في الشغل

- Build Tools (Make، Gradle، Maven).
- Package Managers (npm، pip، Cargo).
- إدارة مشاريع وتخطيط (Gantt، Dependencies).
- ترتيب المواد الدراسية.
- Spreadsheets (حساب الخلايا).
- Compilers (ترتيب الوحدات).
- Data Pipelines وETL.
- Task Scheduling في أنظمة التشغيل.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Kahn بيشتغل مع المهام اللي ليها أولوية؟ ممكن بدل Queue تستخدم Heap، فالعقد اللي in-degree = 0 تطلع بالأولوية. ده Topological Sort بأولوية، وبيستخدم في أنظمة البناء عشان تبدأ بالملفات الأهم.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Topological Sort بتشتغل على أنهي Graph؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ts1" value="1"><span>أي Graph</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ts1" value="2"><span>DAG</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ts1" value="3"><span>Graph فيه دايرة</span></label>
</div>
<p class="quiz__explain">Directed Acyclic Graph.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Kahn بتستخدم إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ts2" value="1"><span>in-degree + Queue</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ts2" value="2"><span>3 ألوان</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ts2" value="3"><span>Heap</span></label>
</div>
<p class="quiz__explain">الأول in-degree صفر.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">إزاي تعرف إن فيه دايرة في Kahn؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ts3" value="1"><span>لو الترتيب فاضي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ts3" value="2"><span>لو in-degree سالب</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ts3" value="3"><span>لو عدد العقد في الترتيب أقل من n</span></label>
</div>
<p class="quiz__explain">العقد في الدايرة مابتدخلش.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">في DFS، الدايرة بتتكشف إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ts4" value="1"><span>لو لقيت عقدة سوداء</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ts4" value="2"><span>لو لقيت عقدة رمادية</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ts4" value="3"><span>لو لقيت عقدة بيضاء</span></label>
</div>
<p class="quiz__explain">الرمادي = في المسار الحالي.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">تعقيد Topological Sort؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ts5" value="1"><span>O(n + m)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ts5" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ts5" value="3"><span>O(n log n)</span></label>
</div>
<p class="quiz__explain">كل عقدة وضلع مرة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مدير تبعيات" >}}
اعمل برنامج بيقرا تبعيات حزم، ويطلع ترتيب التثبيت.

**معايير النجاح:**
- قراءة قائمة حزم وتبعياتها.
- ترتيب بـ Kahn.
- كشف الدوائر، وطباعة الدايرة لو موجودة.
- طباعة عدد المستويات (كل مستوى ممكن يتنفذ بالتوازي).

**تحدي إضافي:** ضيف أولوية لكل حزمة، واستخدم Heap بدل Queue عشان تبدأ بالأهم.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تكتشف دايرة في Graph موجه؟

**الإجابة:** بطريقتين. Kahn: احسب in-degree، وشيل العقد اللي in-degree = 0، لو فضل عقد، يبقى فيه دايرة. DFS: 3 ألوان، لو لقيت ضلع بيروح لعقدة رمادية (في المسار الحالي)، يبقى فيه دايرة.

اللي بيفرّقك: إنك تذكر إن Topological Sort مش فريد، وإن الدايرة في تبعيات الحزم معناها إن التثبيت مستحيل. ده بيظهر في الواقع في npm وpip.
{{< /interview >}}

{{< summary >}}
- Topological Sort = ترتيب متوافق مع التبعيات.
- بس على DAG.
- Kahn: in-degree + Queue.
- DFS: 3 ألوان، والترتيب عكسي.
{{< /summary >}}

{{< again >}}
تخيل إنك بتجهز شنطة، وفيها حاجات لازم تتحط بترتيب. المحمول قبل الشاحن، والشاحن قبل الحقيبة. لو حطيت الحقيبة الأول، مفيش مكان. الترتيب بيتحدد بالتبعيات، وده Topological Sort.
{{< /again >}}

{{< grandma >}}
زي ما ترتب خطوات وصفة أكل. الزيت قبل البصل، والبصل قبل الطماطم. لو حاولت تحط الطماطم قبل ما تسخن الزيت، مش هتطلع حلوة. الترتيب مش اختياري، كل خطوة بتعتمد على اللي قبلها.
{{< /grandma >}}
