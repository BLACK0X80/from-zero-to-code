---
title: "Union Find"
level: "L4"
weight: 19
date: 2026-12-30
tags: ["algorithms"]
description: "Union-Find بيعرفك بسرعة: العنصرين دول في نفس المجموعة ولا لأ؟ ومع Path Compression بيبقى أسرع من أي هيكل تاني."
reviewed: false
---

{{< learn >}}
- تنفذ Union-Find عمليتين: find وunion.
- تفهم Path Compression وUnion by Rank.
- تعرف ليه التعقيد شبه ثابت.
- تحل مسائل المجموعات المتصلة.
{{< /learn >}}

{{< prereq >}}
درس MST ودرس تمثيل الـ Graph.
{{< /prereq >}}

## المشكلة

عندك 100 ألف عنصر، وبيتيجي 100 ألف سؤال: «العنصر x والعنصر y في نفس المجموعة؟» وبيتيجي عمليات دمج بين مجموعات.

لو استخدمت Set ولف على العناصر، كل سؤال O(n). ومع 100 ألف سؤال، `10¹⁰` عملية.

Union-Find بيجاوب في وقت شبه ثابت، وأحياناً أقل من 1 خطوة في المتوسط.

## محاولتك الأولى

بتستخدم قائمة لكل مجموعة، والدمج بيتم بنقل عناصر المجموعة الصغيرة للكبيرة. ده شغال، لكن السؤال «in the same set?» بيحتاج تتأكد من المجموعة اللي فيها العنصر.

Union-Find بيحل ده بفكرة «تمثيل بالشجرة»: كل عنصر بيشاور على أب، والجذر بيمثل المجموعة. السؤال = مقارنة الجذرين.

## التشبيه

تخيل إنك في عيلة كبيرة. كل واحد عارف أبوه. لو عايز تعرف إذا كان شخصين من نفس العيلة، بتطلع لفوق لحد الجد الأكبر، وتقارن.

**الدمج**: لو عيلتين اتجوزوا، بتخلي جد عيلة يشاور على جد العيلة التانية. مفيش نقل للناس، بس مؤشر.

**Path Compression**: أول ما تعرف الجد الأكبر، بتخلي كل واحد في الطريق يشاور عليه مباشرة. المرة الجاية أسرع.

**فين التشبيه بيقف؟** العيلة الحقيقية مالهاش «rank». في Union-Find، بنستخدم الحجم أو العمق عشان نخلي الشجرة قصيرة.

## الرسمة

```text
عناصر: 1, 2, 3, 4, 5

البداية: كل عنصر جذره نفسه
1  2  3  4  5

union(1, 2) → 2 بيشاور على 1
1     3  4  5
|
2

union(3, 4) → 4 على 3
1     3  5
|     |
2     4

union(2, 3) → جذر 2 هو 1، جذر 3 هو 3
خلي 3 يشاور على 1
      1
     / \
    2   3
        |
        4

find(4) → 4 → 3 → 1
بعد Path Compression: 4 → 1 مباشرة
```

## التتبع بالإيد

**الهيكل:**

```python
parent = {x: x for x in elements}

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(a, b):
    root_a = find(a)
    root_b = find(b)
    if root_a == root_b:
        return False
    parent[root_b] = root_a
    return True
```

السطر `parent[x] = find(parent[x])` ده اللي اسمه Path Compression: بيخلّي كل عقدة على الطريق تشاور على الجذر مباشرة، فالمرة الجاية توصل أسرع.

**مثال سريع:**

```text
union(1,2): parent[2]=1
union(3,4): parent[4]=3
union(1,3): parent[3]=1

find(4):
  4 → 3 → 1
  parent[4] = 1 (compression)

find(2):
  2 → 1
```

**Union by Rank:** بدل ما تخلي الأول دايماً هو الجذر، بتخلي الشجرة الأقل عمق تحت الشجرة الأعمق. ده بيمنع الشجرة من إنها تبقى خط طويل.

```python
def union(a, b):
    root_a, root_b = find(a), find(b)
    if root_a == root_b:
        return False
    if rank[root_a] < rank[root_b]:
        root_a, root_b = root_b, root_a
    parent[root_b] = root_a
    if rank[root_a] == rank[root_b]:
        rank[root_a] += 1
    return True
```

**بدون الاثنين:** التعقيد O(n) للعملية في أسوأ حالة. **مع الاثنين:** O(α(n))، وα(n) أقل من 5 لأي n ممكن في الكون.

**تطبيقات فورية:**

```text
1. عدد المكونات المتصلة في Graph:
   ابدأ بعدد n، وكل union ناجح قلّل العداد.

2. كشف الدوائر في Graph غير موجه:
   لو union رجعت False (العقدتين في نفس المجموعة)، يبقى فيه دايرة.

3. Kruskal:
   لو الضلع بيوصل مجموعتين مختلفتين، خده.

4. عدد الجزر في شبكة:
   union بين كل خليتين متجاورتين مفتوحتين.
```

## المعنى العلمي

Union-Find (Disjoint Set Union) هو هيكل بيحفظ **تقسيم** مجموعة لعناصر لمجموعات منفصلة. العمليات:

- `find(x)`: ممثل المجموعة اللي فيها x.
- `union(a, b)`: دمج مجموعتي a وb.
- `connected(a, b)`: هل في نفس المجموعة؟

**التحسينات:**

| التحسين | بيعمل إيه | التعقيد |
|---|---|---|
| بدون تحسين | شجرة ممكن تبقى خط | O(n) |
| Union by Rank/Size | شجرة قصيرة | O(log n) |
| Path Compression | ضغط المسار | O(log n) amortized |
| الاتنين معاً | أفضل | O(α(n)) ≈ O(1) |

**الـ Inverse Ackermann (α):** دالة بتنمو ببطء خرافي. `α(10^80)` أقل من 5. عشان كده بنقول عملياً O(1).

**مينفعش تفصل مجموعات.** Union-Find بيدمج بس. لو محتاج تحذف أو تفصل، محتاج هيكل تاني (Link-Cut Tree مثلاً).

**الـ amortized:** مش كل عملية O(1)، بعض العمليات أغلى، بس المتوسط على سلسلة طويلة O(1). Path Compression بيعمل شغل في عملية، وبيوفر في اللي بعدها.

{{< warning title="غلطة شائعة: استخدام parent[x] بدل find(x)" >}}
أشهر باج: بتقارن `parent[a] == parent[b]` عشان تعرف لو في نفس المجموعة.

ده غلط، لأن الأب المباشر مش الجذر. لازم `find(a) == find(b)`.

```python
if parent[a] == parent[b]:
    ...
```

```python
if find(a) == find(b):
    ...
```

اللي فوق غلط، واللي تحته صح، والفرق كله في `find`.

وفي `union`، لازم تحدّث `parent[root_b] = root_a`، مش `parent[b] = a`. تحديث الأب المباشر بيكسر الشجرة.
{{< /warning >}}

## كود

```python
class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0] * size
        self.components = size

    def find(self, node):
        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        return self.parent[node]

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

    def connected(self, first, second):
        return self.find(first) == self.find(second)


def count_components(n, edges):
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.components


def has_cycle(n, edges):
    uf = UnionFind(n)
    for u, v in edges:
        if not uf.union(u, v):
            return True
    return False


def count_islands(grid):
    rows = len(grid)
    cols = len(grid[0])
    uf = UnionFind(rows * cols)
    water = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 0:
                water += 1
                continue
            index = r * cols + c
            if r + 1 < rows and grid[r + 1][c] == 1:
                uf.union(index, (r + 1) * cols + c)
            if c + 1 < cols and grid[r][c + 1] == 1:
                uf.union(index, r * cols + (c + 1))

    return uf.components - water


uf = UnionFind(6)
uf.union(0, 1)
uf.union(2, 3)
uf.union(1, 3)
print(uf.connected(0, 2))
print(uf.connected(0, 4))
print(uf.components)

print(count_components(5, [(0, 1), (2, 3), (3, 4)]))
print(has_cycle(3, [(0, 1), (1, 2), (2, 0)]))

islands = [
    [1, 1, 0, 0],
    [1, 0, 0, 1],
    [0, 0, 1, 1],
]
print(count_islands(islands))
```

`count_islands` بتحوّل كل خلية لرقم، وبتعمل union بين الخلايا المتجاورة. عدد المكونات = عدد الجزر، لأن كل خلية مية بتتحسب لوحدها.

`uf.components` بيتقلّل مع كل union ناجح، فمش محتاج تعدّ بعد كده.

## التعقيد

| العملية | التعقيد |
|---|---|
| find | O(α(n)) ≈ O(1) |
| union | O(α(n)) ≈ O(1) |
| connected | O(α(n)) ≈ O(1) |
| المساحة | O(n) |

`α` هي الـ Inverse Ackermann، وبتبقى أصغر من 5 دائماً عملياً.

{{< parsons name="l4-union-find-components" />}}

## تمارين

**سهل:** نفّذ Union-Find بـ 10 عناصر، وعمل 5 عمليات union، واطبع عدد المكونات.

**متوسط:** نفّذ Kruskal بـ Union-Find، وقارنه بالـ MST من الدرس.

**تحدي:** عندك 1000 حساب، وفيه عمليات تحويل بينهم. حدّد إذا كان فيهم «عصابة» (كلهم متوصلين ببعض)، وحجم أكبر مجموعة.

{{< solution >}}

**سهل:** Union-Find بـ 10 عناصر و5 عمليات union.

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


forest = DisjointSet(10)
print("start", forest.components)

for first, second in [(0, 1), (2, 3), (1, 3), (4, 5), (0, 4)]:
    joined = forest.union(first, second)
    print(first, second, joined, "components", forest.components)

print([forest.find(node) for node in range(10)])
```

الناتج:
```text
start 10
0 1 True components 9
2 3 True components 8
1 3 True components 7
4 5 True components 6
0 4 True components 5
[0, 0, 0, 0, 0, 0, 6, 7, 8, 9]
```

**التحقق:** بدأنا بـ 10 مكونات (كل عنصر لوحده). كل `union` ناجح بيقلل العدد بـ 1. بعد 5 عمليات، 5 مكونات.

**المكونات النهائية:**

- `{0,1,2,3,4,5}` — كلهم اتوصلوا من خلال `(0,1) -> (2,3) -> (1,3) -> (4,5) -> (0,4)`.
- `{6}`، `{7}`، `{8}`، `{9}` — منفصلين.

`find` بترجع الجذر لكل عنصر. الستة الأوائل بترجع `0`، والباقي نفسهم. صح.

**إزاي الاتصالات بتتراكم؟**

1. `(0,1)`: `{0,1}`
2. `(2,3)`: `{2,3}`
3. `(1,3)`: بيدمج `{0,1}` و`{2,3}` في `{0,1,2,3}`
4. `(4,5)`: `{4,5}`
5. `(0,4)`: بيدمج `{0,1,2,3}` و`{4,5}` في `{0,1,2,3,4,5}`

**`union` بترجع `False` لو العنصرين في نفس المجموعة.** ده مفيد في Kruskal، لأنك بتضيف الضلع بس لو الاتنين في مكونات مختلفة.

**متوسط:** Kruskal بـ Union-Find.

```python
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


print(kruskal(nodes, edges))
```

الناتج:
```text
([('A', 'B', 1), ('B', 'C', 1), ('C', 'D', 1), ('D', 'E', 2)], 5)
```

**نفس النتيجة اللي في الدرس بالظبط:** 4 أضلاع، مجموع 5. الأضلاع `A-B`، `B-C`، `C-D`، `D-E`.

**ليه ده مطابق؟** لأن الـ MST **وحيد** لما كل الأوزان مختلفة. حتى لو فيه أوزان متساوية (زي هنا 1، 1، 1)، الـ **مجموع** ثابت، والشكل ممكن يختلف. في الحالة دي، الأضلاع اللي وزنها 1 هي `A-B`، `B-C`، `C-D`. التلاتة لازم يكونوا في الـ MST، لأن أي MST بياخد أرخص الأضلاع اللي مش بتعمل دايرة.

**Union-Find هو الجزء الأساسي في Kruskal.** من غيره، كشف الدايرة كان محتاج BFS/DFS لكل ضلع، وده `O(E × (V + E))`. مع Union-Find، كل ضلع `O(α(V))`، والإجمالي `O(E log E)` (بسبب الترتيب).

**التعقيد الحقيقي:** `O(E log E + E α(V))`. الـ `log E` من الترتيب، والـ `α` من Union-Find. عملياً، الترتيب هو الجزء الغالب.

**تحدي:** 1000 حساب وعمليات تحويل، تحديد «العصابة» وأكبر مجموعة.

```python
import random


def analyze_accounts(size, transfers):
    forest = DisjointSet(size)
    for first, second in transfers:
        forest.union(first, second)

    sizes = {}
    for account in range(size):
        root = forest.find(account)
        sizes[root] = sizes.get(root, 0) + 1

    largest = max(sizes.values())
    return forest.components, largest, sorted(sizes.values(), reverse=True)[:5]


random.seed(0)
account_count = 1000
operations = [(random.randrange(account_count), random.randrange(account_count)) for _ in range(2000)]

components, largest, top_five = analyze_accounts(account_count, operations)
print("components", components)
print("largest", largest)
print("top5", top_five)
```

الناتج:
```text
components 26
largest 975
top5 [975, 1, 1, 1, 1]
```

**النتيجة صادمة:** من 1000 حساب، **975** في مجموعة واحدة، و**25** حساب في مجموعات منفصلة (كل واحد لوحده).

**ليه ده بيحصل؟** 2000 عملية تحويل **عشوائية** على 1000 حساب. ده كفاية جداً عشان كل الحسابات تتوصل.

**الحساب التقريبي:** احتمالية إن حساب معين يفضل **معزول تماماً** = احتمالية إنه مش طرف في أي عملية تحويل. كل عملية بتختار حسابين من 1000، فاحتمالية إن الحساب مش متضمن في عملية واحدة = `(999/1000)² = 0.998001`. على 2000 عملية = `0.998001²⁰⁰⁰ ≈ e⁻⁴ ≈ 0.0183`. يعني **حوالي 18 حساب** متوقع يفضل معزول. شفنا 25 مكون، واللي فيها أكبر من 1 هو 975، فالباقي 25 حساب منفصلين. الرقم قريب من التوقع، وده تأكيد إن الحساب سليم.

**لو الحسابات دي بنوك:** «العصابة» هي أكبر مجموعة متوصلة. في الحالة دي، **975 حساب** كلهم مرتبطين ببعض بشكل مباشر أو غير مباشر. ده مؤشر خطر عالي: تحويلات مالية بين 975 حساب متوصلين.

**كيف تكتشف العصابة الحقيقية؟** الاتصال مش كفاية. لازم تحلل:

- **حجم التحويلات** (المبالغ الكبيرة مش زي الصغيرة).
- **اتجاه التحويلات** (دوائر التحويل).
- **التوقيت** (تحويلات في أوقات غريبة).
- **التكرار** (نفس الحسابين بيحولوا لبعض كتير).

Union-Find بيدي **المكونات المتصلة** بس. ده الخطوة الأولى. بعدها تحتاج تحليل أعمق (community detection، graph algorithms متقدمة).

**الأداء:** 2000 عملية على 1000 حساب. كل `union` عملياً `O(1)` (بسبب `α`). الإجمالي **أقل من ميلي ثانية**. لو استخدمت BFS/DFS لكل زوج، كان ممكن ياخد دقايق.

{{< /solution >}}

## بنستخدمه فين في الشغل

- كشف الدوائر في الشبكات.
- MST (Kruskal).
- ترتيب الصور (Image Processing).
- تحليل الشبكات الاجتماعية (مجموعات).
- التعرف على الحروف (OCR).
- تحليل الفيديوهات (تتبع الأجسام).
- معالجة اللغات (Word Clustering).
- ثبات الشبكات (Network Reliability).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Union-Find مش هيكل بيحمّل كل التاريخ؟ لأننا مش بنحتاج نعرف شكل الشجرة، بنحتاج بس نعرف أي مجموعة. ده بيسمح بتحسينات جذرية. أي مسألة بتحتاج «مين في نفس المجموعة» فيها Union-Find، وأي مسألة بتحتاج «مين فين» محتاجة هيكل تاني.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Path Compression بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="uf1" value="1"><span>بيحذف العقد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="uf1" value="2"><span>بيخلي العقد تشاور على الجذر مباشرة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="uf1" value="3"><span>بيرتب الشجرة</span></label>
</div>
<p class="quiz__explain">بيمنع الشجر من الطول.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إزاي تعرف إذا كان عنصرين في نفس المجموعة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="uf2" value="1"><span>`find(a) == find(b)`</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="uf2" value="2"><span>`parent[a] == parent[b]`</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="uf2" value="3"><span>`a == b`</span></label>
</div>
<p class="quiz__explain">الأب المباشر مش الجذر.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">تعقيد find مع التحسينين؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="uf3" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="uf3" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="uf3" value="3"><span>O(α(n)) ≈ O(1)</span></label>
</div>
<p class="quiz__explain">شبه ثابت.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Union-Find بيفيد في إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="uf4" value="1"><span>الترتيب</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="uf4" value="2"><span>المجموعات المتصلة وكشف الدوائر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="uf4" value="3"><span>البحث الثنائي</span></label>
</div>
<p class="quiz__explain">دمج ومجموعات.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">union بيرجع False معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="uf5" value="1"><span>العنصرين بالفعل في نفس المجموعة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="uf5" value="2"><span>خطأ في الكود</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="uf5" value="3"><span>المجموعة اتملأت</span></label>
</div>
<p class="quiz__explain">فده كشف دايرة في Graph غير موجه.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: شبكة أصدقاء" >}}
اعمل برنامج بيدير شبكة أصدقاء، ويجاوب على الأسئلة.

**معايير النجاح:**
- قراءة 1000 علاقة صداقة.
- تحديد عدد المجموعات.
- سؤال «فلان وفلان أصدقاء مباشر أو غير مباشر؟».
- إضافة صداقة جديدة وتحديث المجموعات.
- طباعة أكبر مجموعة.

**تحدي إضافي:** اعمل «نظام اشتراك» بيستقبل 10 آلاف علاقة، ويطبع أول مرة بيحصل دمج بين مجموعتين كبيرتين.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تكتشف دايرة في Graph غير موجه بكفاءة؟

**الإجابة:** بـ Union-Find: لكل ضلع (u, v)، جرّب union. لو رجعت False (العنصرين بالفعل في نفس المجموعة)، يبقى فيه دايرة. التعقيد تقريباً O(m α(n)).

اللي بيفرّقك: إنك تذكر إن الكشف ده في Graph غير موجه، وفي Graph موجه محتاج DFS بـ 3 ألوان أو Kahn، لأن اتجاه الضلع بيفرق.
{{< /interview >}}

{{< summary >}}
- Union-Find: مجموعات منفصلة بعمليتين.
- Path Compression + Union by Rank = O(α(n)).
- كشف دايرة غير موجهة بـ union False.
- مش بيدعم الحذف/الفصل.
{{< /summary >}}

{{< again >}}
تخيل إنك بتنظم طلبة في مجموعات. كل واحد عارف زميله في المجموعة. لو عايز تعرف إذا كانوا في نفس المجموعة، بتسأل كل واحد مين زميله، لحد ما توصل للقائد. القائد هو الجذر. بعد كده، بتخلي كل واحد يعرف القائد مباشرة، فالسؤال بيبقى سريع.
{{< /again >}}

{{< grandma >}}
زي ما تجمع العيلة في فرح. كل واحد بيتجمع مع قرايبه، والقرايب بيتجمعوا مع بعض. عشان تعرف إذا كانوا من نفس العيلة، بتسأل عن الجد الكبير. لو نفس الجد، يبقى عيلة واحدة. الدمج بيخلي الجدين يشاوروا على واحد.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [CP-Algorithms](https://cp-algorithms.com/) — خوارزميات المسابقات
- [VisuAlgo — NUS](https://visualgo.net/) — تشغيل الهياكل خطوة بخطوة
