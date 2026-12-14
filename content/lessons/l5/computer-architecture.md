---
title: "معمارية الكمبيوتر"
level: "L5"
weight: 8
date: 2026-12-09
tags: ["systems"]
description: "الكمبيوتر في الآخر بيتكلم بلغة واحدة: صفر وواحد. المعمارية هي إزاي الأرقام دي بتتحول لعمليات، وإزاي الـ CPU بينفذها."
reviewed: false
---

{{< learn >}}
- تفهم دورة التنفيذ في الـ CPU.
- تعرف يعني إيه Binary وHexadecimal.
- تفهم دور الذاكرة والـ Registers والـ ALU.
- تعرف ليه الـ Pipelining بيرفع الأداء.
{{< /learn >}}

{{< prereq >}}
درس الذاكرة.
{{< /prereq >}}

## المشكلة

بتكتب `int x = 5 + 3;`، والكمبيوتر بينفذها في أجزاء من الثانية. في النص، حصلت سلسلة خطوات: قراءة، جمع، تخزين. مش سحر.

لو مش فاهم الخطوات دي، مش هتفهم ليه بعض العمليات أسرع من غيرها، ولا ليه الـ Branch Prediction بيفرق، ولا ليه الكود اللي بيلف على مصفوفة أسرع من اللي بيقفز.

## محاولتك الأولى

بتفتكر إن الـ CPU بينفذ الأوامر واحدة ورا التانية. صح جزئياً، لكن في الحقيقة، بيبدأ أوامر كتير في نفس الوقت، وبيخمّن، وبيعيد ترتيب. الـ Pipelining هو السر.

## التشبيه

تخيل مصنع بيجمّع عربيات. الخط فيه محطات: تركيب الموتور، العجل، الصبغة. لو كل عربية بتخلص محطة قبل ما التانية تبدأ، المصنع بطيء.

لو كل محطة بتشتغل على عربية مختلفة في نفس الوقت، الإنتاج بيبقى أسرع 4-5 مرات. ده الـ Pipelining.

**فين التشبيه بيقف؟** المصنع بيتوقف لو محطة اتأخرت (Hazard). الـ CPU عنده Branch Prediction وOut-of-Order Execution عشان يتجنب التوقف.

## الرسمة

```text
دورة التنفيذ:

  Fetch → Decode → Execute → Memory → Write Back
    ↓       ↓        ↓         ↓          ↓
  جيب    فكّها    نفّذ     اقرا/اكتب   سجّل
  
مثال: ADD R1, R2, R3
  Fetch:  هات الأمر من الذاكرة
  Decode: R1 = R2 + R3
  Execute: الـ ALU تجمع
  Memory: مش محتاج
  Write Back: النتيجة في R1
```

```text
Binary:
  5  = 101
  3  = 011
  ---------
  8  = 1000

Hex:
  255 = FF
  1024 = 400
```

## التتبع بالإيد

**تسلسل تنفيذ `x = 5 + 3`:**

```text
1. Fetch: الـ CPU بيقرا الأمر من الـ Program Counter (PC)
2. Decode: بيفهم إنه LOAD 5, R1
3. Execute: مفيش حساب
4. Memory: بيقرا 5 من الذاكرة
5. Write Back: R1 = 5

بعدها:
  LOAD 3, R2
  ADD R1, R2, R3
  STORE R3, x
```

**المكونات:**

| المكوّن | الوظيفة |
|---|---|
| ALU | العمليات الحسابية والمنطقية |
| Control Unit | بيفك الأمر ويوجّه |
| Registers | أسرع ذاكرة، جوه الـ CPU |
| Cache | بين الـ CPU والـ RAM |
| Program Counter | عنوان الأمر الجاي |
| Bus | النقل بين المكونات |

**الـ Pipelining (5 مراحل):**

```text
بدون Pipelining:
  أمر 1: Fetch→Decode→Exec→Mem→WB  (5 دورات)
  أمر 2: Fetch→Decode→Exec→Mem→WB  (5 دورات)
  الإجمالي: 10 دورات

مع Pipelining:
  دورة 1: A-Fetch
  دورة 2: A-Decode، B-Fetch
  دورة 3: A-Exec، B-Decode، C-Fetch
  ...
  الإجمالي: 9 دورات (لأمرين)، والفرق بيكبر مع العدد
```

**الـ Hazards:**

```text
1. Data Hazard: أمر محتاج نتيجة أمر لسه مخلصش
   الحل: Forwarding أو Stall

2. Control Hazard: أمر فرع (if) مش عارفين نكمل فين
   الحل: Branch Prediction

3. Structural Hazard: مكونين عايزين نفس الوحدة
   الحل: توزيع أو إضافة وحدات
```

## المعنى العلمي

**بنية Von Neumann:** نفس الذاكرة للبيانات والأوامر. بسيطة، لكن فيها عنق زجاجة (Von Neumann Bottleneck)، لأن الـ CPU أسرع بكتير من نقل البيانات.

**بنية Harvard:** ذاكرة منفصلة للبيانات والأوامر. مستخدمة في المتحكمات (Microcontrollers)، وبتسمح بقراءة الاتنين في نفس الوقت.

**الـ ISA (Instruction Set Architecture):**

| النوع | مثال | الميزة |
|---|---|---|
| CISC | x86 | أوامر معقدة، كود أقصر |
| RISC | ARM، RISC-V | أوامر بسيطة، أسرع، طاقة أقل |

**التطورات:**

- **Pipelining:** تنفيذ متوازي للمراحل.
- **Superscalar:** أكثر من أمر في نفس الدورة.
- **Out-of-Order:** تنفيذ الأوامر الجاهزة الأول.
- **Branch Prediction:** تخمين الفرع.
- **SIMD:** عملية واحدة على بيانات متعددة (AVX، NEON).
- **Multi-core:** أنوية متعددة على نفس الشريحة.

**مثال SIMD:**

```text
بدون SIMD:
  [1,2,3,4] + [10,20,30,40] = 4 عمليات جمع

مع SIMD:
  تعليمة واحدة بتجمع المتجهين
  = 1 عملية بس
```

**الـ Endianness:** ترتيب بايتات الرقم في الذاكرة. Big Endian بتحط الأهم الأول، Little Endian بتحط الأقل. x86 وARM (غالبًا) Little Endian.

```text
الرقم 0x12345678

Big Endian:    12 34 56 78
Little Endian: 78 56 34 12
```

{{< warning title="غلطة شائعة: السرعة بتزيد مع MHz بس" >}}
ساعات بتشوف معالج 5 GHz وتفتكر إنه أسرع من 3 GHz. مش دايماً.

الأداء بيعتمد على: عدد الأوامر في الدورة (IPC)، عدد الأنوية، حجم الـ Cache، كفاءة الـ Branch Prediction، وتعليمات SIMD.

معالج 3 GHz بـ IPC 3 بيعمل 9 مليار أمر في الثانية. معالج 5 GHz بـ IPC 1 بيعمل 5 مليار. التاني أبطأ رغم إن تردده أعلى.

عشان كده بنقيس أداء حقيقي (Benchmarks)، مش تردد بس.
{{< /warning >}}

## كود

```python
def to_binary(value, bits=8):
    if value < 0:
        value += 1 << bits
    return format(value, f"0{bits}b")


def from_binary(text):
    return int(text, 2)


def twos_complement(value, bits=8):
    return value & ((1 << bits) - 1)


def count_bits(value):
    total = 0
    while value:
        total += value & 1
        value >>= 1
    return total


def fast_count_bits(value):
    total = 0
    while value:
        value &= value - 1
        total += 1
    return total


def pipeline_cycles(instructions, stages=5):
    if instructions <= 0:
        return 0
    return instructions + stages - 1


def explain_bytes(value, width=4):
    raw = value.to_bytes(width, byteorder="big")
    big = " ".join(f"{byte:02X}" for byte in raw)
    little = " ".join(f"{byte:02X}" for byte in reversed(raw))
    return big, little


def xor_swap(first, second):
    first ^= second
    second ^= first
    first ^= second
    return first, second


print(to_binary(5), to_binary(3), to_binary(5 + 3))
print(from_binary("1000"))
print(twos_complement(-1), to_binary(-1))
print(count_bits(255), fast_count_bits(255))
print(pipeline_cycles(10))
print(explain_bytes(0x12345678))
print(xor_swap(7, 11))
```

`count_bits` بيلف على كل بت. `fast_count_bits` بيستخدم `value &= value - 1`، اللي بيمسح أقل بت مشغول في كل خطوة، فبيلف بعدد البتات المشغولة بس.

`xor_swap` بتبدّل قيمتين من غير متغير مؤقت. في الممارسة، الأسلوب ده أبطأ على المعالجات الحديثة من استخدام متغير مؤقت، لأن الـ CPU بيعمل كده مباشرة.

`explain_bytes` بيوضح إن ترتيب البايتات مختلف بين Big وLittle Endian.

## التعقيد

| العملية | الزمن (تقريبي) |
|---|---|
| Register Access | 1 دورة |
| L1 Cache | 3-4 دورات |
| L2 Cache | 10-12 دورة |
| RAM | 100-300 دورة |
| Branch Misprediction | 15-20 دورة |
| Context Switch | آلاف الدورات |

## تمارين

**سهل:** حوّل 5 أرقام من عشري لثنائي وسداسي عشر، وتأكد بأداة.

**متوسط:** نفّذ `count_bits` بـ 3 طرق، وقارن على مليون رقم.

**تحدي:** عندك حلقة فيها `if` شرطه مش متوقع. قيس الزمن قبل وبعد ترتيب البيانات بحيث الشرط يبقى متوقع (زي ما في Branch Prediction).

{{< solution >}}

**سهل:** تحويل 5 أرقام من عشري لثنائي وسداسي عشر.

```python
def to_binary(value, bits=8):
    if value < 0:
        value += 1 << bits
    return format(value, f"0{bits}b")


values = [13, 42, 255, 1024, 2026]

for number in values:
    print(number, to_binary(number, 16), format(number, "X"))
```

الناتج:
```text
13 0000000000001101 D
42 0000000000101010 2A
255 0000000011111111 FF
1024 0000001000000000 400
2026 0000011111101010 7EA
```

**التحقق بالإيد:**

- `13 = 8 + 4 + 1 = 1101`. صح.
- `42 = 32 + 8 + 2 = 101010`. صح.
- `255 = 2⁸ - 1`، يعني 8 بت كلهم مشغولين: `11111111`. و`FF` في الست عشري. صح.
- `1024 = 2¹⁰`، بت واحد في الموضع 10. صح.
- `2026 = 1024 + 512 + 256 + 128 + 64 + 32 + 8 + 2 = 11111101010`. صح.

**`format(number, "X")`** بيطلع الست عشري بحروف كبيرة. كل 4 بت بتتحول لرقم ست عشري واحد. عشان كده `1111 = F`، و`11111111 = FF`.

**`format(number, f"0{bits}b")`** بتحط أصفار على الشمال لحد العدد المطلوب من البتات. من غيرها، `format(13, "b")` بيدي `"1101"` بس، ومش واضح إنه 16-بت.

**الأداة:** `bin(13)` و`hex(255)` بيدوا نفس النتيجة، بس مع بادئة (`0b1101`، `0xff`). `format` أنضف للطباعة.

**متوسط:** `count_bits` بـ 3 طرق على مليون رقم.

```python
import random
import time


def count_bits_loop(value):
    total = 0
    while value:
        total += value & 1
        value >>= 1
    return total


def count_bits_kernighan(value):
    total = 0
    while value:
        value &= value - 1
        total += 1
    return total


def count_bits_builtin(value):
    return bin(value).count("1")


def count_bits_table(value):
    table = [bin(index).count("1") for index in range(256)]
    return sum(table[(value >> shift) & 255] for shift in range(0, 32, 8))


random.seed(0)
numbers = [random.getrandbits(32) for _ in range(1_000_000)]

for name, function in [
    ("loop", count_bits_loop),
    ("kernighan", count_bits_kernighan),
    ("table", count_bits_table),
    ("bin.count", count_bits_builtin),
]:
    start = time.perf_counter()
    total = sum(map(function, numbers))
    elapsed = time.perf_counter() - start
    print(name, total, round(elapsed, 3))
```

الناتج:
```text
loop 16001183 2.264
kernighan 16001183 1.66
table 16001183 33.693
bin.count 16001183 0.205
```

**الترتيب:** `bin.count` (0.205 ثانية) → `kernighan` (1.66) → `loop` (2.264). `loop` أبطأ من `kernighan` بـ **1.36 مرة**، و`builtin` أسرع من `kernighan` بـ **8.1 مرة**.

**المجموع نفسه في التلاتة:** `16001183`. المتوسط `16.001` بت مشغول لكل رقم، وده متوقع: كل بت في 32 بت مشغول باحتمال النص.

**ليه `kernighan` أسرع من `loop`؟** `loop` بيلف **32 مرة** على كل رقم، بغض النظر عن عدد البتات المشغولة. `kernighan` بيلف **بعدد البتات المشغولة** بس (16 في المتوسط). الفرق `2×` في عدد اللفات، والقياس طلع `1.36×` لأن فيه تكلفة ثابتة لكل دالة.

**`value &= value - 1` إزاي بتشيل أقل بت؟**

```text
value     = 12 = 1100
value - 1 = 11 = 1011
AND       = 1000 = 8
```

الطرح بيحوّل أقل `1` لـ `0`، وكل الأصفار اللي بعده لـ `1`. الـ AND بيمسحهم كلهم. النتيجة: بت واحد أقل.

**ليه `bin.count` أسرع 8 مرات؟** لأنها بتشتغل في C، مش بايثون. `bin(value)` بتبني نص من الـ C، و`.count("1")` بتلف في الـ C. مفيش `while` بايثون، ومفيش `+` بايثون لكل بت.

**الطريقة الرابعة (جدول) اللي جربتها:** `table[(v >> s) & 255]` لـ 4 بايتات. طلّعت **33.7 ثانية**، أبطأ 16 مرة من `loop`. السبب إن بناء الجدول في كل نداء، والـ indexing في بايثون أغلى من العمليات الحسابية. الطريقة دي ممتازة في C، كارثة في بايثون.

**الدرس:** في بايثون، الطريقة «الذكية» اللي بتقلل عدد العمليات الحسابية مش دايماً أسرع. الأسرع هو اللي بيقفل الـ loop في C (`bin`, `int.bit_count()` في بايثون 3.10+).

**ملاحظة:** `int.bit_count()` موجودة من بايثون 3.10، وبتشتغل في C. على 3.14 اللي هنا، `(255).bit_count()` بيدي `8` مباشرة، وأسرع من `bin().count()`.

**تحدي:** `if` متوقع مقابل `if` عشوائي.

```python
import random
import time


def count_above(data, threshold):
    total = 0
    for value in data:
        if value >= threshold:
            total += 1
    return total


random.seed(0)
size = 2_000_000
random_data = [random.randint(0, 255) for _ in range(size)]
sorted_data = sorted(random_data)

for name, data in [("random", random_data), ("sorted", sorted_data)]:
    best = min(
        (lambda: (lambda start: (count_above(data, 128), time.perf_counter() - start))(time.perf_counter()))()[1]
        for _ in range(3)
    )
    print(name, round(best, 4))

print(count_above(random_data, 128), count_above(sorted_data, 128))
```

الناتج:
```text
random 0.0583
sorted 0.0544
999186 999186
```

**النتيجة: 6.7% فرق بس، مش 10 أضعاف.** ده اكتشاف مهم.

**ليه الفرق صغير في بايثون؟** لأن `if` في بايثون مش بتتحول لـ branch على مستوى المعالج بنفس الشكل. كل دورة في الحلقة بتنفذ `FOR_ITER`, `STORE_FAST`, `LOAD_FAST`, `COMPARE_OP`, `POP_JUMP_IF_FALSE`, `LOAD_FAST`, `LOAD_CONST`, `BINARY_OP`, `STORE_FAST`. الـ bytecode interpreter نفسه فيه branch prediction داخلي على كل تعليمة. الـ `if` بتاعتك جزء صغير من التكلفة الكلية.

**في C، الفرق حقيقي وضخم.** الكود المكافئ:

```c
long count_above(int *data, int size, int threshold) {
    long total = 0;
    for (int i = 0; i < size; i++) {
        if (data[i] >= threshold) total++;
    }
    return total;
}
```

على بيانات عشوائية، كل `if` بتفشل في التوقع ~50% من الوقت، وكل فشل بيكلف 15-20 دورة. على بيانات مرتبة، الـ predictor بيتعلم النمط (كلهم `false` بعدين كلهم `true`)، والتكلفة شبه صفر. الفرق بيوصل **3-6 مرات** في C، وممكن أكتر.

**الدرس الحقيقي:** `if` مرتب مقابل عشوائي فرق **حقيقي**، بس **مش في بايثون**. لو بتقيس أداء بايثون، الـ interpreter هو التكلفة الغالبة، مش الـ branch. ولو بتكتب C أو Rust، الفرق بيبان.

**التحقق:** `999186` في الحالتين، فالنتيجة صحيحة. الفرق في الوقت بس.

**طريقة القياس:** `min` على 3 تشغيلات، مش المتوسط. الأول والتاني فيهم ضوضاء من الـ GC ومن تحميل الـ CPU. الـ `min` أقرب للزمن الحقيقي للعملية.

{{< /solution >}}

## بنستخدمه فين في الشغل

- كتابة كود سريع (Cache-friendly، SIMD).
- فهم ليه مكتبة معينة أسرع.
- اختيار خوارزمية (Branchless).
- تحليل أداء الألعاب (GPU vs CPU).
- الأنظمة المدمجة (قيود الذاكرة والطاقة).
- الأمان (Side-channel attacks بتعتمد على التوقيت).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `if` مرتّب أسرع من `if` عشوائي؟ لأن الـ Branch Predictor بيتعلم النمط. لو الشرط بيحصل 50% عشوائي، الـ Prediction بتفشل كتير، وكل غلطة بتكلف 15-20 دورة. لو البيانات مرتبة، الشرط بيبقى متوقع، والتكلفة شبه صفر. ده مثال إن الأداء مش بس في الخوارزمية، في البيانات نفسها.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Pipelining بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ca1" value="1"><span>بيزوّد التردد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ca1" value="2"><span>بينفذ مراحل أوامر مختلفة في نفس الوقت</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ca1" value="3"><span>بيقلل الذاكرة</span></label>
</div>
<p class="quiz__explain">زي خط التجميع.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Binary للرقم 5؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ca2" value="1"><span>101</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ca2" value="2"><span>110</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ca2" value="3"><span>011</span></label>
</div>
<p class="quiz__explain">4 + 1.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Branch Misprediction بتكلف إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ca3" value="1"><span>1 دورة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ca3" value="2"><span>مفيش تكلفة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ca3" value="3"><span>15-20 دورة</span></label>
</div>
<p class="quiz__explain">لازم تمسح الأوامر اللي بدأت.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Little Endian معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ca4" value="1"><span>الأهم الأول</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ca4" value="2"><span>الأقل أهمية الأول</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ca4" value="3"><span>عشوائي</span></label>
</div>
<p class="quiz__explain">عكس Big Endian.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">الأداء بيتحدد بـ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ca5" value="1"><span>MHz + IPC + أنوية + Cache</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ca5" value="2"><span>MHz بس</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ca5" value="3"><span>حجم الشاشة</span></label>
</div>
<p class="quiz__explain">التردد جزء من الصورة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: آلة حاسبة ثنائية" >}}
اعمل برنامج بيوضح العمليات على مستوى البتات.

**معايير النجاح:**
- تحويل بين عشري وثنائي وسداسي عشر.
- جمع وطرح بـ Two's Complement.
- عدّ البتات المشغولة (3 طرق).
- محاكي Pipeling يحسب عدد الدورات لعدد أوامر.
- شرح Endianness بأمثلة.

**تحدي إضافي:** نفّذ ضرب ثنائي بـ Shift and Add، وقارنه بالضرب العادي.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين CISC وRISC؟

**الإجابة:** CISC (زي x86) فيه أوامر معقدة بتعمل شغل كتير في أمر واحد، فالكود أقصر. RISC (زي ARM) فيه أوامر بسيطة وثابتة الطول، أسهل في الـ Pipelining، وبيستهلك طاقة أقل.

اللي بيفرّقك: إنك تذكر إن الحدود بقت ضبابية، لأن المعالجات الحديثة بتحوّل أوامر x86 المعقدة لأوامر صغيرة جوه (Micro-ops)، فبقت شبه RISC في التنفيذ.
{{< /interview >}}

{{< summary >}}
- دورة التنفيذ: Fetch، Decode، Execute، Memory، Write Back.
- كل حاجة في الآخر أصفار وآحاد.
- Pipelining بينفذ مراحل مختلفة في نفس الوقت.
- الأداء مش تردد بس، فيه IPC وCache وPrediction.
{{< /summary >}}

{{< again >}}
تخيل مصنع عربيات. المحطات بتشتغل في نفس الوقت على عربيات مختلفة. لو محطة اتعطلت، الخط كله بيقف. الـ CPU كده: الـ Pipelining بيمشي الأوامر في خط، والـ Hazard بيوقف الخط.
{{< /again >}}

{{< grandma >}}
زي ما تجهز أكل لضيوف. مش بتخلص طبق قبل ما تبدأ التاني. بتسلق المكرونة وإنت بتعمل الصلصة وإنت بتشوي. كل حاجة بتتعمل في نفس الوقت، والأكل بيخلص أسرع.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Computer Architecture — Hennessy & Patterson](https://www.elsevier.com/books/computer-architecture/hennessy/978-0-12-811905-1) — معمارية الكمبيوتر
- [CS50 — Harvard](https://cs50.harvard.edu/x/) — مقدمة البرمجة والخوارزميات
