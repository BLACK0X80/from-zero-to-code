---
title: "تختار أنهي هيكل؟"
level: "L3"
weight: 10
date: 2026-12-09
tags: ["data-structures"]
description: "مفيش هيكل بيانات أفضل. فيه هيكل مناسب لسؤال معين. الدرس ده بيديك جدول قرار عملي."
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
