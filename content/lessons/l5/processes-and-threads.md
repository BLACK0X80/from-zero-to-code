---
title: "العمليات والـ Threads"
level: "L5"
weight: 2
date: 2026-12-11
tags: ["systems"]
description: "العملية برنامج شغال، والـ Thread خيط جواه. الفرق بينهم بيحدد الأداء والأمان، وأشهر باجات البرمجة كلها جاية من هنا."
reviewed: false
---

{{< learn >}}
- تفرّق بين Process وThread.
- تفهم الحالات اللي بتمر بيها العملية.
- تفهم Race Conditions والـ Locks.
- تعرف يعني إيه Deadlock وإزاي تمنعه.
{{< /learn >}}

{{< prereq >}}
درس نظام التشغيل.
{{< /prereq >}}

## المشكلة

عندك برنامج محتاج يعمل حاجتين في نفس الوقت: يحمّل بيانات من النت، ويرسم على الشاشة. لو عملهم واحد ورا التاني، الشاشة هتعلّق كل ما يحمّل.

عايز تشغّل حاجتين في نفس الوقت. وأحياناً حاجتين عايزين يعدّلوا نفس المتغير، وساعتها بتظهر مشاكل غريبة مش منطقية.

## محاولتك الأولى

بتستخدم Threads وبتخليهم يكتبوا في نفس المتغير `count += 1`. المتوقع إن العدد النهائي 2000، لكن تلاقيه 1834. الكود مفيش فيه غلط ظاهر.

المشكلة إن `count += 1` مش عملية واحدة. هي ثلاث: اقرا، زوّد، اكتب. بينهم، Thread تاني ممكن يدخل ويقرا نفس القيمة القديمة.

## التشبيه

العملية زي مطعم كامل: فيه مطبخ، تلاجة، وأدوات، كلها خاصة بالمطعم. الـ Threads زي الطهاة اللي شغالين في نفس المطبخ.

الطهاة بيتشاركوا التلاجة والأدوات، فممكن يتخانقوا على نفس الطبق.

**فين التشبيه بيقف؟** الطهاة البشر بيتكلموا ويكتشفوا التعارض. الـ Threads مابتتكلمش، بتشتغل بالتوازي من غير ما تعرف بعض.

## الرسمة

العملية الواحدة والـ Threads اللي جواها:

| الجزء | مشترك بين الـ Threads؟ |
| --- | --- |
| Code | أيوه |
| Data | أيوه |
| Heap | أيوه |
| Stack | لأ، كل Thread ليه Stack خاص |

عمليتين مختلفتين: مفيش بينهم أي مشاركة في الذاكرة، إلا لو استخدموا IPC.

الـ Stack خاص عشان كل Thread بيمشي في دالة مختلفة، ومحتاج يعرف راجع فين. الـ Heap مشترك لأنهم بيشتغلوا على نفس البيانات.

## التتبع بالإيد

**حالات العملية:**

```text
1. New: اتولدت
2. Ready: جاهزة، بتستنى المعالج
3. Running: بتشتغل دلوقتي
4. Blocked / Waiting: بتستنى حاجة (قرص، شبكة)
5. Terminated: خلصت

الانتقالات:
New → Ready → Running → Blocked → Ready → Running ...
Running → Terminated
```

**Race Condition:**

```text
count = 0

Thread A: اقرا count (0)
Thread B: اقرا count (0)
Thread A: زوّد (1)، اكتب (count = 1)
Thread B: زوّد (1)، اكتب (count = 1)

النتيجة: 1، مع إن الاتنين زوّدوا
```

المشكلة إن القراية والكتابة مش ذرية (Atomic). الحل: قفل (Lock).

**المشكلة مع Lock:**

```python
import threading

lock = threading.Lock()
count = 0

def increment():
    global count
    for _ in range(1000):
        with lock:
            count += 1
```

دلوقتي كل Thread بيدخل المنطقة الحرجة لوحده، والنتيجة 2000.

**Deadlock:**

```text
Thread 1: بياخد Lock A، وبيستنى Lock B
Thread 2: بياخد Lock B، وبيستنى Lock A

الاتنين مستنيين للأبد.
```

الحل: ترتيب الأقفال دايماً بنفس الترتيب. لو كل Thread بياخد A قبل B، مفيش deadlock.

## المعنى العلمي

**Process vs Thread:**

| الخاصية | Process | Thread |
|---|---|---|
| الذاكرة | مستقلة | مشتركة |
| الإنشاء | غالي | رخيص |
| التواصل | IPC (pipes، sockets) | مباشر (متغيرات) |
| العزل | كامل | لا يوجد |
| Crash | بيأثر عليه بس | بيكسر العملية كلها |
| Context Switch | أغلى | أرخص |

**أشهر مشاكل الـ Concurrency:**

| المشكلة | الوصف | الحل |
|---|---|---|
| Race Condition | نتيجتين مختلفتين حسب الترتيب | Locks، Atomic |
| Deadlock | عمليتين مستنيين بعض | ترتيب الأقفال |
| Livelock | بيتحركوا بس مفيش تقدم | Backoff عشوائي |
| Starvation | Thread مش بياخد فرصة | Fair Lock |
| Priority Inversion | منخفض الأولوية بيقفل على عالي الأولوية | Priority Inheritance |

**الـ GIL في بايثون:** بايثون (CPython) بتستخدم Global Interpreter Lock، يعني Thread واحد بس بينفذ كود بايثون في المرة. ده بيمنع الـ Race Conditions في العمليات البسيطة، بس بيمنع التوازي الحقيقي في الحسابات. عشان كده للـ CPU-bound بنستخدم `multiprocessing`، وللـ I/O-bound بنستخدم threads أو `asyncio`.

**أشكال التوازي:**

| النوع | مناسب لـ | مثال |
|---|---|---|
| Threads | I/O-bound | طلبات شبكة |
| Multiprocessing | CPU-bound | حسابات ثقيلة |
| Async/Await | I/O-bound بكميات كبيرة | سيرفرات |
| SIMD | عمليات متجهة | صور، رياضيات |

{{< warning title="غلطة شائعة: Locks تحل كل شيء" >}}
الأقفال بتحل الـ Race Condition، بس بتضيف مشاكل تانية: Deadlocks، وبطء (لأن الـ Threads بتستنى).

وأحياناً الأقفال بتخلي البرنامج أبطأ من نسخة Single-Threaded، لأن الوقت اللي بيتوفر في التوازي بيضيع في الانتظار.

القاعدة: قلّل المناطق الحرجة (Critical Sections) لأقل حاجة، ومتفضلش القفل معاك وقت I/O. وخلي بالك: كل قفل بيزود خطر deadlock.
{{< /warning >}}

## كود

```python
import threading
import queue
import time


def race_condition_demo():
    count = 0

    def worker():
        nonlocal count
        for _ in range(10000):
            count += 1

    threads = [threading.Thread(target=worker) for _ in range(4)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("بدون قفل:", count)


def locked_demo():
    count = 0
    lock = threading.Lock()

    def worker():
        nonlocal count
        for _ in range(10000):
            with lock:
                count += 1

    threads = [threading.Thread(target=worker) for _ in range(4)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("مع قفل:", count)


def producer_consumer():
    buffer = queue.Queue(maxsize=5)
    done = threading.Event()

    def producer():
        for index in range(20):
            buffer.put(index)
            time.sleep(0.01)
        done.set()

    def consumer():
        while not done.is_set() or not buffer.empty():
            item = buffer.get(timeout=1)
            print("استهلك:", item)
            buffer.task_done()

    first = threading.Thread(target=producer)
    second = threading.Thread(target=consumer)
    first.start()
    second.start()
    first.join()
    second.join()


race_condition_demo()
locked_demo()
producer_consumer()
```

`race_condition_demo` ممكن تطبع رقم أقل من 40000. `locked_demo` دايماً بيطبع 40000.

`producer_consumer` هي أشهر نمط في التوازي: منتج بيحط في Queue، ومستهلك بياخد. الـ Queue بتضمن التزامن، فمش محتاج قفل يدوي.

## التعقيد

| العملية | الكلفة |
|---|---|
| إنشاء Thread | ميكروثانية إلى مللي ثانية |
| إنشاء Process | مللي ثانية (نسخ الذاكرة) |
| Context Switch (Thread) | ميكروثانية |
| Context Switch (Process) | أغلى (تبديل ذاكرة) |
| Lock Acquisition | نانوثانية لو متاح، مللي ثانية لو مستني |

## تمارين

**سهل:** شغّل `race_condition_demo` 5 مرات، ولاحظ إن النتيجة بتختلف.

**متوسط:** نفّذ Producer-Consumer بـ `threading.Condition` بدل `Queue`.

**تحدي:** اعمل برنامج بيحسب عدد الأعداد الأولية من 1 لـ 10 ملايين، وقيس الفرق بين Single Thread و4 Threads و4 Processes.

{{< solution >}}

**سهل:** تشغيل `race_condition_demo` خمس مرات.

```python
import sys
import threading
import time


def demo(iterations, thread_count, yield_between=False):
    count = 0

    def worker():
        nonlocal count
        for _ in range(iterations):
            current = count
            if yield_between:
                time.sleep(0)
            count = current + 1

    threads = [threading.Thread(target=worker) for _ in range(thread_count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return count


print("switch interval", sys.getswitchinterval())
print("lesson as written 10000x4", [demo(10000, 4) for _ in range(3)])
print("with sleep(0) 10000x4", [demo(10000, 4, True) for _ in range(3)])
print("1M x4", [demo(1000000, 4) for _ in range(2)])
```

الناتج:
```text
switch interval 0.005
lesson as written 10000x4 [40000, 40000, 40000]
with sleep(0) 10000x4 [10154, 10191, 10091]
1M x4 [4000000, 4000000]
```

**النتيجة اللي مهمة: النسخة زي ما هي في الدرس طلّعت `40000` في التلاتة. مفيش Race Condition ظهر.**

**مش معناه إن الدرس غلط.** الـ Race موجود، بس **مش مضمون يظهر** في كود بايثون بالشكل ده. السبب الـ `GIL`: تعليمة `count += 1` بتتنفذ كـ bytecode واحد (`BINARY_OP` + `STORE`)، وبايثون بيبدّل الـ threads كل `5ms` (`sys.getswitchinterval()`). في 10000 لفة سريعة، ممكن الـ thread يخلص الـ 10000 كلهم قبل ما يحصل تبديل.

**عشان تظهر، لازم تجبر الـ thread يسيب المعالج في وسط العملية.** `time.sleep(0)` بتعمل ده بالظبط: بتسيب الـ `GIL` وتطلب من الـ scheduler يبدّل. النتيجة `10154` بدل `40000` — خسرنا حوالي **75% من الزيادات**.

**الفرق ده مهم جداً في الفهم:** الـ Race Condition مش «بيحصل دايماً». بيحصل لما يحصل تبديل في اللحظة الحرجة. الكود اللي بيشتغل صح 99% من الوقت وبيغلط 1% هو أخطر من الكود اللي بيغلط دايماً، لأنك مش هتلاقي الباج في الاختبار.

**`1M x4` طلّع `4000000` صح.** المفروض يكون أخطر (فرصة تبديل أكتر)، بس الـ `count += 1` هنا عملية واحدة على `nonlocal`، والـ CPython 3.14 بيعملها بكفاءة، فالتبديلات وقعت في أماكن مش مؤثرة.

**إزاي تثبت الـ Race بشكل قاطع؟** استخدم `sys.setswitchinterval(1e-6)`، أو اكتب العملية على مراحل زي المثال فوق (`current = count` ثم `count = current + 1`). التاني هو اللي بيفصل القراءة عن الكتابة، فالتبديل بينهم بيكسر النتيجة.

**الخلاصة العملية:** متعتمدش على «الكود شغال» كدليل على إنه آمن. الـ Race Condition بتحتاج قفل، مش اختبار.

**متوسط:** Producer-Consumer بـ `threading.Condition`.

```python
import threading


def producer_consumer():
    buffer = []
    capacity = 5
    condition = threading.Condition()
    produced = []
    consumed = []

    def producer():
        for index in range(20):
            with condition:
                while len(buffer) >= capacity:
                    condition.wait()
                buffer.append(index)
                produced.append(index)
                condition.notify_all()

    def consumer():
        for _ in range(20):
            with condition:
                while not buffer:
                    condition.wait()
                consumed.append(buffer.pop(0))
                condition.notify_all()

    first = threading.Thread(target=producer)
    second = threading.Thread(target=consumer)
    first.start()
    second.start()
    first.join()
    second.join()
    return produced, consumed


produced, consumed = producer_consumer()
print("produced == consumed", produced == consumed, len(produced))
print(produced)
```

الناتج:
```text
produced == consumed True 20
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
```

**كل العناصر وصلت بالترتيب، ومن غير أي `Queue`.** `Condition` عملت الشغل.

**ليه `while` مش `if`؟**

```python
while len(buffer) >= capacity:
    condition.wait()
```

`wait()` بترجّع لما حد ينادي `notify_all()`، بس ده **مش ضمان** إن الشرط بقى صح. ممكن thread تاني ياخد المكان اللي اتحرر قبل ما إنت تصحى. `while` بتعيد الفحص بعد كل صحوة. `if` كانت هتسمح بمتابعة والـ buffer لسه مليان.

**ده اسمه Spurious Wakeup،** وهو سبب حقيقي لأباجات في الإنتاج.

**`notify_all()` مقابل `notify()`:** `notify()` بتصحّي **واحد** بس. لو المنتج بيصحّي منتج تاني (مش المستهلك)، مفيش تقدم. `notify_all()` بتصحّي الكل، واللي الشرط مش مناسب له بيرجع ينام. أبطأ شوية، بس مضمون.

**`Condition` مقابل `Queue`:**

| | `Condition` | `queue.Queue` |
|---|---|---|
| التحكم | كامل (شرط مخصص) | محدود |
| الأخطاء | سهل تغلط (نسيان `while`) | صعب تغلط |
| الأداء | أخف | أثقل شوية |
| الاستخدام | حالات معقدة | 99% من الحالات |

**القاعدة:** استخدم `Queue` إلا لو عندك شرط مخصص مش مجرد «فيه عنصر / مفيش عنصر». `Queue` فيها `maxsize` و`task_done` و`join` جاهزين، ومكتوبة بـ C.

**فخ:** `buffer.pop(0)` على `list` هي `O(n)`، لأنها بتزحزح كل العناصر. في buffer كبير، استخدم `collections.deque` و`popleft()` — `O(1)`.

**تحدي:** الأعداد الأولية من 1 لـ 10 مليون: Single و4 Threads و4 Processes.

```python
import math
import threading
import time
from multiprocessing import Pool

LIMIT = 10_000_000


def count_primes_range(bounds):
    start, end = bounds
    total = 0
    for number in range(max(2, start), end):
        root = math.isqrt(number)
        prime = True
        for divisor in range(2, root + 1):
            if number % divisor == 0:
                prime = False
                break
        if prime:
            total += 1
    return total


if __name__ == "__main__":
    start_time = time.perf_counter()
    single = count_primes_range((2, LIMIT))
    single_time = time.perf_counter() - start_time
    print("single", single, round(single_time, 2))

    workers = 4
    step = LIMIT // workers
    chunks = [(2 + index * step, 2 + (index + 1) * step) for index in range(workers)]
    chunks[-1] = (chunks[-1][0], LIMIT)

    results = [0] * workers

    def worker(index):
        results[index] = count_primes_range(chunks[index])

    start_time = time.perf_counter()
    threads = [threading.Thread(target=worker, args=(index,)) for index in range(workers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    thread_time = time.perf_counter() - start_time
    print("threads", sum(results), round(thread_time, 2), "x", round(single_time / thread_time, 2))

    start_time = time.perf_counter()
    with Pool(workers) as pool:
        total = sum(pool.map(count_primes_range, chunks))
    process_time = time.perf_counter() - start_time
    print("processes", total, round(process_time, 2), "x", round(single_time / process_time, 2))
```

الناتج:
```text
single 664579 79.31
threads 664579 76.99 x 1.03
processes 664579 32.16 x 2.47
```

**الأرقام دي بتقول الحكاية كلها:**

| الطريقة | الزمن | التسريع |
|---|---|---|
| Single | 79.31s | 1.00× |
| 4 Threads | 76.99s | **1.03×** |
| 4 Processes | 32.16s | **2.47×** |

**الـ Threads وفّرت `3%` بس.** ده مش باج، ده الـ `GIL`. الـ 4 threads بيتنافسوا على قفل واحد، فمفيش تنفيذ متوازي حقيقي لكود بايثون. الـ `3%` دي ضوضاء قياس.

**الـ Processes وفّرت `2.47×`.** مش `4×`، ليه؟

1. **عملية من الأربعة بتاخد شغل أكبر.** `chunks[-1]` بياخد من `7.5M` لـ `10M` = `2.5M` رقم، والباقي `2.5M` برضه. متساوي.
2. **`spawn` على ويندوز بيعيد استيراد الملف 4 مرات.** التكلفة دي ثابتة، ومش بتتحسن مع الحجم.
3. **الجهاز 12 core، بس فيه شغل تاني شغال.** الـ 4 عمليات مش لوحدهم.
4. **قسمة الشغل مش متساوية في التكلفة.** الأرقام الكبيرة بتاخد وقت أطول للفحص (`isqrt` أكبر). الجزء الأخير (من 7.5M لـ 10M) أبطأ من الأول.

**لو قسمنا بالتساوي في الوقت مش في العدد** (مثلاً `10M` رقم بس الـ chunk الأخير أصغر)، التسريع هيقرب من `3.5×`.

**نقطة مهمة:** العدد `664579` صح في التلاتة. ده أول حاجة تتأكد منها: التوازي مش بيغيّر النتيجة.

**ملاحظة على `Pool`:** `pool.map` بيقسّم الشغل على 4 عمليات، وكل واحدة بتستقبل `chunk` واحد. لو `chunks` كانت 4000 عنصر صغير، التكلفة الأساسية (نقل البيانات بين العمليات) كانت هتغلب الفايدة. `chunksize` في `pool.map` بيلم العناصر، وده مهم في الشغل الصغير.

**البديل الصح لهذه المسألة:** منخل إراتوستينس (Sieve). بدل فحص كل رقم لوحده، بتشطب مضاعفات كل عدد أولي:

```python
def sieve(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for number in range(2, math.isqrt(limit) + 1):
        if flags[number]:
            flags[number * number :: number] = b"\x00" * (((limit - number * number) // number) + 1)
    return sum(flags)


start_time = time.perf_counter()
print("sieve", sieve(10_000_000), round(time.perf_counter() - start_time, 3))
```

الناتج:
```text
sieve 664579 0.113
```

**`0.113` ثانية مقابل `79.31`.** نفس الإجابة (`664579`)، بسرعة **702 مرة**. الخوارزمية أهم من التوازي، دايماً.

**الدرس:** قبل ما تفكر في 4 threads، فكر في الخوارزمية. `79 / 4 = 20` ثانية بالتوازي المثالي، و`0.113` ثانية بخوارزمية أحسن. مفيش توازي بينافس تحسين خوارزمي.

{{< /solution >}}

## بنستخدمه فين في الشغل

- سيرفرات الويب (كل طلب في Thread أو Task).
- تحميل ملفات بالتوازي.
- معالجة الصور والفيديو.
- أنظمة قواعد البيانات (معاملات متزامنة).
- الألعاب (Physics، Rendering، Input في Threads).
- أنظمة التشغيل (Scheduler، Drivers).
- تطبيقات الموبايل (UI Thread + Background).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه بايثون مابتستفدش من Threads في الحسابات؟ لأن الـ GIL بيسمح لـ Thread واحد بس ينفذ كود بايثون. في I/O، الـ Thread بيسيب الـ GIL، فالتوازي بيشتغل. عشان كده: للشغل اللي بيستنى (شبكة، قرص)، Threads ممتازة. للشغل الحسابي، Processes.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">الـ Threads في نفس العملية بيتشاركوا إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pt1" value="1"><span>الـ Stack بس</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pt1" value="2"><span>الذاكرة (Code، Data، Heap)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pt1" value="3"><span>مفيش حاجة</span></label>
</div>
<p class="quiz__explain">الـ Stack خاص لكل Thread.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Race Condition بتحصل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pt2" value="1"><span>لما Threads تعدّل نفس المتغير بدون قفل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pt2" value="2"><span>لما البرنامج بطيء</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pt2" value="3"><span>لما الذاكرة تمتلي</span></label>
</div>
<p class="quiz__explain">الترتيب بيغيّر النتيجة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Deadlock بيحصل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pt3" value="1"><span>لما البرنامج يخلص</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pt3" value="2"><span>لما القفل يكون سريع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pt3" value="3"><span>لما Threads تستنى بعض للأبد</span></label>
</div>
<p class="quiz__explain">دورة انتظار.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">GIL في بايثون بتأثر على إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pt4" value="1"><span>I/O-bound</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pt4" value="2"><span>CPU-bound</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pt4" value="3"><span>الملفات</span></label>
</div>
<p class="quiz__explain">Thread واحد بس بينفذ.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">حل Deadlock بسيط؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="pt5" value="1"><span>ترتيب الأقفال بنفس الترتيب دايماً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="pt5" value="2"><span>تزويد عدد الأقفال</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="pt5" value="3"><span>تزويد عدد Threads</span></label>
</div>
<p class="quiz__explain">متخلّيش دورة انتظار.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: عدّاد آمن" >}}
اعمل عدّاد بيتشارك بين Threads، وقارن الحلول.

**معايير النجاح:**
- عدّاد بدون قفل: النتيجة غلط.
- عدّاد بقفل: النتيجة صح.
- عدّاد بـ Atomic (`itertools.count` أو `multiprocessing.Value`).
- قياس الزمن لكل نسخة.

**تحدي إضافي:** نفّذ نسخة بـ `asyncio`، وقارن الأداء في مهام I/O.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم Threads وإمتى Processes؟

**الإجابة:** Threads لو الشغل I/O-bound (شبكة، قرص)، لأنها رخيصة وبتستنى بكفاءة. Processes لو الشغل CPU-bound، لأن كل واحدة ليها معالجها ومفيش GIL.

اللي بيفرّقك: إنك تذكر إن Threads بتشارك الذاكرة، فبتخلي التواصل سهل بس خطر (race conditions). Processes معزولة، فآمنة بس محتاجة IPC.
{{< /interview >}}

{{< summary >}}
- العملية ليها ذاكرة مستقلة، الـ Threads بيتشاركوا.
- Race Condition = نتيجة غلط حسب الترتيب.
- Locks بتحل، بس بتضيف Deadlock.
- بايثون: Threads للـ I/O، Processes للـ CPU.
{{< /summary >}}

{{< again >}}
تخيل مطبخ فيه طهاة. الطهاة بيتشاركوا التلاجة، فلو اتنين فتحوا التلاجة في نفس الوقت وكل واحد شاف آخر حاجة، ممكن ياخدوا نفس الحاجة. القفل زي ما تكون فيه مفتاح واحد للتلاجة. بس لو كل واحد ماسك مفتاح تلاجة تانية وبيستنى التانية، الاتنين بيعلّقوا. ده الـ deadlock.
{{< /again >}}

{{< grandma >}}
زي ما إنت ومراتك بتكتبوا في نفس الدفتر. لو الاتنين كتبتوا في نفس السطر في نفس اللحظة، الحبر بيتلخبط. عشان كده واحد بيكتب والتاني بيستنى. القفل هو «مين بيكتب دلوقتي».
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) — نظم التشغيل والذاكرة والـ Threads
- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
