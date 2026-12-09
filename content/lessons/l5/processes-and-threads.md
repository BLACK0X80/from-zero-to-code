---
title: "العمليات والـ Threads"
level: "L5"
weight: 2
date: 2026-06-06
tags: ["systems"]
description: "العملية برنامج شغال، والـ Thread خيط جواه. الفرق بينهم بيحدد الأداء والأمان، وأشهر باجات البرمجة كلها جاية من هنا."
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

```text
عملية واحدة:
+----------------------------+
|      الذاكرة المشتركة      |
|  Code | Data | Heap         |
+----------------------------+
|  Thread 1 | Thread 2 | ... |
|  Stack 1  | Stack 2         |
+----------------------------+

كل Thread ليه Stack خاص، لكن Code وData وHeap مشتركين.

عمليتين مختلفتين:
+-------------+   +-------------+
| ذاكرة 1     |   | ذاكرة 2     |
| Thread 1    |   | Thread 1    |
+-------------+   +-------------+
مفيش مشاركة (إلا بالـ IPC).
```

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
