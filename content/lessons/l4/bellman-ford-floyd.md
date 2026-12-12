---
title: "Bellman-Ford وFloyd-Warshall"
level: "L4"
weight: 16
date: 2026-12-09
tags: ["algorithms", "graphs"]
description: "Bellman-Ford بيتحمل الأوزان السالبة ويكشف الدوائر السالبة. Floyd-Warshall بيطلع أقصر مسار بين كل زوجين في سطور."
---

{{< learn >}}
- تنفذ Bellman-Ford، وتعرف ليه n-1 لفة.
- تكشف الدوائر السالبة.
- تنفذ Floyd-Warshall وتفهم الـ DP اللي جواه.
- تختار بين Dijkstra وBF وFloyd حسب المسألة.
{{< /learn >}}

{{< prereq >}}
درس Dijkstra ودرس DP بعدين.
{{< /prereq >}}

## المشكلة

عندك Graph فيه أوزان سالبة (زي تكلفة فيها خصم، أو ربح). Dijkstra بتفشل. محتاج خوارزمية بتتحمل السالب.

وفيه مشكلة تانية: عايز أقصر مسار بين **كل** زوج عقد، مش من عقدة واحدة.

Bellman-Ford بتحل الأولى، وFloyd-Warshall بتحل التانية.

## محاولتك الأولى

بتستخدم Dijkstra وبتتأمل إنها تشتغل. لو فيه سالب، النتايج غلط وبدون أي تحذير. ومش هتعرف إنها غلط إلا لو قارنت بحل صح.

Bellman-Ford أبطأ، لكنها بتشتغل مع السالب، وبتقولك لو فيه دايرة سالبة.

## التشبيه

**Bellman-Ford** زي ما تسأل كل الناس في المدينة عن أقصر طريق، وتفضل تلف وتسمع إجابات أحسن، لحد ما مفيش حد عنده جديد. لو بعد كل اللفات لسه فيه تحسين، يبقى فيه حاجة غلط (دايرة سالبة).

**Floyd-Warshall** زي جدول كبير: «أقصر مسافة من i لـ j». بتملاه بالتدريج، وكل مرة بتسمح بمرور عقدة جديدة.

**فين التشبيه بيقف؟** الناس بتتعلم من بعض بسرعة. الخوارزمية بتلف عدد محدود من المرات، لأن أي مسار بسيط مش هيزيد عن n-1 ضلع.

## الرسمة

```text
Graph بأوزان سالبة:

    A ──2──→ B
    │         ↑
    5         -10
    ↓         │
    C ────────┘

A → B = 2
A → C = 5
C → B = -10

Dijkstra: B=2 (نهائية)
Bellman-Ford: B=2 في اللفة الأولى،
  في اللفة التانية: B = 5 + (-10) = -5
```

## التتبع بالإيد

**Bellman-Ford:**

```text
1. dist[start] = 0، الباقي ∞.
2. كرر n-1 مرة:
     لكل ضلع (u, v, w):
       لو dist[u] + w < dist[v]:
          dist[v] = dist[u] + w
3. كرر مرة زيادة:
     لو فيه تحسين، يبقى فيه دايرة سالبة.
```

**ليه n-1 لفة؟** لأن أطول مسار بسيط فيه n-1 ضلع. كل لفة بتضمن ضلع إضافي على الأقل.

**مثال:**

```text
العقد: A, B, C
الأضلاع: (A,B,2), (A,C,5), (C,B,-10)

البداية: dist = {A:0, B:∞, C:∞}

اللفة 1:
(A,B,2): dist[B] = 0+2 = 2
(A,C,5): dist[C] = 0+5 = 5
(C,B,-10): dist[C]+(-10) = -5 < 2 → dist[B] = -5

اللفة 2:
(A,B,2): 0+2 = 2، مش أقل من -5
(A,C,5): 5، مش أقل
(C,B,-10): 5-10 = -5، مش أقل

مفيش تحسين في اللفة 2.

اللفة 3 (فحص الدايرة):
مفيش تحسين → مفيش دايرة سالبة

النتيجة: A=0، B=-5، C=5
المسار لـ B: A → C → B
```

**Floyd-Warshall:**

```text
1. dist[i][j] = الوزن لو فيه ضلع، ∞ لو مفيش، 0 لو i=j.
2. لكل عقدة k (كعقدة وسيطة):
     لكل i:
       لكل j:
         dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
```

**مثال صغير:**

```text
     A    B    C
A    0    3   ∞
B   ∞    0    1
C    2   ∞    0

بعد k=A:
dist[C][B] = min(∞, 2+3) = 5

بعد k=B:
dist[A][C] = min(∞, 3+1) = 4

بعد k=C:
dist[B][A] = min(∞, 1+2) = 3

النتيجة: كل زوج عنده أقصر مسافة.
```

## المعنى العلمي

**Bellman-Ford** بتستخدم فكرة **الـ Relaxation المتكرر**. الفرق عن Dijkstra إنها مابتأكدش عقدة، بتفضل تحدّث. عشان كده بتشتغل مع السالب، لكن أبطأ.

التعقيد **O(n × m)**. في Graph كثيف (m ≈ n²)، ده O(n³). في Graph قليل الأضلاع، أنسب من Floyd.

**كشف الدايرة السالبة:** لو بعد n-1 لفة لسه فيه تحديث، يبقى فيه دايرة مجموعها سالب. لأن أي مسار بسيط مش هيزيد عن n-1 ضلع، ولو لسه فيه تحسين، يبقى المسار بيلف.

**Floyd-Warshall** هي **DP على المسارات**: `dist[i][j]` = أقصر مسار بين i وj باستخدام أول k عقدة كوسائط. الـ transition: إما ماتستخدمش k (القيمة الحالية)، أو تستخدمها (`dist[i][k] + dist[k][j]`).

التعقيد **O(n³)**، والمساحة **O(n²)**. بسيطة جداً في الكود (3 حلقات)، وبتشتغل مع السالب، وبتكشف الدوائر السالبة لو `dist[i][i] < 0`.

**مقارنة:**

| الخوارزمية | من عقدة | الأوزان | الدوائر السالبة | التعقيد |
|---|---|---|---|---|
| BFS | أقصر عدد أضلاع | كلها 1 | لا | O(n+m) |
| Dijkstra | نعم | موجبة | لا | O((n+m) log n) |
| Bellman-Ford | نعم | سالبة وموجبة | نعم | O(n×m) |
| Floyd-Warshall | كل الأزواج | سالبة وموجبة | نعم | O(n³) |

{{< warning title="غلطة شائعة: Floyd مع دايرة سالبة" >}}
لو فيه دايرة سالبة، Floyd-Warshall هتطلع أرقام غلط. المسافة بين i وi هتبقى سالبة، وده علامة الدايرة.

الفحص: بعد ما تخلص، لو `dist[i][i] < 0` لأي i، يبقى فيه دايرة سالبة. لكن الأرقام في الجدول مش معتمدة، لأن المسار ممكن يلف ويقلل.

الحل: أعلن إن المسألة مالهاش حل (أقصر مسار مش موجود)، لأن أي مسار ممكن يبقى أقصر باللف.
{{< /warning >}}

## كود

```python
def bellman_ford(nodes, edges, start):
    dist = {node: float("inf") for node in nodes}
    dist[start] = 0
    parents = {node: None for node in nodes}

    for _ in range(len(nodes) - 1):
        for u, v, weight in edges:
            if dist[u] != float("inf") and dist[u] + weight < dist[v]:
                dist[v] = dist[u] + weight
                parents[v] = u

    for u, v, weight in edges:
        if dist[u] != float("inf") and dist[u] + weight < dist[v]:
            return None, parents

    return dist, parents


def floyd_warshall(nodes, edges):
    n = len(nodes)
    index = {node: i for i, node in enumerate(nodes)}
    dist = [[float("inf")] * n for _ in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for u, v, weight in edges:
        dist[index[u]][index[v]] = min(dist[index[u]][index[v]], weight)

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return nodes, dist


def has_negative_cycle(nodes, dist_matrix):
    for i in range(len(nodes)):
        if dist_matrix[i][i] < 0:
            return True
    return False


nodes = ["A", "B", "C", "D"]
edges = [("A", "B", 2), ("A", "C", 5), ("C", "B", -3), ("B", "D", 4)]

dist, parents = bellman_ford(nodes, edges, "A")
print(dist, parents)

nodes2, matrix = floyd_warshall(nodes, edges)
print(nodes2)
for row in matrix:
    print(row)
print("دايرة سالبة:", has_negative_cycle(nodes2, matrix))

bad_edges = [("A", "B", 1), ("B", "C", -2), ("C", "B", 1)]
print(bellman_ford(["A", "B", "C"], bad_edges, "A")[0])
```

`bellman_ford` بترجع `None` لو فيه دايرة سالبة، عشان تعرف إن مفيش أقصر مسار. ده أهم من المسافات نفسها.

`floyd_warshall` بتستخدم `min` عند إضافة الضلع، عشان لو فيه أضلاع متوازية بين نفس العقدتين، تاخد الأرخص.

## التعقيد

| الخوارزمية | الوقت | المساحة |
|---|---|---|
| Bellman-Ford | O(n × m) | O(n) |
| Floyd-Warshall | O(n³) | O(n²) |
| Bellman-Ford (كثيف) | O(n³) | O(n) |

## تمارين

**سهل:** نفّذ Bellman-Ford على Graph فيه 5 عقد، وقارن النتيجة بـ Dijkstra على Graph بدون سالب.

**متوسط:** نفّذ Floyd-Warshall، واطبع المسافات، وقارن كل زوج بـ Dijkstra من كل عقدة.

**تحدي:** عندك Graph فيه دايرة سالبة. استخدم Bellman-Ford عشان تلاقي الدايرة نفسها، واطبع أعضائها.

## بنستخدمه فين في الشغل

- أنظمة تحويل العملات (كشف فرص أرباح من دايرة).
- تحليل الشبكات (أقصر مسار بين كل الأزواج).
- Routing Protocols (RIP بيستخدم Bellman-Ford).
- تحليل مسارات النقل حسب التكلفة.
- Constraint Systems (بالفرق والقيود).
- تحليل الفروق في البيانات.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه تحويل العملات دايرة سالبة؟ لو A→B→C→A بيدي أكتر من اللي بدأت بيه، ده فرصة أرباح بلا مخاطرة. رياضياً، ده دايرة سالبة في اللوغاريتمات. Bellman-Ford بتكشفها، والفرصة دي في الواقع بتختفي في ثواني — عشان كده Arb Trading صعب.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Bellman-Ford بيلف كام مرة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bf1" value="1"><span>n</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bf1" value="2"><span>n - 1</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bf1" value="3"><span>n²</span></label>
</div>
<p class="quiz__explain">أطول مسار بسيط = n-1 ضلع.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">تعقيد Floyd-Warshall؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bf2" value="1"><span>O(n²)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bf2" value="2"><span>O(n × m)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bf2" value="3"><span>O(n³)</span></label>
</div>
<p class="quiz__explain">3 حلقات متداخلة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إزاي Bellman-Ford بتكشف الدايرة السالبة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bf3" value="1"><span>لو لسه فيه تحسين بعد n-1 لفة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bf3" value="2"><span>لو فيه وزن سالب واحد</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bf3" value="3"><span>لو المسافة ∞</span></label>
</div>
<p class="quiz__explain">المسار بيلف.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">علامة الدايرة السالبة في جدول Floyd؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bf4" value="1"><span>قيمة ∞</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bf4" value="2"><span>`dist[i][i] < 0`</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bf4" value="3"><span>قيمة 0</span></label>
</div>
<p class="quiz__explain">المسافة من العقدة لنفسها سالبة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">لو عايز أقصر مسار بين كل الأزواج في Graph صغير؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bf5" value="1"><span>Floyd-Warshall</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bf5" value="2"><span>Dijkstra من كل عقدة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bf5" value="3"><span>BFS</span></label>
</div>
<p class="quiz__explain">3 حلقات، بسيطة، وبتشتغل مع السالب.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: كاشف المراجحة" >}}
اعمل برنامج بيكشف فرص المراجحة في أسعار عملات.

**معايير النجاح:**
- قراءة أسعار تحويل بين 5 عملات.
- تحويل الأسعار للوغاريتمات (سالب اللوغاريتم).
- Bellman-Ford لكشف الدايرة السالبة.
- طباعة الدايرة نفسها لو موجودة، مع الربح المتوقع.

**تحدي إضافي:** ضيف مصاريف تحويل ثابتة، وشوف الفرص بتختفي إمتى.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم Bellman-Ford بدل Dijkstra؟

**الإجابة:** لما يكون فيه أوزان سالبة، أو لما تحتاج تكشف دايرة سالبة. Bellman-Ford أبطأ (O(n×m)) لكنها بتشتغل في الحالات دي. لو الأوزان كلها موجبة، Dijkstra أسرع.

اللي بيفرّقك: إنك تذكر إن Dijkstra بتعتمد على «النهائية عند أول خروج من الـ Heap»، وإن السالب بيكسر ده. Bellman-Ford مابتعتمدش على نهائية، بتفضل تحدّث n-1 مرة.
{{< /interview >}}

{{< summary >}}
- Bellman-Ford: أوزان سالبة، O(n×m)، بتكشف الدوائر السالبة.
- Floyd-Warshall: كل الأزواج، O(n³)، 3 حلقات.
- الدايرة السالبة = مفيش أقصر مسار.
- Dijkstra أسرع لو الأوزان موجبة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتحوّل فلوس بين عملات. لو لقيت طريق بيرجعك بفلوس أكتر، ده مش ربح، ده دايرة سالبة. Bellman-Ford زي ما تلف على كل الطرق، ولو لقيت طريق بيرجعلك أكتر، يبقى فيه حاجة غريبة في السوق. Floyd-Warshall زي جدول بكل التحويلات، وكل مرة بتسمح بعملة وسيطة جديدة.
{{< /again >}}

{{< grandma >}}
زي ما تحسب تكلفة رحلة بين مدن. ممكن تروح مباشرة، أو تعدّي على مدينة تانية أرخص. Floyd-Warshall بيسأل: «لو سمحنا بالمرور من المدينة دي، هل في طريق أرخص؟» وبيجرّب كل المدن واحدة واحدة.
{{< /grandma >}}
