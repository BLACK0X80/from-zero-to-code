---
title: "تختار أنهي هيكل؟"
level: "L3"
weight: 10
date: 2026-12-09
tags: ["data-structures"]
description: "مفيش هيكل بيانات أفضل. فيه هيكل مناسب لسؤال معين. الدرس ده بيديك جدول قرار عملي."
reviewed: false
---

{{< learn >}}
- تحوّل من وصف المشكلة لقرار هيكل البيانات.
- تعرف الأسئلة الأربعة اللي بتحدد القرار.
- تقارن بين الهياكل في جدول واحد.
- تعرف إمتى الحل البسيط أفضل من الهيكل المعقد.
{{< /learn >}}

{{< prereq >}}
كل دروس L3 قبل كده.
{{< /prereq >}}

## المشكلة

عندك مشكلة، ومحتار تختار هيكل. بتختار اللي تعرفه، وبعد شهر بتكتشف إن الأداء وحش.

المشكلة مش إنك مش عارف الهياكل. المشكلة إنك مش عارف تسأل نفسك الأسئلة الصح قبل ما تبدأ.

## محاولتك الأولى

بتختار `list` دايماً، أو `dict` دايماً. الشغال، بس مش الأمثل. وبعد ما البيانات تكبر، بتضطر تعيد كتابة الحل.

## التشبيه

زي ما تختار عربية. مش فيه عربية الأفضل، فيه عربية مناسبة لطريقك.

لو بتسافر مسافات بعيدة مع عيلة، محتاج عربية كبيرة. لو بتتحرك في زحمة كل يوم، محتاج عربية صغيرة. لو بتنقل شغل، محتاج نقل.

**فين التشبيه بيقف؟** العربية بتشتريها مرة. هيكل البيانات ممكن تغيّره في أي وقت، بس بيكلف إعادة كتابة.

## الرسمة

```text
                  أسئلة القرار
                        |
        ┌───────────────┼───────────────┐
        |               |               |
   إيه اللي بتعمله   إيه الترتيب      كام عنصر؟
     أكتر؟           المطلوب؟
        |               |               |
   بحث/إضافة       لا/مرتب          100/مليون
        |               |               |
   Hash / BST      Hash / BST        Array / Tree
```

## التتبع بالإيد

**الأسئلة الأربعة:**

1. **إيه العملية الأكتر تكراراً؟** بحث، إضافة، حذف، أو وصول بالترتيب؟
2. **إيه نوع الاستعلام؟** مساواة، نطاق، أو أولوية؟
3. **كام عنصر؟** 100، 10 آلاف، أو 10 ملايين؟
4. **إيه اللي مهم: الوقت ولا الذاكرة؟**

**جدول القرار:**

| لو محتاج | استخدم | لأنه |
|---|---|---|
| وصول بفهرس | مصفوفة | O(1) |
| إضافة/حذف في الطرف | Stack / Queue | O(1) |
| بحث سريع بالمساواة | Hash Table | O(1) متوسط |
| بحث + ترتيب + نطاق | BST متوازن | O(log n) |
| أعلى/أقل أولوية | Heap | O(log n) |
| بحث + إدخال نصوص (Prefix) | Trie | O(طول النص) |
| أقصر مسار | Graph + List | O((n+m) log n) |
| استعلامات نطاق متكررة | Segment Tree / Fenwick | O(log n) |
| علاقات بين كيانات | Graph | حسب الخوارزمية |

**مثال تطبيقي: نظام حجز تذاكر.**

المطلوب:

- مستخدم بيدخل رقم التذكرة، والنظام بيطلع بياناتها.
- عايز يعرف التذاكر المتاحة في مدى سعري.
- فيه 100 ألف تذكرة.

القرار:

- بالرقم: Hash Table، O(1).
- بالمدى السعري: BST أو شجرة مرتبة على السعر.
- الحل: Hash + شجرة، أو تقبل O(log n) للاتنين لو الترتيب أهم.

**مثال: كاش بسيط (LRU).**

المطلوب:

- بحث O(1).
- إزالة أقدم عنصر مستخدم.

القرار: Hash Table + Linked List. الـ Hash للبحث، والـ List لترتيب الاستخدام.

## المعنى العلمي

اختيار هيكل البيانات هو قرار **هندسي** قبل ما يكون قرار كود. بتحدد:

- تعقيد العمليات.
- مساحة الذاكرة.
- ترتيب البيانات.
- قابلية التوسع.

في أغلب الأنظمة الحقيقية، بتستخدم **أكتر من هيكل** مع بعض. قاعدة البيانات فيها B-Tree + Hash + List + Stack (للمعاملات). الـ Cache فيه Hash + List. الـ Compiler فيه Stack + Hash + Tree.

**مبدأ بسيط:** ابدأ بأبسط هيكل ينفع، وقيس. لو الأداء مش كفاية، غيّره. متبدأش بالمعقد من غير سبب.

{{< warning title="غلطة شائعة: هندسة مسبقة" >}}
مبتدي يقرا عن Segment Tree، فيستخدمه في مشكلة عندها 100 عنصر. النتيجة: كود معقد، وباجات، وأداء مش أحسن.

القاعدة: 100 عنصر بيلفوا في 0.0001 ثانية. مش محتاج شجرة.

ابدأ بـ `list` أو `dict`. لو البيانات كبرت، وقتها فكر. ده مش كسل، ده هندسة.
{{< /warning >}}

## كود

```python
from collections import deque
import heapq


def choose_structure(needs):
    if needs.get("index_access"):
        return "مصفوفة"
    if needs.get("equality_lookup"):
        return "Hash Table"
    if needs.get("range_query"):
        return "BST متوازن"
    if needs.get("priority"):
        return "Heap"
    if needs.get("fifo"):
        return "Queue"
    if needs.get("lifo"):
        return "Stack"
    return "مصفوفة (الافتراضي)"


def lru_cache_demo(capacity):
    order = deque()
    store = {}

    def get(key):
        if key not in store:
            return None
        order.remove(key)
        order.append(key)
        return store[key]

    def put(key, value):
        if key in store:
            order.remove(key)
        elif len(store) >= capacity:
            oldest = order.popleft()
            del store[oldest]
        store[key] = value
        order.append(key)

    return get, put


get, put = lru_cache_demo(2)
put("a", 1)
put("b", 2)
print(get("a"))
put("c", 3)
print(get("b"))
print(get("a"))


def top_k_stream(values, k):
    heap = []
    for value in values:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return sorted(heap, reverse=True)


print(top_k_stream([5, 1, 9, 3, 7, 2, 8], 3))
```

`lru_cache_demo` بيجمع Hash Table وQueue. `order.remove` هي O(n) هنا، وفي الإنتاج بنستخدم Linked List مع مؤشرات عشان تبقى O(1).

## التعقيد

الجدول الكامل:

| الهيكل | وصول | بحث | إضافة | حذف | مرتب |
|---|---|---|---|---|---|
| مصفوفة | O(1) | O(n) | O(n) | O(n) | لا |
| Linked List | O(n) | O(n) | O(1) | O(1)* | لا |
| Stack | O(1) top | O(n) | O(1) | O(1) | لا |
| Queue | O(1) front | O(n) | O(1) | O(1) | لا |
| Hash Table | - | O(1) | O(1) | O(1) | لا |
| BST متوازن | - | O(log n) | O(log n) | O(log n) | نعم |
| Heap | O(1) top | O(n) | O(log n) | O(log n) | جزئي |

`*` الحذف O(1) لو عندك مؤشر للعقدة اللي قبلها.

## تمارين

**سهل:** عندك قائمة 1000 رقم، وعايز تعرف إذا فيه تكرار. إيه الهيكل؟

**متوسط:** عندك نظام بيستقبل 10 آلاف طلب في الثانية، وعايز تعرف أعلى 10 أسعار. إيه الهيكل؟

**تحدي:** صمّم هيكل لمحرر نصوص فيه: كتابة، تراجع، بحث عن كلمة، وإحصاء تكرار. حدد كل هيكل لكل وظيفة.

{{< solution >}}

**سهل:** الهيكل الصح هو `set` (أو `dict`)، لأن التحقق من وجود عنصر فيه `O(1)` بدل `O(n)`.

```python
import random
import time

random.seed(0)
numbers = list(range(1000))

start = time.perf_counter()
has_duplicate = len(set(numbers)) != len(numbers)
set_time = time.perf_counter() - start

start = time.perf_counter()
ordered = sorted(numbers)
sort_time = time.perf_counter() - start
has_duplicate_sorted = any(ordered[i] == ordered[i + 1] for i in range(len(ordered) - 1))

start = time.perf_counter()
naive = any(numbers[i] in numbers[:i] for i in range(len(numbers)))
naive_time = time.perf_counter() - start

print(round(set_time, 6), has_duplicate)
print(round(sort_time, 6), has_duplicate_sorted)
print(round(naive_time, 6), naive)
```

الناتج عندي:
```text
3.2e-05 False
8.5e-05 False
0.005376 False
```

الـ `set` أسرع بمرتين ونص من الترتيب، وحوالي **168 مرة** أسرع من الطريقة الساذجة. السبب إن `set` بتبني جدول تجزئة في `O(n)`، والترتيب `O(n log n)`، والساذجة `O(n²)`.

الطريقة الساذجة `numbers[i] in numbers[:i]` بتعمل نسخة من القائمة في كل خطوة، وده بيخليها أغلى من `O(n²)` كمان.

**متوسط:** أعلى 10 أسعار من 10 آلاف طلب في الثانية. الهيكل الصح هو **Min-Heap بحجم 10**.

```python
import heapq
import random

random.seed(0)
prices = [random.randint(1, 1000) for _ in range(10000)]

top = []
for price in prices:
    heapq.heappush(top, price)
    if len(top) > 10:
        heapq.heappop(top)

print(len(top))
print(sorted(top))
```

الناتج `10` وقائمة أعلى 10 بترتيب تصاعدي.

المنطق: الـ heap بيحتفظ بأصغر عنصر في القمة. لما بيزيد عن 10، بنشيل الأصغر، فالـ 10 الباقيين هما الأعلى. كل عنصر بيكلف `O(log 10)` يعني `O(1)` عملياً، فالإجمالي `O(n)`.

المقارنة بـ `heapq.nlargest(10, prices)`:

```python
import time

start = time.perf_counter()
direct = heapq.nlargest(10, prices)
nlargest_time = time.perf_counter() - start

start = time.perf_counter()
sorted_all = sorted(prices)[-10:]
sort_time = time.perf_counter() - start

print(round(nlargest_time, 6), round(sort_time, 6))
print(round(sort_time / nlargest_time, 2))
```

قست الاتنين 50 مرة وأخدت المتوسط: `0.000232` لـ `nlargest` و`0.001386` للترتيب الكامل، يعني الترتيب أبطأ حوالي **6 مرات**.

ليه Min-Heap مش Max-Heap؟ لأنك عايز تشيل **الأصغر** من الـ 10. لو استخدمت Max-Heap، هتشيل الأكبر وده عكس المطلوب.

الفايدة الحقيقية في نظام حقيقي: البيانات **بتيجي مستمرة** (streaming) مش دفعة واحدة. الـ heap بيشتغل على بيانات لا نهائية، والـ `sorted` محتاج كل البيانات في الذاكرة الأول.

**تحدي:** محرر نصوص فيه أربع وظائف. كل وظيفة ليها هيكل مختلف:

**1. الكتابة (insert):** القائمة أو `list` العادية. الإضافة في الآخر `O(1)` amortized.

**2. التراجع (undo):** **Stack**. كل تعديل بيتحط في الـ stack، والتراجع بيسحب آخر واحد. `O(1)`.

**3. البحث عن كلمة:** لو النص كبير ومحتاج بحث سريع متكرر، **Hash Set** للكلمات (بعد التقسيم) بيدي `O(1)` للكلمة الواحدة، أو **Trie** لو عايز بحث بالبادئة (autocomplete).

**4. إحصاء التكرار:** **Hash Map** (`dict`) من الكلمة للعدد. `O(1)` للتحديث.

```python
from collections import Counter

class TextEditor:
    def __init__(self):
        self.text = []
        self.history = []
        self.words = Counter()

    def write(self, word):
        self.history.append(len(self.text))
        self.text.append(word)
        self.words[word] += 1

    def undo(self):
        if not self.history:
            return None
        position = self.history.pop()
        removed = self.text.pop(position)
        self.words[removed] -= 1
        if self.words[removed] == 0:
            del self.words[removed]
        return removed

    def search(self, word):
        return self.words.get(word, 0) > 0

    def count(self, word):
        return self.words.get(word, 0)


editor = TextEditor()
for item in ["hello", "world", "hello"]:
    editor.write(item)

print(editor.text)
print(editor.count("hello"))
print(editor.search("world"))
print(editor.undo())
print(editor.text)
print(editor.count("hello"))
```

الناتج:
```text
['hello', 'world', 'hello']
2
True
hello
['hello', 'world']
1
```

بعد التراجع، `hello` رجع مرة واحدة بس، والـ `Counter` اتحدّث صح.

نقطة مهمة: التراجع هنا بيمسح **آخر** كلمة، مش بيمسح الكلمة اللي المستخدم بيعتها. ده تبسيط للتوضيح، المحرر الحقيقي بيسجل كل عملية (كتابة/حذف) بحالتها، وبيسترجع الحالة السابقة، مش بس الكلمة.

ولو الأوامر دي بتتنفذ كتير جداً على نص ضخم، القائمة بتفشل لأن الإضافة في النص مش في الآخر بتبقى `O(n)`. الحل الحقيقي **Rope** أو **Gap Buffer**، وده اللي بيستخدمه VS Code.

{{< /solution >}}

## بنستخدمه فين في الشغل

- مقابلات العمل: كل سؤال تصميم بيبدأ باختيار الهيكل.
- تصميم الـ APIs: كاش، فهارس، طوابير.
- قواعد البيانات: فهارس B-Tree.
- أنظمة التشغيل: طوابير وجداول.
- الأنظمة الموزعة: Message Queues وConsistent Hashing.

{{< bit state="thinking" >}}
حاجة بتفرّقك في الانترفيو: لما تسألك «إيه أفضل هيكل؟»، متجاوبش بهيكل. اسأل الأول: «كام عنصر؟ إيه العمليات؟ إيه الأولويات؟». السؤال بيوضّح إنك بتفكر هندسياً، مش بتحفظ.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">محتاج بحث سريع بالمساواة بس، إيه الهيكل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cd1" value="1"><span>Heap</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cd1" value="2"><span>Hash Table</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cd1" value="3"><span>Stack</span></label>
</div>
<p class="quiz__explain">O(1) متوسط.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">محتاج أعلى أولوية دايماً، إيه الهيكل؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cd2" value="1"><span>Queue</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cd2" value="2"><span>Stack</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cd2" value="3"><span>Heap</span></label>
</div>
<p class="quiz__explain">Priority Queue.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">محتاج بحث وترتيب ونطاقات مع بعض؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cd3" value="1"><span>BST متوازن</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cd3" value="2"><span>Hash Table</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cd3" value="3"><span>مصفوفة</span></label>
</div>
<p class="quiz__explain">الترتيب مبني في الشجرة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">LRU Cache بتحتاج إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cd4" value="1"><span>Stack بس</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cd4" value="2"><span>Hash Table + Linked List</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cd4" value="3"><span>BST بس</span></label>
</div>
<p class="quiz__explain">بحث سريع + ترتيب استخدام.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">إمتى تستخدم حل بسيط بدل هيكل معقد؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cd5" value="1"><span>أبداً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cd5" value="2"><span>لما تكون بتتعلم بس</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cd5" value="3"><span>لما البيانات صغيرة والأداء كفاية</span></label>
</div>
<p class="quiz__explain">متبدأش بالمعقد من غير سبب.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: قرار التصميم" >}}
اعمل دليل قرار (Decision Guide) لهياكل البيانات، وطبّقه على 5 مشاكل.

**معايير النجاح:**
- جدول القرار مكتوب مع كل هيكل واستخدامه.
- 5 مشاكل واقعية، ولكل واحدة: الهيكل المختار، وليه، والبديل اللي رفضته.
- كل مشكلة فيها كود صغير بيشتغل.
- قسم «إمتى تغيّر القرار» لكل مشكلة.

**تحدي إضافي:** خد مشكلة واحدة، وحلها بثلاث هياكل مختلفة، وقيس الأداء على 100 ألف عنصر.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تقرر هيكل البيانات في مشكلة جديدة؟

**الإجابة:** بأسأل عن العمليات الأكتر تكراراً، ونوع الاستعلام، وحجم البيانات، وهل الوقت أهم من الذاكرة. بعدها أختار أبسط هيكل يحقق التعقيد المطلوب، وأقيس.

اللي بيفرّقك: إنك تذكر إن القرار ممكن يتغيّر لو البيانات كبرت، وإن الحل بيتطور مش بيتكتب مرة واحدة.
{{< /interview >}}

{{< summary >}}
- مفيش هيكل أفضل، فيه هيكل مناسب.
- أربع أسئلة: العملية، الاستعلام، الحجم، الوقت/الذاكرة.
- الأنظمة الحقيقية بتجمع هياكل.
- ابدأ بسيط وقيس، وبعدها حسّن.
{{< /summary >}}

{{< again >}}
تخيل إنك بتجهز شنطة سفر. مش بتاخد كل حاجة، بتاخد اللي تحتاجه في الرحلة. لو رايح بحر، بتاخد حاجة، ولو رايح جبل، بتاخد حاجة تانية. هيكل البيانات كده: بتختار اللي يناسب المشكلة، مش اللي عاجبك.
{{< /again >}}

{{< grandma >}}
زي ما تختار أدوات المطبخ. لو بتقطع خضار، السكينة. لو بتخفق، المضرب. مش فيه أداة واحدة لكل حاجة، وفيه أدوات بتشتغل في كذا حاجة، بس واحدة بس هي الأنسب.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
- [Algorithms — Princeton](https://algs4.cs.princeton.edu/) — الخوارزميات والـ Graph
