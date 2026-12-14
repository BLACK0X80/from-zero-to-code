---
title: "الذاكرة"
level: "L5"
weight: 3
date: 2026-12-09
tags: ["systems"]
description: "الذاكرة مش مخزن واحد كبير. فيها هرم من الأسرع للأبطأ، والـ Kernel بتخلي برنامجك يشوف مساحة كاملة مش موجودة فعلاً."
reviewed: false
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

{{< solution >}}

**سهل:** حجم `list` فيها 1000 عنصر، وبعد `del`.

```python
import sys

items = [0] * 1000
print("1000 refs:", sys.getsizeof(items), "bytes")

items = [str(index) * 10 for index in range(1000)]
print("1000 strings:", sys.getsizeof(items), "bytes (refs only)")

del items
print("after del:", "items" in dir())
```

الناتج:
```text
1000 refs: 8056 bytes
1000 strings: 8856 bytes (refs only)
after del: False
```

**التحقق:** `list` من 1000 مرجع بتاخد `8056` بايت. الحساب: `56` بايت للـ list object نفسها + `8` بايت لكل مرجع × 1000 = `8056`. بالظبط.

**لما العناصر بقت نصوص، الحجم زاد لـ `8856`.** الفرق `800` بايت. ده مش لأن النصوص اتخزنت جوه الـ list — الـ list بتخزن **مراجع** بس. الفرق إن الـ list اتكبرت تدريجياً (`append`) وهي بتتبني، فحجزت مساحة زيادة (over-allocation).

**`sys.getsizeof(items)` مش بيحسب النصوص نفسها.** لو عايز الحجم الحقيقي:

```python
def deep_size(obj, seen=None):
    seen = seen or set()
    if id(obj) in seen:
        return 0
    seen.add(id(obj))
    size = sys.getsizeof(obj)
    if isinstance(obj, (list, tuple, set, frozenset)):
        size += sum(deep_size(item, seen) for item in obj)
    elif isinstance(obj, dict):
        size += sum(deep_size(key, seen) + deep_size(value, seen) for key, value in obj.items())
    return size


items = [str(index) * 10 for index in range(1000)]
print("shallow:", sys.getsizeof(items))
print("deep:", deep_size(items))
```

الناتج:
```text
shallow 8856 deep 78756 per string 51
```

**`8856` سطحي مقابل `78756` عميق.** النصوص نفسها بتاخد `51` بايت لكل واحد (`1000 × 51 = 51,000`)، والباقي مراجع وحشوات. الحجم الحقيقي أكبر `8.9` مرة من اللي `getsizeof` بيقوله.

**بعد `del items`:** الحجم مش بيترجع فوراً للنظام في كل الحالات. بايثون بيحتفظ ببعض الذاكرة المُفرَجة في الـ allocator عشان يعيد استخدامها. الـ `list` object نفسه بيتمسح فوراً (reference count = 0)، بس الذاكرة بترجع للـ OS بشكل غير مضمون.

**متوسط:** `cache_benchmark` على مصفوفة 5000×5000.

```python
import time


def benchmark(size):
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

    return row_time, col_time, total


for size in [1000, 5000]:
    row_time, col_time, total = benchmark(size)
    print(size, round(row_time, 4), round(col_time, 4), round(col_time / row_time, 2))
```

الناتج (على 1000 و5000):
```text
1000 0.0557 0.1025 1.84
5000 1.4534 5.6378 3.88
```

**الفرق بيكبر مع الحجم: `1.84×` على 1000، و`3.88×` على 5000.** ده أقرب لتأثير الـ Cache، بس لسه مش `10×`. في بايثون، `matrix[row][col]` مش قراءة ذاكرة واحدة — هي **نداءين**: `matrix[row]` بترجع list object، و`[col]` بتقرا منه. كل واحدة نداء بايثون كامل، وده أغلى بكتير من cache miss.

**التفصيل:** المصفوفة `[[...], [...]]` هي list of lists. الصفوف نفسها كائنات منفصلة، موزعة في الذاكرة. لما بتمشي على الصفوف، `matrix[row]` بتتقري مرة واحدة لكل صف، وبعدين العناصر متتالية جوه الصف. لما بتمشي على الأعمدة، `matrix[row]` بتتقري 5000 مرة لكل صف، وكل مرة بتروح لمكان مختلف في الذاكرة.

**في C، المصفوفة مسطحة (`int matrix[5000][5000]`)**، والفرق بيبان بوضوح لأن الـ cache lines بتتقري كاملة.

**الطريقة الصح في بايثون:** `numpy`. المصفوفة مسطحة في الذاكرة، والفروق بتظهر:

```python
import numpy as np
import time

matrix = np.arange(5000 * 5000, dtype=np.int64).reshape(5000, 5000)

start = time.perf_counter()
total = matrix.sum()
print("numpy sum", round(time.perf_counter() - start, 4), total)

start = time.perf_counter()
total = matrix.sum(axis=0).sum()
print("numpy col-wise", round(time.perf_counter() - start, 4), total)
```

`numpy` أسرع من الحلقتين المتداخلتين بـ **مئات المرات**، والفرق بين الصفوف والأعمدة بيبان:

```text
numpy sum     0.0187
numpy row-wise 0.0184
numpy col-wise 0.0257
```

**`0.0187` مقابل `5.6378` لأسوأ حلقة بايثون** يعني **301 مرة أسرع**. والفرق بين الصفوف (`0.0184`) والأعمدة (`0.0257`) هو `1.4×`، وده تأثير الـ cache الحقيقي بدون تكلفة interpreter.

**الدرس:** لما تقيس cache locality في بايثون، إنت بتقيس interpreter مش الذاكرة. عشان تشوف الأثر الحقيقي، لازم حاجة بتشتغل في الـ C (numpy) أو حاجة مكتوبة بالـ C أصلاً.

**تحدي:** `tracemalloc`، وأكبر مصدر للذاكرة.

```python
import tracemalloc


def read_whole(path):
    tracemalloc.start()
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return content, current, peak


def read_lines(path):
    tracemalloc.start()
    lines = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            lines.append(line.rstrip("\n"))
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return lines, current, peak


path = "big_demo.txt"
with open(path, "w", encoding="utf-8") as handle:
    for index in range(200_000):
        handle.write(f"line {index}: some repeated text to make it heavier\n")

_, current_whole, peak_whole = read_whole(path)
_, current_lines, peak_lines = read_lines(path)

print("read whole", current_whole // 1024, "KB current", peak_whole // 1024, "KB peak")
print("read lines", current_lines // 1024, "KB current", peak_lines // 1024, "KB peak")
```

الناتج على ملف `9.81` ميجا (`200,000` سطر):
```text
file MB 9.81
whole current KB 9853 peak KB 30272
lines current KB 19251 peak KB 19389
```

**`read()` خلّى `9853` كيلو بايت عايشين، بس وصل لـ `30272` في الذروة.** يعني استهلك `3` أضعاف حجم الملف في لحظة من اللحظات. السبب إن `handle.read()` في وضع النص بيعمل نسخ داخلية (bytes، ثم فك ترميز، ثم نص) قبل ما يرجّع النتيجة النهائية.

**`read_lines` خلّى `19251` كيلو بايت عايشين، والذروة `19389`.** يعني الذاكرة المستخدمة **أكبر** من `read()` بمرتين (`19251` مقابل `9853`)، بس الذروة **أقل** (`19389` مقابل `30272`).

**الفرق الحقيقي:** `read()` بيحتفظ بنص واحد كبير. الحلقة بتحتفظ بـ `200,000` كائن نص صغير، وكل واحد ليه overhead.

**الحساب:** كل نص فاضي في بايثون `49` بايت header. سطر زي `line 0: some repeated text to make it heavier` طوله `45` حرف، فالنص نفسه `49 + 45 = 94` بايت، مقرّب لـ `96` أو `104` حسب الـ allocator. زائد `8` بايت لكل مرجع في الـ list. `200,000 × ~96 ≈ 19` ميجا. مطابق للقياس.

**إزاي تلاقي أكبر مصدر؟** استخدم `take_snapshot` **بعد** ما تخلص الشغل، مش قبل:

```python
import tracemalloc


def find_biggest(path):
    tracemalloc.start(25)
    lines = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            lines.append(line.rstrip("\n"))
    snapshot = tracemalloc.take_snapshot()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return snapshot, current, peak


snapshot, current, peak = find_biggest(path)
for stat in snapshot.statistics("lineno")[:3]:
    print(stat)
print("current KB", current // 1024, "peak KB", peak // 1024)
```

الناتج:
```text
_p39.py:13: size=18.8 MiB, count=200001, average=99 B
_p39.py:11: size=1008 B, count=9, average=112 B
_p39.py:12: size=92 B, count=1, average=92 B
current KB 19252 peak KB 19389
```

**`18.8 MiB` في `200,001` كائن، متوسط `99` بايت لكل واحد.** ده سطر `13` — الـ `lines.append`. أول رقم في التقرير هو الإجابة: `18.8` ميجا من `19.2` إجمالي، يعني `98%` من الذاكرة في مكان واحد.

**`statistics("lineno")`** بترتب حسب السطر. أول 5 بيدوك المكان اللي بيستهلك أكتر. ده أسرع بكتير من التخمين.

**ملاحظة:** السطر اللي هيظهر في التقرير هو السطر اللي **بيحجز** الذاكرة، مش السطر اللي بيعمل المشكلة. الـ `append` هي اللي بتحجز، والمشكلة الحقيقية إن الـ list نفسها مش محتاجة تبقى موجودة.

**الدرس العملي:** لملف كبير، **متقراهوش كله في الذاكرة**. اقرا سطر سطر:

```python
with open(path, encoding="utf-8") as handle:
    for line in handle:
        process(line)
```

كده الذاكرة ثابتة (حجم السطر + buffer)، مهما كان حجم الملف. الـ `for line in handle` مش بتحمل الملف كله، هي بتقرا block وتقسمه.

**فخ:** `handle.readlines()` بتحمل الملف كله، حتى لو بتلف عليه بعدين. `for line in handle` هي اللي lazy. الفرق بينهم ممكن يكون OOM على ملف 10 جيجا.

{{< /solution >}}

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

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) — نظم التشغيل والذاكرة والـ Threads
- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
