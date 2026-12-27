---
title: "Linked List"
level: "L3"
weight: 2
date: 2026-12-27
tags: ["data-structures"]
description: "القائمة المترابطة بتخزّن كل عنصر في مكان مختلف في الذاكرة، وبتربطهم بمؤشرات. ده بيخلي الإضافة رخيصة، والوصول غالي."
reviewed: false
---

{{< learn >}}
- ترسم قائمة مترابطة وتعرف معنى العقدة والمؤشر.
- تضيف وتحذف في O(1) لما تكون واقف في المكان الصح.
- تفرّق بين Singly وDoubly.
- تعرف ليه الحذف من غير بحث غالباً وهم.
{{< /learn >}}

{{< prereq >}}
درس المصفوفات والقوائم.
{{< /prereq >}}

## المشكلة

عندك قائمة أسماء، وبيوصل اسم جديد كل ثانية، ولازم تحطه في الأول. لو استخدمت مصفوفة، كل إضافة هتزحزح كل الأسماء. مع 100 ألف اسم، ده بطيء.

القائمة المترابطة بتحل ده: الإضافة في الأول خطوة واحدة، لأن مفيش حاجة بتتزحزح.

## محاولتك الأولى

بتقول «`list.insert(0, x)` سريع، مش مشكلة». جربه على 100 ألف إضافة وشوف الوقت. هتلاقي المصفوفة بتنهار، لأن كل إضافة بتنسخ القائمة كلها.

## التشبيه

المصفوفة زي صف كراسي ملزوقين في الأرض. القائمة المترابطة زي مجموعة ناس ماسكين إيد بعض: كل واحد عارف مين اللي جنبه، ومش لازم يكونوا واقفين جنب بعض.

لو حد جديد عايز يدخل في النص، يفك الإيد اللي بين اتنين ويتمسك بيهم. مفيش حد بيتحرك من مكانه.

**فين التشبيه بيقف؟** الناس ممكن تمسك إيدين (Doubly)، أو إيد واحدة بس (Singly). وكمان لو عايز توصل للشخص رقم 500، لازم تمشي على الإيدين واحد واحد.

## الرسمة

```text
Singly:
head → [10 | →] → [20 | →] → [30 | →] → None

Doubly:
head → [← | 10 | →] ⇄ [← | 20 | →] ⇄ [← | 30 | →] ← tail

كل عقدة: (data, next)
Doubly: (prev, data, next)
```

## التتبع بالإيد

**الإضافة في الأول:**

```text
قبل:  head → [10] → [20] → None
جديد: [5]
بعد:  head → [5] → [10] → [20] → None

الخطوات:
next الجديد = head الحالي
head = العقدة الجديدة
```

خطوتين. **O(1)**.

**الحذف من الأول:** `head = head.next`. خطوة واحدة.

**الوصول للعنصر رقم k:** لازم تمشي من الـ head. **O(k)**، يعني **O(n)** في المتوسط.

**الإضافة في النص:** لو إنت واقف على العقدة اللي قبل المكان، خطوتين. لكن الوصول للعقدة دي نفسه O(n).

| العملية | مصفوفة | Linked List |
|---|---|---|
| وصول بفهرس | O(1) | O(n) |
| إضافة في الأول | O(n) | O(1) |
| إضافة في الآخر | O(1)* | O(n) بدون tail، O(1) مع tail |
| حذف من الأول | O(n) | O(1) |
| بحث | O(n) | O(n) |
| ذاكرة إضافية | منخفضة | مؤشر لكل عقدة |

## المعنى العلمي

القائمة المترابطة هي أول هيكل بيانات **ديناميكي** حقيقي: مش محتاجة تعرف الحجم مقدماً، ومش محتاجة بلوك متصل في الذاكرة.

الثمن: كل عقدة بتاخد ذاكرة زيادة للمؤشر (8 بايت في أنظمة 64 بت)، والذاكرة مبعترة، فالـ Cache بيضيع.

في بايثون، مفيش Linked List جاهزة في المكتبة القياسية. `collections.deque` قريبة، بس هي **Doubly Linked List من البلوكات**، مش عقدة واحدة لكل عنصر.

فيه تطبيقات مشهورة:
- **LRU Cache**: قائمة مترابطة + قاموس.
- **Merging two sorted lists**: خطوة واحدة في كل مرة.
- **Undo/Redo**: في بعض التصميمات.
- **Free List** في إدارة الذاكرة.

{{< warning title="غلطة شائعة: الحذف O(1) دايماً" >}}
الحذف من قائمة مترابطة **O(1)** بس لو إنت ماسك المؤشر للعقدة اللي قبلها. لو عايز تحذف قيمة معينة، لازم تلاقيها الأول، وده **O(n)**.

في الانترفيو، لو قالك «احذف عقدة»، اسأل: عندي مؤشر ليها؟ عندي مؤشر للي قبلها؟ ده بيغيّر الجواب تماماً.

وفي Doubly، الحذف O(1) لو عندك مؤشر للعقدة نفسها، لأنها عارفة اللي قبلها.
{{< /warning >}}

## كود

```python
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def prepend(self, value):
        self.head = Node(value, self.head)
        self.size += 1

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
        self.size += 1

    def remove_first(self):
        if self.head is None:
            raise IndexError("القائمة فاضية")
        value = self.head.value
        self.head = self.head.next
        self.size -= 1
        return value

    def find(self, value):
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return -1

    def to_list(self):
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def reverse(self):
        previous = None
        current = self.head
        while current is not None:
            nxt = current.next
            current.next = previous
            previous = current
            current = nxt
        self.head = previous


ll = LinkedList()
for value in [3, 2, 1]:
    ll.prepend(value)
ll.append(4)
print(ll.to_list())
ll.reverse()
print(ll.to_list())
print(ll.find(2))
```

`reverse` هي أشهر سؤال في الانترفيو عن Linked List. الفكرة: بدل ما تعدّل القيم، بتعدّل المؤشرات. لازم تحفظ `next` قبل ما تغيّره، وإلا تفقد باقي القائمة.

{{< trace name="linked-list" />}}

## التعقيد

| العملية | الوقت |
|---|---|
| prepend | O(1) |
| append بدون tail | O(n) |
| append مع tail | O(1) |
| remove first | O(1) |
| find | O(n) |
| reverse | O(n) وقت، O(1) ذاكرة |

## تمارين

**سهل:** اكتب دالة بتطبع القائمة من الآخر للأول (باستخدام Stack أو Recursion).

**متوسط:** اكتب دالة بتشيل كل التكرار من قائمة مرتبة في O(n) وO(1) ذاكرة.

**تحدي:** اكتب دالة بتلاقي العقدة في النص (بسرعة السلحفاة والأرنب)، وجربها على قائمة فيها دورة.

{{< solution >}}

**سهل:** طباعة القائمة من الآخر للأول بـ Stack أو Recursion.

```python
class Node:
    __slots__ = ("value", "next")

    def __init__(self, value, following=None):
        self.value = value
        self.next = following


def build(values):
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def to_list(head):
    result = []
    while head:
        result.append(head.value)
        head = head.next
    return result


def print_reverse_stack(head):
    stack = []
    while head:
        stack.append(head.value)
        head = head.next
    result = []
    while stack:
        result.append(stack.pop())
    return result


def print_reverse_recursion(head):
    if head is None:
        return []
    return print_reverse_recursion(head.next) + [head.value]


head = build([1, 2, 3, 4, 5])
print(to_list(head))
print(print_reverse_stack(head))
print(print_reverse_recursion(head))
```

الناتج تلات مرات `[5, 4, 3, 2, 1]`.

الـ Stack بيشتغل لأن `append` و`pop` من الآخر `O(1)`، فبتحط العناصر بالترتيب وبعدين تسحبهم بالعكس.

العودية بتعمل نفس الشغل بشكل تلقائي: كل نداء بيستنى اللي بعده يرجع، والـ `+ [head.value]` بيلزق القيمة **بعد** النتيجة، فالترتيب بينعكس.

**تحذير العودية:** لو القائمة فيها أكتر من ~1000 عقدة، هتطلع `RecursionError`. النسخة بـ Stack مالهاش الحد ده، فهي أأمن للاستخدام الحقيقي.

**متوسط:** شيل التكرار من قائمة مرتبة في `O(n)` و`O(1)` ذاكرة.

```python
def remove_duplicates(head):
    current = head
    while current and current.next:
        if current.value == current.next.value:
            current.next = current.next.next
        else:
            current = current.next
    return head


print(to_list(remove_duplicates(build([1, 1, 2, 3, 3, 3, 4]))))
```

الناتج `[1, 2, 3, 4]`.

الحيلة: مش بتحتاج تتحرك إلا لما تلاقي قيمتين **مختلفتين**. لو لقيت تكرار، بتشيل العقدة اللي بعدك وبتفضل في مكانك، عشان تشوف لو فيه تكرار تالت.

تتبع `[1, 1, 2, 3, 3, 3, 4]`:
- `1` و`1` متساويين: نشيل التاني. القائمة `[1, 2, 3, 3, 3, 4]`، ونفضل على `1`.
- `1` و`2` مختلفين: نتحرك لـ `2`.
- `2` و`3` مختلفين: نتحرك لـ `3`.
- `3` و`3` متساويين: نشيل. `[1, 2, 3, 3, 4]`، ونفضل على `3`.
- `3` و`3` متساويين: نشيل. `[1, 2, 3, 4]`، ونفضل على `3`.
- `3` و`4` مختلفين: نتحرك لـ `4`.
- `4` آخر عنصر: الحلقة بتوقف.

الذاكرة `O(1)` لأنك مش بتعمل أي هيكل جديد، بس بتغيّر المؤشرات. الشرط `current and current.next` مهم، لأنه بيمنع `AttributeError` لما توصل لآخر عنصر.

**ملاحظة:** الحل ده بيشتغل على قائمة **مرتبة** بس. لو القائمة مش مرتبة، لازم تستخدم `set`، وده هيبقى `O(n)` ذاكرة.

**تحدي:** العقدة في النص بـ Floyd's cycle detection (السلحفاة والأرنب).

```python
def has_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


print(has_cycle(build([1, 2, 3])))

cyclic = build([1, 2, 3, 4])
cyclic.next.next.next.next = cyclic.next
print(has_cycle(cyclic))
```

الناتج `False` و`True`.

**إزاي بيكتشف الدورة؟** السلحفاة بتتحرك خطوة، والأرنب خطوتين. لو فيه دورة، الأرنب هيلف ويلحق السلحفاة في الآخر، لأن الفرق بينهم بيزيد خطوة في كل لفّة، والفرق ده modulo طول الدورة بيوصل صفر.

لو مفيش دورة، الأرنب بيوصل لـ `None` قبل السلحفاة، والحلقة بتوقف.

**ليه `fast and fast.next`؟** لأنك بتقرا `fast.next.next`. لو `fast` هو `None`، أو `fast.next` هو `None`، القراءة هترمي `AttributeError`.

**إيجاد بداية الدورة** محتاج خطوة زيادة:

```python
def find_cycle_start(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None

    slow = head
    while slow is not fast:
        slow = slow.next
        fast = fast.next
    return slow


cyclic = build([1, 2, 3, 4])
cyclic.next.next.next.next = cyclic.next
print(find_cycle_start(cyclic).value)
```

الناتج `2`، وهي العقدة اللي الدورة بتبدأ منها. الإثبات رياضي (المسافة من البداية لبداية الدورة بتساوي المسافة من نقطة اللقاء لبداية الدورة)، بس الفكرة إنك بترجع السلحفاة للبداية وبتخلي الاتنين يتحركوا بسرعة واحدة، وهيتقابلوا عند بداية الدورة.

{{< /solution >}}

## جرّب بنفسك

{{< game name="linked-list" title="جرّب المشي على القائمة" >}}
امشي عقدة عقدة وشوف إزاي كل عقدة بتشاور على اللي بعدها، وإن الوصول للعنصر رقم n محتاج n خطوة.
{{< /game >}}

## بنستخدمه فين في الشغل

- LRU Cache (قائمة + قاموس).
- دمج قوائم مرتبة (Merge K Sorted Lists).
- إدارة الذاكرة (Free Lists).
- تحرير الأوامر في بعض المحررات.
- بناء هياكل أعقد زي الشجر والـ Graph.

{{< bit state="normal" >}}
حاجة بتفرّق في الانترفيو: لما تكتب حل Linked List، اسأل نفسك «لو القائمة فاضية؟ لو فيها عنصر واحد؟ لو بندوّر على الـ head؟». أغلب الباجات في أسئلة الـ Linked List جاية من الحالات الحدية دي، مش من المنطق الأساسي.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">إضافة عنصر في أول Linked List تعقيدها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ll1" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ll1" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ll1" value="3"><span>O(1)</span></label>
</div>
<p class="quiz__explain">مؤشرين وبس.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">الوصول للعنصر رقم k في Linked List؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ll2" value="1"><span>O(k)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ll2" value="2"><span>O(1)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ll2" value="3"><span>O(log k)</span></label>
</div>
<p class="quiz__explain">لازم تمشي من الأول.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">الحذف من Linked List O(1) إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ll3" value="1"><span>دايماً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ll3" value="2"><span>لما يكون عندك مؤشر للعقدة اللي قبلها</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ll3" value="3"><span>أبداً</span></label>
</div>
<p class="quiz__explain">وإلا لازم تدوّر الأول، وده O(n).</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه Linked List أبطأ عملياً من مصفوفة في اللف؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ll4" value="1"><span>لأن تعقيدها أعلى</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ll4" value="2"><span>لأ، هي أسرع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ll4" value="3"><span>لأن العقد مبعترة في الذاكرة، فالـ Cache بيضيع</span></label>
</div>
<p class="quiz__explain">القفزات في الذاكرة بتكلف.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">في عكس القائمة، إيه أهم خطوة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ll5" value="1"><span>تغيير القيم</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ll5" value="2"><span>حفظ next قبل تغيير المؤشر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ll5" value="3"><span>حذف الـ head</span></label>
</div>
<p class="quiz__explain">من غير الحفظ ده، بتفقد باقي القائمة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: قائمة بإيدك" >}}
اكتب كلاس Linked List كامل، وقارنه بالمصفوفة.

**معايير النجاح:**
- prepend، append، remove_first، find، reverse.
- بيطبع القائمة في كل خطوة.
- اختبار على 1000 إضافة في الأول، وقارن الوقت بالمصفوفة.
- مفيش خطأ لو القائمة فاضية.

**تحدي إضافي:** زوّد `tail` عشان `append` يبقى O(1)، وقيس الفرق.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تلاقي العقدة في نص قائمة مترابطة في خطوة واحدة تقريباً؟

**الإجابة:** بسرعة السلحفاة والأرنب: مؤشرين، واحد بيمشي خطوة والتاني خطوتين. لما السريع يوصل للآخر، البطيء بيبقى في النص.

اللي بيفرّقك: إنك تذكر إن نفس التقنية بتكتشف الدورة في القائمة: لو السريع لقط البطيء، فيه دورة.
{{< /interview >}}

{{< summary >}}
- العقدة = قيمة + مؤشر.
- إضافة/حذف في الأول O(1)، وصول O(n).
- الحذف O(1) بشرط وجود مؤشر للي قبلها.
- العكس بيتغيّر فيه المؤشرات، مش القيم.
{{< /summary >}}

{{< again >}}
تخيل إنك في صف ناس ماسكين إيدين. عايز تدخل في الأول؟ سهلة، امسك إيد أول واحد. عايز توصل للشخص رقم 500؟ لازم تمشي على الإيدين واحد واحد. الصف مش محتاج مكان واسع، بس المشي بطيء.
{{< /again >}}

{{< grandma >}}
زي ما تقول «رايح لفلان اللي جنب فلان اللي جنب فلان». كل واحد عارف اللي جنبه بس. عايز توصل للأخير؟ لازم تسأل واحد ورا التاني.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [VisuAlgo — NUS](https://visualgo.net/) — تشغيل الهياكل خطوة بخطوة
- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
