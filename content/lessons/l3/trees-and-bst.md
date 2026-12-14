---
title: "الشجر وBinary Search Tree"
level: "L3"
weight: 6
date: 2026-12-11
tags: ["data-structures"]
description: "الشجرة هيكل بيفرّع، وBST شجرة بتحفظ الترتيب. منه جاي فهارس قواعد البيانات وكل مكان محتاج بحث وترتيب مع بعض."
reviewed: false
---

{{< learn >}}
- تفهم مصطلحات الشجرة: جذر، ورقة، عمق، ارتفاع.
- تعرف خصائص BST.
- تضيف وتبحث في BST في O(log n) متوسط.
- تعرف ليه BST بيرجع لـ O(n) في أسوأ حالة.
{{< /learn >}}

{{< prereq >}}
درس Linked List ودرس البحث الثنائي لو قرأته.
{{< /prereq >}}

## المشكلة

عندك 10 آلاف رقم، وعايز في نفس الوقت:

1. تبحث برقم بسرعة.
2. تطلع الأرقام مرتبة.

الـ Hash Table بيديك بحث سريع لكن مش مرتب. المصفوفة المرتبة بتديك ترتيب لكن الإضافة غالية.

الشجرة الثنائية للبحث بتديك الاتنين: بحث O(log n) ومرور مرتب O(n).

## محاولتك الأولى

بتستخدم مصفوفة مرتبة وبحث ثنائي. البحث O(log n) تمام، لكن الإضافة O(n) لأنك بتزحزح.

الـ BST بتحل ده: الإضافة O(log n) في المتوسط، بتعديل مؤشرات بس.

## التشبيه

الشجرة الثنائية للبحث زي لعبة تخمين الرقم: بتقول رقم، واللعبة تقولك أكبر ولا أصغر.

كل قرار بيقسّم الاحتمالات لنصين. عشان كده بتوصل في log₂(n) خطوة.

**فين التشبيه بيقف؟** اللعبة عادلة دايماً. الـ BST مش عادلة لو دخلت الأرقام مرتبة، لأنها بتتحول لخط.

## الرسمة

```text
BST:
        8
       / \
      3   10
     / \    \
    1   6    14
       / \   /
      4   7 13

كل عقدة: أصغر منها في الشمال، وأكبر منها في اليمين

بحث عن 6:
8 → 6 أصغر، شمال
3 → 6 أكبر، يمين
6 → وجدته

3 خطوات
```

## التتبع بالإيد

**الإضافة:**

```text
أضف 5:
8 → 5 أصغر، شمال
3 → 5 أكبر، يمين
6 → 5 أصغر، شمال
4 → 5 أكبر، يمين
5 → مكان فاضي، ضيفه

        8
       / \
      3   10
     / \
    1   6
       /
      4
       \
        5
```

**الحالات:**

| العملية | متوسط | أسوأ |
|---|---|---|
| بحث | O(log n) | O(n) |
| إضافة | O(log n) | O(n) |
| حذف | O(log n) | O(n) |
| مرور مرتب | O(n) | O(n) |

**أسوأ حالة:**

```text
أضف 1, 2, 3, 4, 5 بالترتيب:

1
 \
  2
   \
    3
     \
      4
       \
        5

ده مش شجرة، ده خط. البحث O(n).
```

الحل: شجرة متوازنة (AVL، Red-Black). بتضمن الارتفاع O(log n) بغض النظر عن ترتيب الإضافة.

**الحذف:** أصعب عملية، وفيه 3 حالات:

1. ورقة (مفيش أطفال): امسحها.
2. طفل واحد: خلي الطفل يحل مكانها.
3. طفلين: خد أصغر عنصر في الشجرة اليمين (أو أكبر في الشمال) وحطه مكانها.

## المعنى العلمي

الشجرة هي Graph متصل بلا دورات. الـ BST شجرة ثنائية بشرط ترتيب: كل عقدة في الشمال أصغر، وكل عقدة في اليمين أكبر.

**مصطلحات:**

| المصطلح | المعنى |
|---|---|
| Root | العقدة العلوية |
| Leaf | عقدة مالهاش أطفال |
| Height | أطول مسار من الجذر للورقة |
| Depth | المسافة من الجذر لعقدة |
| Balanced | الارتفاع O(log n) |

**ليه BST مهم؟**

- الفهارس في قواعد البيانات بتستخدم B-Tree (نسخة من BST بعدد أطفال أكتر).
- `std::map` في C++ و`TreeMap` في Java مبنيين على شجر متوازن.
- `sortedcontainers` في بايثون بتستخدم شجرة.
- أنظمة الملفات بتستخدم شجر.

**In-order Traversal** على BST بيدي العناصر مرتبة. ده أهم خاصية، وبتستخدمها في كل حاجة محتاجة ترتيب مع بحث.

{{< warning title="غلطة شائعة: BST متوازن دايماً" >}}
لو دخلت البيانات مرتبة، الـ BST بيتحول لخط، والبحث بيبقى O(n).

جرب: أضف 1 لـ 10000 بالترتيب. هتلاقي ارتفاع الشجرة 10000، والبحث بطيء جداً.

الحل في الإنتاج: شجرة متوازنة (AVL، Red-Black، B-Tree) بتعادل نفسها تلقائياً بعد كل إضافة أو حذف.
{{< /warning >}}

## كود

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:
            self.size += 1
            return Node(value)
        if value < node.value:
            node.left = self._insert(node.left, value)
        elif value > node.value:
            node.right = self._insert(node.right, value)
        return node

    def contains(self, value):
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))

    def in_order(self):
        result = []
        self._in_order(self.root, result)
        return result

    def _in_order(self, node, result):
        if node is None:
            return
        self._in_order(node.left, result)
        result.append(node.value)
        self._in_order(node.right, result)


tree = BST()
for value in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    tree.insert(value)

print(tree.in_order())
print(tree.contains(6), tree.contains(5))
print("الارتفاع:", tree.height())
```

لاحظ إن `in_order` بترجع القيم مرتبة بدون أي فرز. ده لأن الترتيب مبني في الشجرة نفسها.

## التعقيد

| العملية | متوسط | أسوأ (شجرة غير متوازنة) |
|---|---|---|
| بحث | O(log n) | O(n) |
| إضافة | O(log n) | O(n) |
| حذف | O(log n) | O(n) |
| ارتفاع | O(log n) | O(n) |

## تمارين

**سهل:** أضف 10 أرقام عشوائية على BST، واطبع المرور الثلاثي (In/Pre/Post).

**متوسط:** اكتب دالة بتحذف عقدة من BST (كل الحالات الثلاثة).

**تحدي:** قيس ارتفاع BST بعد إضافة 1000 رقم مرتب، وبعد إضافة 1000 رقم عشوائي، وقارن.

{{< solution >}}

**سهل:** إضافة 10 أرقام عشوائية على BST وطباعة الترتيبات التلاتة.

```python
import random


class Node:
    __slots__ = ("value", "left", "right")

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root


def inorder(node, result):
    if node:
        inorder(node.left, result)
        result.append(node.value)
        inorder(node.right, result)
    return result


def preorder(node, result):
    if node:
        result.append(node.value)
        preorder(node.left, result)
        preorder(node.right, result)
    return result


def postorder(node, result):
    if node:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(node.value)
    return result


random.seed(7)
values = random.sample(range(1, 100), 10)
print(values)

root = None
for value in values:
    root = insert(root, value)

print("in   ", inorder(root, []))
print("pre  ", preorder(root, []))
print("post ", postorder(root, []))
```

الناتج عندي ببذرة `7`:
```text
[42, 20, 51, 84, 7, 10, 69, 13, 47, 75]
in    [7, 10, 13, 20, 42, 47, 51, 69, 75, 84]
pre   [42, 20, 7, 10, 13, 51, 47, 84, 69, 75]
post  [13, 10, 7, 20, 47, 75, 69, 84, 51, 42]
```

**تحقق سريع:** الـ in-order **مرتب تصاعدي** دايماً، وده أهم اختبار إن الشجرة BST سليمة. لو طلعت مش مرتبة، يبقى فيه خطأ في الإدخال.

`random.seed(7)` عشان الناتج يبقى قابل للتكرار. لو شلت السطر، هتطلع أرقام مختلفة كل مرة، والشجرة هتختلف.

**متوسط:** حذف عقدة من BST، بكل الحالات التلاتة.

```python
def delete(root, value):
    if root is None:
        return None
    if value < root.value:
        root.left = delete(root.left, value)
    elif value > root.value:
        root.right = delete(root.right, value)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        successor = root.right
        while successor.left:
            successor = successor.left
        root.value = successor.value
        root.right = delete(root.right, successor.value)
    return root


for value in [7, 20, 42]:
    root = delete(root, value)
    print("delete", value, "->", inorder(root, []))
```

الناتج:
```text
delete 7 -> [10, 13, 20, 42, 47, 51, 69, 75, 84]
delete 20 -> [10, 13, 42, 47, 51, 69, 75, 84]
delete 42 -> [10, 13, 47, 51, 69, 75, 84]
```

**الحالات التلاتة:**

1. **العقدة ورقة (مفيش أبناء):** `7` مالهاش أبناء. الشرط `root.left is None` بيتحقق، وبيرجع `root.right` اللي هو `None`. الأب بيستقبل `None`، فالعقدة اتشالت.

2. **العقدة لها ابن واحد:** لو العقدة عندها `left` بس، بيرجع `root.left`، والابن بياخد مكان الأب. العكس لو عندها `right` بس.

3. **العقدة لها ابنين:** دي الحالة الصعبة. مش ممكن تشيلها وترجع واحد منهم، لأن التاني هيتعلق في الهوا. الحل: بدّل قيمتها بـ **أصغر قيمة في الشجرة الفرعية اليمين** (الـ successor)، وبعدين احذف الـ successor من اليمين.

**ليه الـ successor؟** لأنه أصغر قيمة أكبر من العقدة، فلو حطيتها مكانها، كل الشمال أصغر منها، وكل اليمين أكبر منها. الشرط بتاع BST بيفضل متحقق.

**الحالة `42`:** عندها ابنين (`20` و`51`). الـ successor هو أصغر قيمة في الشجرة اليمين، يعني `47`. `42` بقت `47`، وبعدين حذفنا `47` من اليمين (وهي كانت ورقة، فاتشالت بسهولة).

**الحالة `20`:** عندها ابنين (`10` و`13`... لأ، `20` عندها `10` شمال و`42` يمين وقت الحذف). الـ successor هو `42` نفسه، لأن `42` مالهاش شمال. القيمة اتبدلت، والحذف من اليمين شال `42`.

**تحدي:** مقارنة ارتفاع BST بعد 1000 رقم مرتب و1000 رقم عشوائي.

```python
import random
import sys


def insert_iterative(root, value):
    node = Node(value)
    if root is None:
        return node
    current = root
    while True:
        if value < current.value:
            if current.left is None:
                current.left = node
                return root
            current = current.left
        elif value > current.value:
            if current.right is None:
                current.right = node
                return root
            current = current.right
        else:
            return root


def height(root):
    if root is None:
        return 0
    depth = 0
    level = [root]
    while level:
        depth += 1
        following = []
        for node in level:
            if node.left:
                following.append(node.left)
            if node.right:
                following.append(node.right)
        level = following
    return depth


def build(values):
    root = None
    for value in values:
        root = insert_iterative(root, value)
    return root


sorted_values = list(range(1, 1001))
random.seed(0)
shuffled = random.sample(range(1, 1001), 1000)

print("sorted height", height(build(sorted_values)))
print("random height", height(build(shuffled)))
print("log2(1000)", round(__import__("math").log2(1000), 2))
print("recursion limit", sys.getrecursionlimit())
```

الناتج:
```text
sorted height 1000
random height 21
log2(1000) 9.97
recursion limit 1000
```

**الفرق كارثي: 1000 مقابل 21.** الشجرة المرتبة بقت **قائمة متصلة** فعلياً. كل رقم جديد أكبر من اللي قبله، فبيروح دايماً على اليمين، ومفيش أي فرع شمال. الارتفاع = عدد العناصر، والبحث بقى `O(n)` بدل `O(log n)`.

الشجرة العشوائية ارتفاعها 21، قريب من `2 × log2(1000) ≈ 20`. النظري `9.97` هو الحد الأدنى لشجرة متوازنة تماماً، والعشوائية بيديها أعمق شوية لأن مفيش ضمان توازن.

**اكتشاف حقيقي أثناء التجربة:** أول ما كتبت `insert` بشكل عودي (زي السهل)، إدخال 1000 رقم مرتب طلّع:

```text
RecursionError: maximum recursion depth exceeded
```

لأن الشجرة بقت بعمق 1000، وكل إدخال بيعمل نداء عودي جديد، وحد بايثون الافتراضي 1000. **فالحل هنا لازم يستخدم `insert_iterative`**، مش النسخة العودية. ده مش تفصيلة أكاديمية: أي كود BST عودي هيفشل على بيانات مرتبة حقيقية.

**الحل الحقيقي للمشكلة دي في الإنتاج:** شجرة متوازنة ذاتياً زي **AVL** أو **Red-Black**. الاتنين بيعملوا دورانات (rotations) بعد كل إدخال عشان يحافظوا على الارتفاع `O(log n)` مهما كان ترتيب البيانات. `dict` في بايثون مش شجرة، بس في لغات تانية (Java's TreeMap) بيستخدموا Red-Black لهذا السبب بالظبط.

{{< /solution >}}

## جرّب بنفسك

{{< game name="bst" title="جرّب شجرة البحث" >}}
أضف أرقام وشوف الشجرة بتتبني إزاي. لاحظ إن كل مرة بتستبعد نص الشجرة.
{{< /game >}}

## بنستخدمه فين في الشغل

- فهارس قواعد البيانات (B-Tree).
- خرائط مرتبة (`TreeMap`, `std::map`).
- أنظمة الملفات.
- Autocomplete (بـ Trie، وهو شجرة متخصصة).
- أي مكان محتاج بحث وترتيب في نفس الوقت.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه قواعد البيانات بتستخدم B-Tree مش BST عادي؟ لأن B-Tree ليها عدد أطفال كبير لكل عقدة (مثلاً 100)، فبتخفض الارتفاع جداً. الارتفاع القليل معناه قراءات أقل من القرص، وده أهم من سرعة المعالج في قواعد البيانات. كل قراءة قرص بتكلف ألاف المرات أكثر من عملية حسابية.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">في BST، فين العنصر الأصغر من العقدة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bs1" value="1"><span>اليمين</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bs1" value="2"><span>فوق</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bs1" value="3"><span>الشمال</span></label>
</div>
<p class="quiz__explain">ده شرط BST.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إضافة 1, 2, 3, 4, 5 على BST بالترتيب، الارتفاع؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bs2" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bs2" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bs2" value="3"><span>O(1)</span></label>
</div>
<p class="quiz__explain">بتتحول لخط.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">أنهي مرور بيدي العناصر مرتبة في BST؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bs3" value="1"><span>Pre-order</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bs3" value="2"><span>In-order</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bs3" value="3"><span>Post-order</span></label>
</div>
<p class="quiz__explain">شمال، جذر، يمين.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">حذف عقدة ليها طفلين، إيه الحل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bs4" value="1"><span>امسحها وامسح أطفالها</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bs4" value="2"><span>خلي الطفل الشمال يحل مكانها</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bs4" value="3"><span>خد أصغر عنصر في اليمين أو أكبر في الشمال</span></label>
</div>
<p class="quiz__explain">الخلف (Successor) أو السابق (Predecessor).</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه قواعد البيانات بتستخدم B-Tree؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bs5" value="1"><span>لأن ارتفاعها أقل، فقراءات قرص أقل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bs5" value="2"><span>لأنها أسهل في الكود</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bs5" value="3"><span>لأنها بتدعم النصوص بس</span></label>
</div>
<p class="quiz__explain">القرص أغلى بكتير من الحساب.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: شجرة بتتكلم" >}}
اعمل برنامج بيبني BST من أرقام عشوائية، ويقارن أدائه بمصفوفة مرتبة.

**معايير النجاح:**
- إضافة 1000 رقم عشوائي، وطباعة الارتفاع.
- إضافة 1000 رقم مرتب، وطباعة الارتفاع.
- بحث عن 100 عنصر في الاتنين وقياس الوقت.
- طباعة In-order للتأكد من الترتيب.

**تحدي إضافي:** نفّذ شجرة AVL بسيطة (بـ Rotation واحدة على الأقل)، وقارن الارتفاع.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تتحقق إن شجرة ثنائية هي BST فعلاً؟

**الإجابة:** مش كفاية تقارن كل عقدة بأطفالها المباشرين. لازم تتأكد إن كل عقدة في الشمال أصغر من الجذر، وكل عقدة في اليمين أكبر. الطريقة: مرور In-order، والتحقق إن الناتج مرتب تصاعدياً. أو تمرير حدود (min, max) في الـ recursion.

اللي بيفرّقك: إنك تذكر الغلطة الشائعة: عقدة في الشمال ممكن تكون أصغر من أبوها لكن أكبر من الجد، وده يكسر BST.
{{< /interview >}}

{{< summary >}}
- BST: شمال أصغر، يمين أكبر.
- بحث وإضافة O(log n) متوسط، O(n) أسوأ.
- In-order بيدي ترتيب.
- الشجرة المتوازنة بتمنع الحالة الأسوأ.
{{< /summary >}}

{{< again >}}
تخيل إنك بتدوّر على كلمة في قاموس ورقي. بتفتح في النص، وتقرر تروح يمين ولا شمال. كل قرار بيقصّ النص. الـ BST كده: كل مقارنة بتقصّ الاحتمالات، لحد ما توصل. لكن لو الكلمات مرصوصة بشكل غلط، بتبقى بتلف على كل صفحة.
{{< /again >}}

{{< grandma >}}
زي ما تسأل «أكبر من 50 ولا أصغر؟» في لعبة تخمين الرقم. كل سؤال بيقصّ النص. لو لعبتها بذكاء، بتوصل في 7 أسئلة من 100 رقم.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [VisuAlgo — NUS](https://visualgo.net/) — تشغيل الهياكل خطوة بخطوة
- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
