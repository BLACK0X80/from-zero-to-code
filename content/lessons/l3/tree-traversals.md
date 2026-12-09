---
title: "المرور على الشجرة"
level: "L3"
weight: 7
date: 2026-04-09
tags: ["data-structures"]
description: "كل شجرة ممكن تتمشى عليها بأربع طرق. كل طريقة بتطلع ترتيب مختلف، وكل ترتيب ليه استخدام."
---

{{< learn >}}
- تفرّق بين In-order وPre-order وPost-order وLevel-order.
- تكتب كل واحد بـ recursion وبـ Stack/Queue.
- تعرف استخدام كل ترتيب.
- تحسب الارتفاع والعمق.
{{< /learn >}}

{{< prereq >}}
درس الشجر وBST.
{{< /prereq >}}

## المشكلة

عندك شجرة ملفات، وعايز تعرضها في الـ Terminal. أو عندك تعبير رياضي في شجرة، وعايز تحوّله لنص.

كل حالة محتاجة ترتيب مختلف للمرور. مش أي ترتيب ينفع.

## محاولتك الأولى

بتستخدم In-order لكل حاجة. ده بيشتغل في BST لإخراج المرتب، لكن في شجرة الملفات بيطلع ترتيب غريب، لأنك محتاج تعرض الأب قبل الأبناء.

## التشبيه

الشجرة زي مبنى إداري. المرور عليه ممكن يكون:

- **Pre-order**: تدخل الأوضة، وتعلن، وبعدها تدخل الأوض اللي جواها. زي إعلان المدير قبل الفريق.
- **In-order**: تدخل الشمال، وترجع، وبعدها المدير، وبعدها اليمين. زي قراية كتاب من الشمال لليمين.
- **Post-order**: تدخل الأوض كلها الأول، وتعلن في الآخر. زي ما تحسب مصاريف كل قسم قبل ما تجمع الإجمالي.
- **Level-order**: تمشي دور دور. زي ما تنادي كل الطوابق بالترتيب.

**فين التشبيه بيقف؟** المبنى ليه طوابق. الشجرة ممكن تكون غير متوازنة، فالمستوى مش زي الطابق.

## الرسمة

```text
        8
       / \
      3   10
     / \    \
    1   6    14

Pre-order:  8, 3, 1, 6, 10, 14    (جذر، شمال، يمين)
In-order:   1, 3, 6, 8, 10, 14    (شمال، جذر، يمين)
Post-order: 1, 6, 3, 14, 10, 8    (شمال، يمين، جذر)
Level-order: 8, 3, 10, 1, 6, 14   (مستوى بمستوى)
```

## التتبع بالإيد

**Pre-order** — استخدمه لما تحتاج تنسخ شجرة أو تحفظها.

```text
زور الجذر
امش على الشمال
امش على اليمين
```

**In-order** — استخدمه في BST لإخراج مرتب.

```text
امش على الشمال
زور الجذر
امش على اليمين
```

**Post-order** — استخدمه لما تحتاج تحسب حاجة من الأبناء للأب (زي حجم مجلد).

```text
امش على الشمال
امش على اليمين
زور الجذر
```

**Level-order** — بيستخدم Queue، مش recursion.

```text
حط الجذر في Queue
لما Queue مش فاضي:
  اطلع عقدة، اطبعها
  حط أطفالها في Queue
```

**مثال شجرة ملفات:**

```text
project/
├── src/
│   ├── main.py
│   └── utils.py
└── README.md

Post-order (حساب الحجم):
main.py + utils.py → حجم src
README.md
حجم src + README = حجم project

Pre-order (العرض):
project → src → main.py → utils.py → README.md
```

## المعنى العلمي

المرور على الشجرة هو تطبيق مباشر للـ recursion. كل نوع مرور هو ترتيب زيارة الجذر بالنسبة للأبناء.

**الاستخدامات:**

| النوع | الاستخدام |
|---|---|
| Pre-order | نسخ الشجرة، التعبيرات Prefix، عرض الهيكل |
| In-order | BST مرتب، التعبيرات Infix |
| Post-order | حساب الحجم، التعبيرات Postfix، حذف الشجرة |
| Level-order | BFS، أقصر مسافة، عرض مستوى بمستوى |

**التعبيرات الرياضية:**

```text
الشجرة:
    +
   / \
  *   3
 / \
2   4

Pre-order: + * 2 4 3   (Prefix / Polish)
In-order:  2 * 4 + 3   (Infix، محتاج أقواس)
Post-order: 2 4 * 3 +  (Postfix / RPN)
```

Postfix هو أسهل واحد في التقييم بـ Stack، عشان كده الآلات الحاسبة القديمة كانت بتستخدمه.

**المرور بـ Stack بدل recursion:** أي recursion ممكن تتحول لـ Stack صريح. ده بيوفر عليك Stack Overflow لو الشجرة عميقة.

{{< warning title="غلطة شائعة: خلط In-order بـ Pre-order" >}}
In-order في شجرة عادية (مش BST) مالهاش معنى خاص. ترتيب الشجرة العادي مش مرتب، فـ In-order بيطلع ترتيب عشوائي.

In-order بتدي ترتيب مفيد بس في BST. في شجرة عادية، Pre-order أو Post-order أنسب.

وفي الانترفيو، لو قالك «اطبع مرتب من شجرة»، أول سؤال: «هي BST؟» — لأن الجواب بيتغير.
{{< /warning >}}

## كود

```python
from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def pre_order(node):
    if node is None:
        return []
    return [node.value] + pre_order(node.left) + pre_order(node.right)


def in_order(node):
    if node is None:
        return []
    return in_order(node.left) + [node.value] + in_order(node.right)


def post_order(node):
    if node is None:
        return []
    return post_order(node.left) + post_order(node.right) + [node.value]


def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result


def in_order_iterative(root):
    result = []
    stack = []
    node = root
    while stack or node:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        result.append(node.value)
        node = node.right
    return result


def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)


root = Node(8)
root.left = Node(3)
root.right = Node(10)
root.left.left = Node(1)
root.left.right = Node(6)
root.right.right = Node(14)

print(pre_order(root))
print(in_order(root))
print(post_order(root))
print(level_order(root))
print(in_order_iterative(root))
print("الارتفاع:", height(root))
print("عدد العقد:", count_nodes(root))
```

`in_order_iterative` بيستخدم Stack صريح، ومفيش recursion. ده مفيد للشجر العميقة.

`count_nodes` هو مثال على استخدام Post-order: بتحتاج نتيجة الأبناء قبل الأب.

## التعقيد

| العملية | الوقت | الذاكرة |
|---|---|---|
| كل طرق المرور | O(n) | O(h) recursion، أو O(w) لـ Level-order |
| الارتفاع | O(n) | O(h) |

`h` هو ارتفاع الشجرة، و`w` هو أعرض مستوى. في الشجرة المتوازنة، `h = log n`.

## تمارين

**سهل:** ارسم شجرة صغيرة واطبع الأربع ترتيبات بالإيد، وتأكد بالكود.

**متوسط:** اكتب دالة بتحسب حجم كل مجلد في شجرة ملفات (Post-order).

**تحدي:** اكتب دالة بتطبع الشجرة بشكل مرئي (زي الشجر اللي فوق)، باستخدام Pre-order مع مسافات.

## بنستخدمه فين في الشغل

- عرض ملفات ومجلدات.
- تقييم التعبيرات الرياضية (Compilers).
- نسخ شجرة أو حفظها في ملف.
- حذف شجرة بأمان (Post-order، عشان تحذف الأبناء الأول).
- BFS على الشجر (Level-order).
- أي DOM في الـ HTML، المرور عليه بنفس المبدأ.

{{< bit state="normal" >}}
حاجة بتفرّقك: المرور على الشجرة هو نفس المرور على الـ Graph، بفرق واحد: الشجرة مالهاش دورات، فمفيش داعي تحفظ اللي زرته. في الـ Graph لازم تحفظ، وإلا هتلف للأبد.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">In-order في BST بيطلع الترتيب إزاي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr1" value="1"><span>عشوائي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr1" value="2"><span>مرتب تصاعدي</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr1" value="3"><span>مرتب تنازلي</span></label>
</div>
<p class="quiz__explain">شمال، جذر، يمين.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Level-order بيستخدم إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr2" value="1"><span>Queue</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr2" value="2"><span>Stack</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr2" value="3"><span>Heap</span></label>
</div>
<p class="quiz__explain">عشان يمشي مستوى بمستوى.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">حساب حجم مجلد (من الأبناء للأب) بيستخدم أنهي مرور؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr3" value="1"><span>Pre-order</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr3" value="2"><span>In-order</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr3" value="3"><span>Post-order</span></label>
</div>
<p class="quiz__explain">لازم تجمع الأبناء الأول.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">تعبير Postfix بيتقيّم بأي هيكل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr4" value="1"><span>Queue</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr4" value="2"><span>Stack</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr4" value="3"><span>Hash Table</span></label>
</div>
<p class="quiz__explain">زي الآلات الحاسبة القديمة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">تعقيد المرور على شجرة فيها n عقدة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr5" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr5" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr5" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">كل عقدة بتتزار مرة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: شجرة ملفات" >}}
اعمل برنامج بيمثل شجرة ملفات، ويعرضها بأربع طرق، ويحسب الأحجام.

**معايير النجاح:**
- شجرة فيها 3 مستويات على الأقل.
- العرض بـ Pre-order مع مسافات (زي `tree`).
- حساب حجم كل مجلد بالـ Post-order.
- طباعة الأحجام من الأصغر للأكبر.

**تحدي إضافي:** خليه يقرا مجلد حقيقي من الجهاز، ويطبق نفس الحسابات.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تحسب ارتفاع شجرة بدون recursion؟

**الإجابة:** بـ Level-order: كل مستوى بتعدّه، والارتفاع هو عدد المستويات. أو بـ Post-order مع Stack صريح، وكل عقدة بتحمل ارتفاعها.

اللي بيفرّقك: إنك تذكر إن الارتفاع مش عدد العقد، وإن الشجرة المتوازنة ارتفاعها log n، وغير المتوازنة ممكن تكون n.
{{< /interview >}}

{{< summary >}}
- Pre/In/Post: جذر قبل، وسط، بعد.
- Level-order بيستخدم Queue.
- Post-order للأب بعد الأبناء (حساب الحجم).
- كل المرور O(n).
{{< /summary >}}

{{< again >}}
تخيل إنك بتقرا شجرة عائلة. Pre-order: تبص على الجد، وبعدها الأبناء، وبعدها الأحفاد. Post-order: تبص على الأحفاد الأول، وتطلع. Level-order: تمشي جيل جيل. نفس الشجرة، أربع طرق للنظر.
{{< /again >}}

{{< grandma >}}
زي ما تعدّ شقة: بتدخل الأوضة، وبعدها الأوضة اللي جواها، وبعدها ترجع. الترتيب بيفرق في إيه اللي بتعدّه الأول.
{{< /grandma >}}
