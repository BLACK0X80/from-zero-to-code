---
title: "نظام التشغيل والـ Kernel"
level: "L5"
weight: 1
date: 2026-12-11
tags: ["systems"]
description: "نظام التشغيل هو الطبقة اللي بينك وبين الهاردوير. بيدير العمليات والذاكرة والملفات، وبيعمل ده كله وإنت مش حاسس."
reviewed: false
---

{{< learn >}}
- تفهم دور نظام التشغيل كوسيط.
- تعرف يعني إيه Kernel وUser Space.
- تفهم الـ System Calls وإزاي البرنامج بيتكلم مع النواة.
- تعرف إدارة العمليات والملفات والمقاطعات.
{{< /learn >}}

{{< prereq >}}
درس معمارية الكمبيوتر لو قرأته، وأي درس عن الذاكرة.
{{< /prereq >}}

## المشكلة

على جهاز واحد، فيه 50 برنامج شغالين في نفس الوقت: المتصفح، الموسيقى، المحرر، والـ Terminal. كلهم عايزين يستخدموا المعالج والذاكرة والشاشة والقرص.

مين اللي بيوزّع بينهم؟ ومين اللي بيمنع برنامج من إنه يقرا ذاكرة برنامج تاني؟ ومين اللي بيحمي الملفات؟

ده شغل نظام التشغيل.

## محاولتك الأولى

لو كل برنامج بيتكلم مع الهاردوير مباشرة، هيبقى كل برنامج محتاج يعرف تفاصيل كل قرص وكل كارت شاشة. وأي باج في برنامج بيعمل مشكلة في الجهاز كله.

وكمان، برنامج واحد ممكن ياخد المعالج كله وميسبش غيره يشتغل.

## التشبيه

نظام التشغيل زي مدير مبنى سكني. السكان (البرامج) عايزين يستخدموا المصعد والكهربا والمية. المدير بيوزّع، وبيمنع حد من إنه ياخد المصعد لساعات.

والـ Kernel هو المدير نفسه، مش مكتب الاستقبال. هو اللي بيمسك القرارات الحساسة.

**فين التشبيه بيقف؟** المدير بيتكلم مع الناس. الـ Kernel مابيتكلمش معاك مباشرة، إنت بتكلمه بأوامر محددة (System Calls).

## الرسمة

| الطبقة | فيها إيه |
| --- | --- |
| التطبيقات (User Space) | متصفح، محرر، مشغل موسيقى |
| مكتبات النظام | مكتبات جاهزة البرامج بتستخدمها |
| System Calls | الجسر اللي البرامج بتكلّم بيه النواة |
| Kernel (النواة) | إدارة العمليات، والذاكرة، والـ IO |
| Hardware | المعالج، والرام، والهارد، والشبكة |

كل طبقة بتكلّم اللي تحتها بس. البرنامج بتاعك مش بيكلم الهارد مباشرة، بيكلم النظام، والنظام بيكلم الهارد.

## التتبع بالإيد

**إزاي برنامج بيقرا ملف؟**

```text
1. البرنامج بتنادي open("data.txt")
2. الدالة دي بتحوّل لـ System Call (sys_open)
3. المعالج بيحوّل من User Mode لـ Kernel Mode
4. الـ Kernel بتتأكد إن الملف موجود وإن عندك صلاحية
5. الـ Kernel بترجع File Descriptor (رقم)
6. البرنامج بتنادي read(fd, buffer, size)
7. الـ Kernel بتقرا من القرص وترجّع البيانات
8. البرنامج بتنادي close(fd)
```

البرنامج ما بيعرفش أي قرص، ولا أي نظام ملفات. هو بيعرف أوامر بس.

**وظائف الـ Kernel الأساسية:**

| الوظيفة | بتعمل إيه |
|---|---|
| إدارة العمليات | تنشئ، توقف، تجدول العمليات |
| إدارة الذاكرة | توزّع الـ RAM، والحماية بين العمليات |
| إدارة الملفات | تنظيم القرص، الصلاحيات |
| إدارة الأجهزة | Drivers، المقاطعات |
| الشبكات | TCP/IP stack |
| الأمان | صلاحيات، عزل |

**User Mode vs Kernel Mode:**

| الوضع | الصلاحيات | مين فيه |
|---|---|---|
| User Mode | محدودة، مفيش وصول مباشر للهاردوير | التطبيقات |
| Kernel Mode | كاملة، وصول لكل حاجة | الـ Kernel |

لو برنامج في User Mode حاول يكتب في ذاكرة الـ Kernel، المعالج بيرفض ويعمل استثناء (Segmentation Fault).

## المعنى العلمي

نظام التشغيل هو برنامج بيدير الموارد. مكوناته الأساسية:

**1. Kernel:** النواة، بتشتغل في أعلى صلاحية.

**2. System Calls:** الواجهة الوحيدة بين البرامج والـ Kernel. أمثلة: `read`, `write`, `fork`, `exec`, `mmap`, `socket`.

**3. Shell:** برنامج بياخد أوامرك ويحوّلها لـ system calls.

**4. Drivers:** برامج بتتكلم مع الأجهزة المحددة.

**أنواع الـ Kernels:**

| النوع | الوصف | أمثلة |
|---|---|---|
| Monolithic | كل حاجة في النواة | Linux |
| Microkernel | أقل حاجة في النواة، الباقي في User Space | Minix، QNX |
| Hybrid | مزيج | Windows NT، macOS |

**المقاطعات (Interrupts):** لما جهاز بيحتاج انتباه (زي ضغطة كيبورد)، بيبعت مقاطعة. المعالج بيوقف اللي بيعمله، بينفذ معالج المقاطعة (Interrupt Handler)، وبعدها بيكمل.

**Scheduling (الجدولة):** الـ Kernel بتقرر أي عملية تشتغل دلوقتي. فيه خوارزميات كتير: Round Robin، Priority، وEEVDF (بقت المجدول الافتراضي في Linux من إصدار 6.6، وبنت فوق فكرة CFS اللي كان قبلها).

**Virtual Memory:** كل عملية بتشوف ذاكرة كاملة خاصة بيها، والـ Kernel بتحوّل العناوين الفعلية. ده اللي بيمنع عملية من إنها تقرا ذاكرة عملية تانية.

{{< warning title="غلطة شائعة: Kernel Mode سهل" >}}
كود في Kernel Mode بيشتغل بصلاحيات كاملة. أي باج فيه بيعمل Crash للجهاز كله (Kernel Panic / Blue Screen).

عشان كده الـ Drivers بتشتغل في Kernel Mode، والأجهزة اللي فيها Driver وحش بتعمل مشاكل. وده السبب إن الشركات بتكبر حذراً مع Drivers.

والـ System Calls بطيئة نسبياً، لأنها بتنقل بين الوضعين. عشان كده الـ Buffered I/O بيقلل عددهم: بدل قراءة بايت بايت، بيقرا 4 كيلو مرة واحدة.
{{< /warning >}}

## كود

```python
import os
import sys


def show_environment():
    print("PID:", os.getpid())
    print("Parent PID:", os.getppid())
    if hasattr(os, "getuid"):
        print("User ID:", os.getuid())
    else:
        print("User ID: مش متاح على النظام ده")
    print("Current Directory:", os.getcwd())


def demonstrate_syscalls():
    path = "demo_output.txt"
    descriptor = os.open(path, os.O_CREAT | os.O_WRONLY | os.O_TRUNC)
    try:
        os.write(descriptor, "مرحبا من نظام التشغيل\n".encode("utf-8"))
    finally:
        os.close(descriptor)

    descriptor = os.open(path, os.O_RDONLY)
    try:
        data = os.read(descriptor, 1024)
    finally:
        os.close(descriptor)

    print("اللي اقرا:", data.decode("utf-8").strip())
    os.remove(path)


def fork_demo():
    pid = os.fork()
    if pid == 0:
        print("أنا العملية الابن. PID:", os.getpid())
        os._exit(0)
    else:
        print("أنا العملية الأب. الابن:", pid)
        os.waitpid(pid, 0)


if __name__ == "__main__":
    show_environment()
    demonstrate_syscalls()
    if sys.platform != "win32":
        fork_demo()
```

`os.open`, `os.read`, `os.write`, `os.close` هي أوامر مباشرة لنظام التشغيل. `open()` العادية في بايثون بتبني فوقهم buffering.

`os.getuid()` مش موجودة على Windows أصلاً (مفهوم الـ UID مش موجود في نظام ويندوز بنفس الشكل)، عشان كده بنسأل بـ `hasattr` قبل ما نستخدمها. من غير الشرط ده، البرنامج بيرمي `AttributeError` على ويندوز.

`os.fork()` بتعمل نسخة من العملية الحالية. مش موجودة على Windows، عشان كده فيه شرط `sys.platform`.

## التعقيد

| العملية | الكلفة النسبية |
|---|---|
| System Call | مئات النانوثانية (تبديل وضع) |
| Function Call | نانوثانية |
| Context Switch | ميكروثانية (تبديل عملية كاملة) |
| Disk Read | مللي ثانية (أبطأ بآلاف المرات) |

الفرق ده هو اللي بيحدد التصميم: قلّل الـ System Calls، وقلّل الـ Context Switches.

## تمارين

**سهل:** اطبع PID بتاعك، وPID الأب، وعدد الملفات المفتوحة (`/proc/self/fd` على Linux).

**متوسط:** استخدم `os.fork()` لإنشاء 3 عمليات، وكل واحدة تطبع PID بتاعها.

**تحدي:** قيس الفرق في الزمن بين قراءة ملف بايت بايت، وقراءة 4 كيلو بايت في المرة.

{{< solution >}}

**سهل:** PID بتاعك، PID الأب، وعدد الملفات المفتوحة.

```python
import os

print("pid", os.getpid(), "ppid", os.getppid())
print("cpu count", os.cpu_count())
print("has fork", hasattr(os, "fork"))

try:
    print("open fds", len(os.listdir("/proc/self/fd")))
except FileNotFoundError:
    print("open fds: /proc مش موجود (ويندوز)")
```

الناتج على ويندوز:
```text
pid 9744 ppid 18184
cpu count 12
has fork False
open fds: /proc مش موجود (ويندوز)
```

**التحقق:** `os.getpid()` بترجّع رقم العملية الحالية، و`os.getppid()` رقم العملية اللي شغّلتها (الـ Terminal أو الـ IDE). الرقمين مختلفين، وده طبيعي.

**`/proc/self/fd` مش موجود على ويندوز.** المسار ده جزء من `procfs`، وهي نظام ملفات وهمي في لينكس بيعرض حالة الـ Kernel كملفات. `/proc/self` بترجّع العملية الحالية، و`fd` مجلد فيه كل واصفات الملفات المفتوحة.

**على لينكس، الناتج هيبقى رقم زي `4` أو `5`:** `0` للإدخال، `1` للإخراج، `2` للخطأ، و`3` لملف الـ script نفسه. كل ملف بتفتحه بياخد رقم جديد.

**البديل على ويندوز:** `psutil`:

```python
import os
import psutil

process = psutil.Process(os.getpid())
print("open files", len(process.open_files()))
print("threads", process.num_threads())
print("memory MB", round(process.memory_info().rss / 1024 / 1024, 1))
```

**`rss` (Resident Set Size)** هو الذاكرة الفعلية المستخدمة في الـ RAM. مش زي `vms` (Virtual Memory Size) اللي بيعد كل الذاكرة المحجوزة، حتى اللي لسه متحملتش.

**متوسط:** 3 عمليات منفصلة، كل واحدة تطبع PID بتاعها.

```python
import multiprocessing
import os


def report(index):
    print("child", index, os.getpid(), "parent", os.getppid())


if __name__ == "__main__":
    context = multiprocessing.get_context("spawn")
    processes = [context.Process(target=report, args=(index,)) for index in range(3)]
    for process in processes:
        process.start()
    for process in processes:
        process.join()
    print("children", [process.pid for process in processes])
```

الناتج:
```text
child 0 9744 parent 18184
child 1 16980 parent 18184
child 2 2080 parent 18184
children [9744, 16980, 2080]
```

**3 PIDs مختلفة، وكلهم نفس الأب `18184`.** ده معناه 3 عمليات مستقلة، مش threads.

**`os.fork()` مش موجودة على ويندوز.** الدرس بيعمل `if sys.platform != "win32"` عشان كده. `fork` مفهوم يونكس: بتنسخ العملية الحالية بالكامل، والنسخة بتكمل من نفس السطر. ويندوز ماعندهوش نفس الـ model، فبديله `spawn`: عملية جديدة بتتولد من الصفر، وبتستورد الملف من جديد.

**`spawn` مقابل `fork` في بايثون:**

| | `fork` | `spawn` |
|---|---|---|
| السرعة | أسرع (نسخ ذاكرة عند الكتابة) | أبطأ (استيراد جديد) |
| المتاح | لينكس، ماك | كل الأنظمة |
| المشاكل | أقفال موروثة، اتصالات مفتوحة | لازم `if __name__ == "__main__"` |

**`if __name__ == "__main__"` إجبارية مع `spawn`.** من غيرها، العملية الجديدة بتستورد الملف، وبتنفذ `process.start()` تاني، وده بيعمل recursion لا نهائي. الخطأ مش واضح، وبيظهر كـ `RuntimeError` أو كعدد عمليات ضخم.

**`process.pid` بيتحدد بعد `start()`، مش قبلها.** لو قرأته قبل `start()`، هتلاقيه `None`. ده لأن العملية لسه متولدتش.

**ملاحظة على `getppid()`:** في العملية الابن، بترجّع PID الأب. في العملية الأب نفسها، `getppid()` بترجّع PID الـ shell اللي شغّلها. عشان كده الرقم `18184` في التلاتة هو أب البرنامج كله، مش الابن.

**تحدي:** قراءة ملف بايت بايت مقابل 4 كيلو في المرة.

```python
import os
import tempfile
import time

path = os.path.join(tempfile.gettempdir(), "os_demo.bin")
with open(path, "wb") as handle:
    handle.write(os.urandom(4 * 1024 * 1024))

print("size", os.path.getsize(path))


def read_bytewise(path):
    total = 0
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(1)
            if not chunk:
                break
            total += len(chunk)
    return total


def read_block(path, block=4096):
    total = 0
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(block)
            if not chunk:
                break
            total += len(chunk)
    return total


start = time.perf_counter()
bytewise_total = read_bytewise(path)
bytewise_time = time.perf_counter() - start

start = time.perf_counter()
block_total = read_block(path)
block_time = time.perf_counter() - start

print("bytewise", round(bytewise_time, 3))
print("block", round(block_time, 4))
print("speedup", round(bytewise_time / block_time, 1))
print("same", bytewise_total == block_total)

os.remove(path)
```

الناتج:
```text
size 4194304
bytewise 0.347
block 0.0013
speedup 257.5
same True
```

**الفرق `257.5×` على ملف 4 ميجا.** نفس البايتات بالظبط (`same True`)، بس `0.347` ثانية مقابل `0.0013` ثانية.

**ليه الفرق ضخم؟** في بايثون، `open(path, "rb")` بترجّع `BufferedReader` ببلوك افتراضي `8192` بايت. لما بتنادي `.read(1)`، **مش** بتعمل `read` system call لكل بايت. البافر بيقرا 8 كيلو مرة واحدة، وبعدين كل `.read(1)` بتاخد بايت من الذاكرة.

**إذن الفرق مش system calls، ده overhead بايثون.** كل `.read(1)` بيعمل:

- نداء دالة بايثون
- تحقق من الحالة
- إنشاء `bytes` object جديد (حتى لو بايت واحد)
- تحديث مؤشر البافر
- مقارنة `if not chunk`

مليون مرة. `4,194,304` بايت = `4.19` مليون نداء، كل واحد بيعمل `bytes` object. ده اللي بياكل الـ `0.347` ثانية.

**الفرق الحقيقي في system calls:** لو استخدمت `os.read(fd, 1)` مباشرة (بدون buffering)، كل بايت هيبقى system call حقيقي. ساعتها الفرق هيبقى **أكبر بكتير** — آلاف المرات، لأن كل system call بيكلف مئات النانوثانية + تبديل بين User Mode وKernel Mode.

**إزاي تثبت ده؟** قيس `strace -c` على لينكس. هتلاقي `read` اتنادى 512 مرة في نسخة الـ 4 كيلو، و4 مليون مرة في نسخة البايت.

**الدرس:** الـ Buffered I/O هو اللي بيخلي القراءة معقولة. كل مكتبة I/O محترمة (Python, Java, C#) بتستخدم buffer. لو بتكتب كود C بيقرا بايت بايت من `read()`، إنت بتقتل الأداء.

**ملاحظة على `tempfile.gettempdir()`:** بترجّع مجلد مؤقت صالح على أي نظام. على ويندوز `C:\Users\...\AppData\Local\Temp`، على لينكس `/tmp`. استخدام مسار ثابت زي `/tmp/x.bin` بيكسر على ويندوز.

**فخ:** الملف 4 ميجا اتكتب في الذاكرة كلها مرة واحدة (`handle.write(os.urandom(...))`). لو بتختبر ملف 4 جيجا، لازم تكتبه في chunks. `os.urandom` بترجّع كل البايتات في الذاكرة، وده ممكن يعمل `MemoryError`.

{{< /solution >}}

## بنستخدمه فين في الشغل

- اختيار صورة Docker (كل صورة فيها Kernel مشترك مع المضيف).
- فهم استهلاك الذاكرة (Virtual vs Resident).
- تشخيص أداء السيرفرات (context switches، iowait).
- أمان التطبيقات (sandboxing، containers).
- تطوير Drivers وأنظمة مدمجة.
- فهم أي crash أو deadlock في الإنتاج.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه البرامج مابتقدرش تكتب في ذاكرة بعض؟ لأن كل عملية ليها Virtual Address Space خاص، والـ Kernel بتترجم العناوين من خلال الـ Page Tables. لو برنامج كتب على عنوان، الـ MMU بترجمه لمكان في ذاكرته هو. لما يحاول يوصل لذاكرة برنامج تاني، مفيش ترجمة صالحة، فالـ MMU بترفض وبتعمل Page Fault، والـ Kernel بتقرر: تقتل العملية أو ترمي استثناء.

الـ MMU جزء من المعالج، فالقرار اللحظي (الرفض) بالفعل في الهاردوير. بس سياسة إيه المسموح ومن مسموح له، دي الـ Kernel اللي بتحددها وبتكتبها في الـ Page Tables. يعني القرار السريع Hardware، لكن الإعداد والسياسة Software.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">الـ Kernel بيشتغل في أنهي وضع؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="os1" value="1"><span>User Mode</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="os1" value="2"><span>Kernel Mode</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="os1" value="3"><span>Safe Mode</span></label>
</div>
<p class="quiz__explain">صلاحيات كاملة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">إزاي البرنامج بيتكلم مع الـ Kernel؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="os2" value="1"><span>مباشرة بالهاردوير</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="os2" value="2"><span>بـ HTTP</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="os2" value="3"><span>System Calls</span></label>
</div>
<p class="quiz__explain">واجهة محددة وآمنة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إدارة الذاكرة بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="os3" value="1"><span>بتوزّع وبتعزل ذاكرة كل عملية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="os3" value="2"><span>بتحذف الملفات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="os3" value="3"><span>بتشغل المعالج أسرع</span></label>
</div>
<p class="quiz__explain">كل عملية معزولة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Context Switch بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="os4" value="1"><span>بيحذف عملية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="os4" value="2"><span>بينقل المعالج من عملية لتانية</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="os4" value="3"><span>بيقرا ملف</span></label>
</div>
<p class="quiz__explain">بيحفظ الحالة ويسترجع.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه بنقلل System Calls؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="os5" value="1"><span>عشان الكود أنضف</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="os5" value="2"><span>عشان الأمان بس</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="os5" value="3"><span>لأن كل واحد بيكلف تبديل وضع</span></label>
</div>
<p class="quiz__explain">الـ Buffered I/O بيقللهم.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مراقب عمليات" >}}
اعمل برنامج بيراقب العمليات على الجهاز.

**معايير النجاح:**
- اطبع PID، اسم البرنامج، واستهلاك الذاكرة.
- كل ثانية، بيطبع العمليات اللي استهلاكها زاد.
- بيحسب عدد العمليات الكلي.
- بيشتغل على Linux وmacOS (على Windows بيستورد `psutil`).

**تحدي إضافي:** قيس عدد الـ Context Switches في النظام قبل وبعد تشغيل برنامج تقيل.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين Process وThread؟

**الإجابة:** العملية ليها مساحة ذاكرة مستقلة، والـ Threads بتشارك نفس المساحة. عملية جديدة أغلى (نسخ الذاكرة)، وThread جديد أرخص. التواصل بين العمليات (IPC) أصعب من التواصل بين Threads، بس أوثق.

اللي بيفرّقك: إنك تذكر إن العزل بين العمليات هو أساس الأمان والاستقرار، وإن الـ Threads بتدي سرعة بس بمخاطرة (race conditions).
{{< /interview >}}

{{< summary >}}
- نظام التشغيل وسيط بين البرامج والهاردوير.
- الـ Kernel بيدير العمليات والذاكرة والملفات.
- System Calls هي الجسر الوحيد.
- User Mode وKernel Mode بيفصلوا الصلاحيات.
{{< /summary >}}

{{< again >}}
تخيل مبنى فيه سكان ومدير. السكان بيسألوا المدير عن كل حاجة، والمدير بيوزّع المصعد والكهربا. الـ Kernel هو المدير، والبرامج هي السكان. من غير مدير، كل واحد هياخد كل حاجة، والمبنى هيقع.
{{< /again >}}

{{< grandma >}}
زي ما في البيت فيه أب بيدير المصاريف والأوض. مش كل واحد بيصرف من الجيب على مزاجه، في واحد بيظبط الحسابات. نظام التشغيل هو الأب ده، بيظبط من ياخد إيه وامتى.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/) — نظم التشغيل والذاكرة والـ Threads
- [Computer Architecture — Hennessy & Patterson](https://www.elsevier.com/books/computer-architecture/hennessy/978-0-12-811905-1) — معمارية الكمبيوتر
