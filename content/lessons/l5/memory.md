---
title: "الذاكرة"
level: "L5"
weight: 3
date: 2026-12-09
tags: ["systems"]
description: "الذاكرة مش مخزن واحد كبير. فيها هرم من الأسرع للأبطأ، والـ Kernel بتخلي برنامجك يشوف مساحة كاملة مش موجودة فعلاً."
---

{{< learn >}}
- تفهم هرم الذاكرة والفرق في السرعة.
- تفهم Virtual Memory وPage Table.
- تعرف يعني إيه Stack وHeap في البرنامج.
- تفهم Garbage Collection وMemory Leaks.
{{< /learn >}}

{{< prereq >}}
درس نظام التشغيل.
{{< /prereq >}}

## المشكلة

البرنامج بيستهلك ذاكرة أكتر بكتير من اللي متوقع، أو بيبطأ مع الوقت، أو بيكراش بـ `Out of Memory`. ومش عارف ليه.

فهم الذاكرة بيحل الأسئلة دي: فين البرنامج بيحجز، وإمتى بيفرج، وليه سرعة الوصول بتختلف.

## محاولتك الأولى

بتحاول تقيس كل حاجة بـ `time.time()`. تكتشف إن قراءة 1000 عنصر متتالي أسرع بكتير من قراءة 1000 عنصر متباعد، مع إنهم نفس العدد. مش فاهم ليه.

السبب: الـ Cache. العناصر المتتالية بتتجاب من الـ RAM في بلوك واحد، والـ CPU بيستخدمها من الـ Cache (أسرع ب100 مرة).

## التشبيه

تخيل مكتبة. الـ Cache هي الكتب اللي على مكتبك دلوقتي. الـ RAM هو الرفوف في الأوضة. الـ Disk هو المخزن في القبو.

لو الكتاب على مكتبك، بتاخده في ثانية. لو في الرف، دقيقة. لو في القبو، ساعة.

**فين التشبيه بيقف؟** المكتبة ثابتة. في الكمبيوتر، الكتب بتتنقل تلقائياً، والـ Hardware بيقرر إيه اللي يتحط في الـ Cache.

## الرسمة

```text
هرم الذاكرة (من الأسرع للأبطأ):

        CPU Registers     ~0.3 ns
       ┌─────────────┐
       │ L1 Cache    │    ~1 ns    32-64 KB
       ├─────────────┤
       │ L2 Cache    │    ~5 ns    256 KB - 1 MB
       ├─────────────┤
       │ L3 Cache    │    ~15 ns   4-32 MB
       ├─────────────┤
       │ RAM         │    ~100 ns  8-64 GB
       ├─────────────┤
       │ SSD         │    ~100 μs  256 GB - 4 TB
       ├─────────────┤
       │ HDD         │    ~10 ms   1-20 TB
       └─────────────┘

الفرق بين الـ L1 والـ RAM = 100 ضعف
الفرق بين الـ RAM والـ Disk = 1000 ضعف
```

## التتبع بالإيد

**ذاكرة البرنامج:**

```text
عناوين عالية
+------------------+
|     Stack        | ← متغيرات محلية، نداءات دالة
|     ↓            |   (بينمو لتحت)
+------------------+
|                  |
|     ↑            |
|     Heap         | ← malloc / new
+------------------+
|     BSS          | ← متغيرات عامة غير مهيأة
+------------------+
|     Data         | ← متغيرات عامة مهيأة
+------------------+
|     Text/Code    | ← الكود نفسه (للقراءة بس)
+------------------+
عناوين منخفضة
```

**Stack vs Heap:**

| الخاصية | Stack | Heap |
|---|---|---|
| الحجم | صغير (8 MB تقريباً) | كبير (كل الـ RAM) |
| السرعة | سريع جداً | أبطأ (بحث عن مكان) |
| الإدارة | تلقائي | يدوي (أو GC) |
| النطاق | محدود | كامل |
| الخطأ | Stack Overflow | Memory Leak |

**Virtual Memory:** كل عملية بتشوف مساحة عناوين كاملة (مثلاً 64-bit = 16 إكسابايت). المساحة دي مش كلها في الـ RAM. الـ Kernel بتقسّمها لصفحات (4 KB عادةً)، وبتخزن الـ Page Table اللي بتحوّل العنوان الافتراضي للحقيقي.

```text
عنوان افتراضي: 0x00007FFF1234
              ↓
       Page Table Lookup
              ↓
عنوان حقيقي: 0x1A2B3C4000

لو الصفحة مش في RAM (Page Fault):
  - الـ Kernel بتقراها من الـ Disk
  - بتحدّث الـ Page Table
  - العملية بتكمل (كأن مفيش حاجة حصلت)
```

**الـ Swap:** لما الـ RAM تمتلي، الـ Kernel بتنقل صفحات مش مستخدمة للـ Disk. ده اسمه Paging / Swapping. لو ده حصل كتير، الجهاز بيبطأ جداً (Thrashing).

## المعنى العلمي

**هرم الذاكرة** مبني على مبدأين:
1. **Locality of Reference:** البرامج بتستخدم نفس العناصر أو القريبة منها بشكل متكرر.
2. **السرعة بتكلّف:** كل ما الذاكرة أقرب للـ CPU، غلى تمنها وحجمها صغير.

**أنواع Locality:**
- **Temporal:** نفس العنوان بيتزار في وقت قصير (زي متغير في حلقة).
- **Spatial:** عناوين متجاورة بتتزار مع بعض (زي مصفوفة).

عشان كده المصفوفات بتتخزن متتالية، واللف عليها أسرع من Linked List (اللي عقدها متباعدة).

**Garbage Collection:** لغات زي Python وJava وGo بتدير الذاكرة تلقائياً. بيشتغلوا بالـ Reference Counting (Python) أو Mark-and-Sweep (Java، Go).

**Memory Leak في لغات الـ GC:** رغم إن فيه GC، ممكن يحصل leak لو احتفظت بمرجع لشيء مش محتاجه (زي إضافة في list ومبتشيلهاش). الـ GC بيفكر إنه لسه مستخدم.

**Allocator:** malloc/new بتحجز من الـ Heap. كل حجز بياخد وقت، وكل free بيفرج. الحجز المتكرر بيعمل Fragmentation، وده بيبطأ الذاكرة مع الوقت.

{{< warning title="غلطة شائعة: الذاكرة كلها متساوية" >}}
لو الكود بيلف على مصفوفة بشكل صفوف صفوف (Row-major) بدل أعمدة أعمدة، السرعة ممكن تختلف 10 أضعاف، مع إن نفس العملية.

السبب: الـ Cache بيجيب بلوك متتالي. لما تمشي على الصف، كل العناصر جنب بعض. لما تمشي على الأعمدة، كل عنصر في بلوك مختلف.

القاعدة: في مصفوفة 2D، لف على الصفوف (المستوى الأخير) في الحلقة الداخلية. أي كود بيلمس ذاكرة متتالية أسرع بكتير.
{{< /warning >}}

## كود

```python
import sys
import tracemalloc


def memory_info():
    value = 42
    text = "مرحبا"
    items = [1, 2, 3, 4, 5]
    print("int:", sys.getsizeof(value))
    print("str:", sys.getsizeof(text))
    print("list:", sys.getsizeof(items))
    print("list refs:", sys.getsizeof(items) - sum(sys.getsizeof(item) for item in items))


def track_allocations():
    tracemalloc.start()
    data = [str(index) * 100 for index in range(10000)]
    current, peak = tracemalloc.get_traced_memory()
    print("الحالي:", current // 1024, "KB")
    print("الأقصى:", peak // 1024, "KB")
    del data
    tracemalloc.stop()


def cache_benchmark():
    import time

    size = 1000
    matrix = [[row * size + col for col in range(size)] for row in range(size)]

    start = time.perf_counter()
    total = 0
    for row in range(size):
        for col in range(size):
            total += matrix[row][col]
    row_time = time.perf_counter() - start

    start = time.perf_counter()
    total = 0
    for col in range(size):
        for row in range(size):
            total += matrix[row][col]
    col_time = time.perf_counter() - start

    print("صفوف:", round(row_time, 4))
    print("أعمدة:", round(col_time, 4))
    print("النسبة:", round(col_time / row_time, 2))


def memory_leak_demo():
    cache = {}
    for index in range(100000):
        cache[index] = index
    print("عدد المدخلات:", len(cache))


memory_info()
track_allocations()
cache_benchmark()
memory_leak_demo()
```

`sys.getsizeof` بتدي حجم الكائن بس، مش الأشياء اللي بيشاور عليها. عشان كده الـ list بتبان صغيرة، لكنها بتحتوي مراجع لعناصر.

`cache_benchmark` بيوضح الـ Cache Locality بشكل عملي. على بايثون، الفرق مش ضخم لأن كل عنصر كائن منفصل، لكن على C/Rust الفرق بيبان بوضوح.

## التعقيد

| العملية | الزمن |
|---|---|
| L1 Cache Hit | ~1 ns |
| RAM Access | ~100 ns |
| SSD Read (4KB) | ~100 μs |
| HDD Read | ~10 ms |
| Allocation (malloc) | ~50-100 ns |
| Context Switch | ~1-10 μs |

## تمارين

**سهل:** قيس حجم list فيها 1000 عنصر، وحجمها بعد `del` للعناصر.

**متوسط:** نفّذ `cache_benchmark` على مصفوفة 5000×5000، وقارن.

**تحدي:** استخدم `tracemalloc`، ولاقي أكبر مصدر للذاكرة في برنامج مكتوب (زي قارئ ملفات كبيرة).

## بنستخدمه فين في الشغل

- تحسين أداء الكود (Cache-friendly data structures).
- تشخيص Memory Leaks في السيرفرات.
- اختيار هياكل البيانات (Array vs Linked List).
- ضبط `-Xmx` في Java أو `max-old-space-size` في Node.
- تصميم الأنظمة المدمجة (ذاكرة محدودة).
- فهم Out of Memory في Docker (حدود الذاكرة).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Linked List على الورق O(1) للإضافة، لكن عملياً أبطأ من Array في اللف؟ لأن كل عقدة في مكان مختلف، والـ CPU بيقف يستنى من الـ RAM (Cache Miss). المصفوفة عناصرها جنب بعض، فالـ CPU بيلاقيها في الـ Cache. ده مثال إن Big O مش بتحكي القصة كلها، والـ Constant Factor (Hardware) بيفرق.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">أسرع ذاكرة في الهرم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mem1" value="1"><span>RAM</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mem1" value="2"><span>Registers وL1 Cache</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mem1" value="3"><span>SSD</span></label>
</div>
<p class="quiz__explain">قريبة من الـ CPU.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Virtual Memory بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mem2" value="1"><span>كل عملية بتشوف مساحة كاملة، والـ Kernel بتحوّل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mem2" value="2"><span>بتزوّد الـ RAM الفيزيائي</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mem2" value="3"><span>بتحذف الملفات</span></label>
</div>
<p class="quiz__explain">عزل + مساحة أكبر.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Stack Overflow بيحصل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mem3" value="1"><span>لما الـ Heap يمتلي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mem3" value="2"><span>لما الـ RAM يخلص</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mem3" value="3"><span>لما الـ Stack يكبر بزيادة (recursion عميق)</span></label>
</div>
<p class="quiz__explain">حد الـ Stack صغير.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Cache Locality بتحسن إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mem4" value="1"><span>المساحة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mem4" value="2"><span>سرعة الوصول للذاكرة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mem4" value="3"><span>الأمان</span></label>
</div>
<p class="quiz__explain">الوصول المتتالي أسرع.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Memory Leak في لغة فيها GC؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mem5" value="1"><span>ممكن، لو احتفظت بمرجع مش محتاجه</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mem5" value="2"><span>مستحيل</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mem5" value="3"><span>دايماً بيحصل</span></label>
</div>
<p class="quiz__explain">الـ GC بيفكر إنه مستخدم.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مختبر الذاكرة" >}}
اعمل برنامج بيوضح سلوك الذاكرة على جهازك.

**معايير النجاح:**
- جدول بأحجام كائنات بايثون الشائعة.
- قياس ذروة الاستهلاك بـ `tracemalloc` لعمليات مختلفة.
- مقارنة Array وLinked List في سرعة اللف.
- كشف مصدر زيادة ذاكرة في قراءة ملف كبير.

**تحدي إضافي:** شغّل نفس القياس بـ `array` module بدل `list`، وقارن المساحة.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين Stack وHeap؟

**الإجابة:** Stack للحاجات المؤقتة (متغيرات محلية، نداءات)، سريع وتلقائي. Heap للحاجات اللي بتعيش أطول (كائنات ديناميكية)، أبطأ ومحتاج إدارة. الـ Stack صغير (بضعة ميغا)، الـ Heap كبير (كل الـ RAM).

اللي بيفرّقك: إنك تذكر إن الـ Stack Overflow بيحصل من recursion عميق، وإن الـ Heap Fragmentation بيبطأ البرامج مع الوقت. والاتنين ممكن يبقوا crash.
{{< /interview >}}

{{< summary >}}
- هرم الذاكرة: Registers < Cache < RAM < Disk.
- Virtual Memory بيعزل العمليات ويوسّع المساحة.
- Stack صغير وسريع، Heap كبير ومرن.
- Cache Locality بتفرق 10 أضعاف في الأداء.
{{< /summary >}}

{{< again >}}
تخيل إنك بتشتغل في مطبخ. الـ Cache هو الترابيزة اللي جنبك. الـ RAM هو الرفوف. الـ Disk هو المخزن. كل ما تبعد، بتاخد وقت أكتر تجيب المقادير. عشان كده الشغل مرتب، بتجيب كل اللي محتاجه على الترابيزة الأول.
{{< /again >}}

{{< grandma >}}
زي ما تحط حاجاتك في الأوضة اللي إنت فيها. لو كل حاجة في مكان بعيد، هتلف كتير. لو قريبة، بتخلص بسرعة. الذاكرة كده: القريب سريع، والبعيد بطيء.
{{< /grandma >}}
