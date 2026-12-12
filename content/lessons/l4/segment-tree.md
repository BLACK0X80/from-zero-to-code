---
title: "Segment Tree"
level: "L4"
weight: 21
date: 2026-12-09
tags: ["algorithms"]
description: "لما البيانات بتتغير والاستعلامات نطاقات، Segment Tree بيديك الاتنين في O(log n)."
---

{{< learn >}}
- تفهم ليه Prefix Sums مش كفاية مع التعديلات.
- تبني Segment Tree من مصفوفة.
- تنفذ query وupdate بـ recursion.
- تعرف Fenwick Tree كبديل أخف.
{{< /learn >}}

{{< prereq >}}
درس Prefix Sums ودرس Divide and Conquer ودرس الشجر.
{{< /prereq >}}

## المشكلة

عندك مصفوفة 100 ألف عنصر، وفيه عمليتين مختلطة:
1. «غيّر العنصر i لقيمة جديدة».
2. «مجموع العناصر من l لـ r».

الـ Prefix Sums بتجاوب على السؤال التاني في O(1)، لكن التعديل بيكلف O(n) لإعادة البناء. مع 100 ألف تعديل، ده `10¹⁰`.

Segment Tree بيديك الاتنين في O(log n).

## محاولتك الأولى

بتستخدم Prefix وتعيد بناءه بعد كل تعديل. صح، بس بطيء. أو بتحسب المجموع بلفّة، O(n) لكل سؤال، وده بطيء برضه.

Segment Tree بيحل التناقض: بيحفظ المجاميع في شجرة، والتعديل بيحدّث O(log n) عقدة بس.

## التشبيه

تخيل إنك عندك كشكول فيه أعمدة. مجموع كل عمود مكتوب في هامش. لو غيّرت رقم في العمود، بتحدّث مجموع العمود بس، مش الكشكول كله.

Segment Tree كده: كل عقدة فيها مجموع جزء. التعديل بيحدّث العقد اللي فوق الجزء بس، وده log n مستوى.

**فين التشبيه بيقف؟** الكشكول ليه أعمدة ثابتة. الـ Segment Tree بيتقسم لنصين كل مرة، فبيغطي أي نطاق.

## الرسمة

```text
المصفوفة: [1, 3, 5, 7, 9, 11]

Segment Tree (مجموع):
              [0..5] = 36
            /            \
       [0..2]=9        [3..5]=27
       /      \         /      \
   [0..1]=4  [2]=5  [3..4]=16  [5]=11
   /    \            /     \
 [0]=1 [1]=3      [3]=7   [4]=9

السؤال عن مجموع [1..4]:
[1..4] = 3 + 5 + 7 + 9 = 24
الشجرة بترجعها من 3 عقد: [1]=3، [2]=5، [3..4]=16
```

## التتبع بالإيد

**البناء (Build):**

```text
build(node, start, end):
  لو start == end:
      tree[node] = items[start]
      return
  mid = (start + end) // 2
  build(2*node, start, mid)
  build(2*node+1, mid+1, end)
  tree[node] = tree[2*node] + tree[2*node+1]
```

الشجرة بتتبني في O(n)، لأن كل عقدة بتتحسب مرة.

**الاستعلام (Query):**

```text
query(node, start, end, l, r):
  لو النطاق [l..r] مفيش تقاطع مع [start..end]:
      return 0 (أو القيمة المحايدة)
  
  لو [start..end] داخل [l..r]:
      return tree[node]
  
  mid = (start + end) // 2
  return query(left) + query(right)
```

بيزور O(log n) عقدة في المتوسط، وأقصى 4 log n.

**التعديل (Update):**

```text
update(node, start, end, index, value):
  لو start == end:
      tree[node] = value
      return
  mid = (start + end) // 2
  لو index <= mid: update(left)
  غير كده: update(right)
  tree[node] = tree[2*node] + tree[2*node+1]
```

بيحدّث عقدة واحدة لكل مستوى، فالتعقيد O(log n).

**مثال تعديل:**

```text
غيّر items[1] من 3 لـ 10

[0..1] = 1 + 10 = 11
[0..2] = 11 + 5 = 16
[0..5] = 16 + 27 = 43

3 عقد بس اتغيروا، مش 6.
```

## المعنى العلمي

Segment Tree هي شجرة ثنائية كاملة بتمثل نطاقات. كل عقدة بتغطي نطاق، وأطفالها بيقسموه لنصين.

**الاستخدامات:**

| العملية | Segment Tree | Prefix | مصفوفة |
|---|---|---|---|
| مجموع نطاق | O(log n) | O(1) | O(n) |
| تعديل | O(log n) | O(n) | O(1) |
| بناء | O(n) | O(n) | O(1) |

**العمليات اللي بتدعمها:** المجموع، الأقل، الأكبر، GCD، عدد العناصر اللي تحقق شرط، وغيرها. أي **عملية تجميع** (Associative) تنفع. لكن مش كل عملية تنفع مع Lazy Propagation.

**Lazy Propagation:** لو محتاج تعديل نطاق كامل (مثلاً «زوّد 5 على كل عنصر من l لـ r»)، بتستخدم تأجيل التحديث. العقدة بتسجل «فيه 5 لازم يتضاف»، وبتحسب أثرها على المجموع، وبتنزّل التأجيل لأطفالها لما تحتاجهم. ده بيخلي تعديل النطاق O(log n) مش O(n).

**Fenwick Tree (BIT):** بديل أخف وأسرع في الكتابة، بيدعم المجموع والتعديل في O(log n)، لكن مش بيدعم كل العمليات (زي Range Min Query). مساحته O(n) بس، وكوده أقصر بحوالي 3 أضعاف.

```python
class Fenwick:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def add(self, index, value):
        index += 1
        while index <= self.n:
            self.tree[index] += value
            index += index & -index

    def prefix_sum(self, index):
        index += 1
        total = 0
        while index > 0:
            total += self.tree[index]
            index -= index & -index
        return total

    def range_sum(self, left, right):
        return self.prefix_sum(right) - self.prefix_sum(left - 1)
```

{{< warning title="غلطة شائعة: Segment Tree لكل مسألة" >}}
Segment Tree قوية، لكن مش دايماً الحل الأنسب. لو مفيش تعديلات، Prefix Sums أسرع وأبسط. ولو التعديلات بسيطة، Fenwick أدق وأقصر.

وقبل كل ده: لو المصفوفة صغيرة (1000 عنصر)، الحل المباشر بـ loop كفاية. Segment Tree بيضيف تعقيد مش لازم.

القاعدة: اثبت إنك محتاج O(log n) فعلاً قبل ما تكتب Segment Tree.
{{< /warning >}}

## كود

```python
class SegmentTree:
    def __init__(self, items):
        self.n = len(items)
        self.tree = [0] * (2 * self.n)
        self._build(items)

    def _build(self, items):
        for i in range(self.n):
            self.tree[self.n + i] = items[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def update(self, index, value):
        position = index + self.n
        self.tree[position] = value
        position //= 2
        while position >= 1:
            self.tree[position] = self.tree[2 * position] + self.tree[2 * position + 1]
            position //= 2

    def query(self, left, right):
        left += self.n
        right += self.n + 1
        total = 0
        while left < right:
            if left % 2 == 1:
                total += self.tree[left]
                left += 1
            if right % 2 == 1:
                right -= 1
                total += self.tree[right]
            left //= 2
            right //= 2
        return total


class SegmentTreeRecursive:
    def __init__(self, items):
        self.n = len(items)
        self.tree = [0] * (4 * self.n)
        self._build(1, 0, self.n - 1, items)

    def _build(self, node, start, end, items):
        if start == end:
            self.tree[node] = items[start]
            return
        mid = (start + end) // 2
        self._build(2 * node, start, mid, items)
        self._build(2 * node + 1, mid + 1, end, items)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def update(self, index, value):
        self._update(1, 0, self.n - 1, index, value)

    def _update(self, node, start, end, index, value):
        if start == end:
            self.tree[node] = value
            return
        mid = (start + end) // 2
        if index <= mid:
            self._update(2 * node, start, mid, index, value)
        else:
            self._update(2 * node + 1, mid + 1, end, index, value)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def query(self, left, right):
        return self._query(1, 0, self.n - 1, left, right)

    def _query(self, node, start, end, left, right):
        if right < start or end < left:
            return 0
        if left <= start and end <= right:
            return self.tree[node]
        mid = (start + end) // 2
        return (
            self._query(2 * node, start, mid, left, right)
            + self._query(2 * node + 1, mid + 1, end, left, right)
        )


data = [1, 3, 5, 7, 9, 11]
tree = SegmentTree(data)
print(tree.query(1, 4))
tree.update(1, 10)
print(tree.query(1, 4))
print(tree.query(0, 5))

rec = SegmentTreeRecursive(data)
print(rec.query(1, 4))
rec.update(1, 10)
print(rec.query(0, 5))
```

النسخة التكرارية (`SegmentTree`) بتستخدم مصفوفة بحجم `2n`، وبتشتغل بـ loops. النسخة العودية أوضح في الفهم، لكن أبطأ شوية بسبب النداءات.

النسخة التكرارية بتستخدم فهرس `left` و`right` بشكل ذكي: `right + 1` لأن النهاية حصرية. الحركة بـ `// 2` بتطلع للأب.

## التعقيد

| العملية | الوقت | المساحة |
|---|---|---|
| بناء | O(n) | O(2n) أو O(4n) |
| استعلام | O(log n) | - |
| تعديل | O(log n) | - |
| تعديل نطاق (Lazy) | O(log n) | O(n) |

## تمارين

**سهل:** نفّذ Segment Tree للمجموع على 8 عناصر، وجرب 3 استعلامات و2 تعديل.

**متوسط:** عدّله لـ Range Minimum Query (RMQ): بدل الجمع، استخدم min.

**تحدي:** نفّذ Lazy Propagation: تعديل نطاق كامل (زوّد قيمة على كل العناصر)، واستعلام المجموع.

## بنستخدمه فين في الشغل

- تحليل البيانات الزمنية (مجموع فترة مع تحديثات).
- ألعاب (نقاط، ترتيب).
- خرائط (استعلامات على خرايط).
- تحليل الشبكات.
- أنظمة التداول (أسعار لحظية).
- Query Optimizers في قواعد البيانات.
- Competitive Programming (مشاكل النطاقات).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Segment Tree بياخد 4n مساحة مش 2n؟ النسخة العودية بتستخدم فهارس مش متساوية في الشجرة مش كاملة، فممكن توصل لـ 4n. النسخة التكرارية بتستخدم 2n بالظبط، وبتشتغل بشكل مختلف. الاتنين صح، بس الأول أسهل في الشرح، والتاني أوفر.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Segment Tree بيحل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sg1" value="1"><span>البحث والترتيب</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sg1" value="2"><span>استعلامات نطاق مع تعديلات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sg1" value="3"><span>أقصر مسار</span></label>
</div>
<p class="quiz__explain">الاتنين O(log n).</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">بناء Segment Tree تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sg2" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sg2" value="2"><span>O(n log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sg2" value="3"><span>O(n²)</span></label>
</div>
<p class="quiz__explain">كل عقدة مرة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Fenwick Tree أفضل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sg3" value="1"><span>لو عايز Range Min</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sg3" value="2"><span>لو فيه Lazy Propagation</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sg3" value="3"><span>لو محتاج مجموع وتعديل بس</span></label>
</div>
<p class="quiz__explain">أخف وأقصر.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Lazy Propagation بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sg4" value="1"><span>بتسرّع البناء</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sg4" value="2"><span>بتأجّل تعديل النطاق لحد ما تحتاجه</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sg4" value="3"><span>بتحذف العقد الزايدة</span></label>
</div>
<p class="quiz__explain">تعديل نطاق O(log n).</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">لو مفيش تعديلات، الأنسب؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sg5" value="1"><span>Prefix Sums</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sg5" value="2"><span>Segment Tree</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sg5" value="3"><span>Fenwick Tree</span></label>
</div>
<p class="quiz__explain">أبسط وأسرع.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: محلل استعلامات" >}}
اعمل برنامج بيقارن طرق الاستعلام على بيانات متغيرة.

**معايير النجاح:**
- 10 آلاف عنصر، 1000 تعديل، 1000 استعلام.
- قياس: مصفوفة عادية، Prefix، Segment Tree.
- جدول بالوقت لكل طريقة.
- طباعة نسبة التحسن.

**تحدي إضافي:** ضيف Range Min Query، وشوف Prefix بيفشل (لأن min مالوش عكس).
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم Segment Tree بدل Prefix Sums؟

**الإجابة:** Prefix Sums أسرع (O(1)) لو البيانات ثابتة، لكن التعديل بيكلف O(n). Segment Tree بيديك استعلام وتعديل في O(log n)، فبتستخدمه لو التعديلات كتيرة ومع الاستعلامات.

اللي بيفرّقك: إنك تذكر إن Prefix بيدعم بس العمليات اللي ليها عكس (جمع، ضرب، XOR). لو عايز min أو max، Prefix مش هينفع، ومحتاج Segment Tree أو Sparse Table.
{{< /interview >}}

{{< summary >}}
- Segment Tree = شجرة نطاقات.
- بناء O(n)، استعلام وتعديل O(log n).
- Lazy Propagation لتعديل النطاقات.
- Fenwick بديل أخف للمجموع.
{{< /summary >}}

{{< again >}}
تخيل إنك بتدير مخزن، وفيه عربيات بتدخل وتخرج. لو حسبت كل حاجة من الأول كل مرة، هتتعب. الـ Segment Tree زي ما تحتفظ بعدد كل رف، ولما عربية تتنقل، بتحدّث الرف اللي فيه بس. مجموع أي مجموعة رفوف بتجيبه بجمع سريع.
{{< /again >}}

{{< grandma >}}
زي ما تحسب مصاريف الشهر. مش بترجع تجمع كل يوم لما حد يسأل. الأرقام متسجلة، ولو صرفت حاجة، بتحطها في خانتها. المجموع بيتحسب على طول من الأرقام اللي محفوظة.
{{< /grandma >}}
