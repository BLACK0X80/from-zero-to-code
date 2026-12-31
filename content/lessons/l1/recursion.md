---
title: "الاستدعاء الذاتي: دالة بتنادي نفسها"
level: "L1"
weight: 11
date: 2026-12-30
tags: ["python"]
description: "الـ Recursion مش سحر، هي دالة بتنادي نفسها على مشكلة أصغر. وهنا بتتعلم تكتبها وتوقفها صح."
reviewed: false
---

{{< learn >}}
- تكتب دالة بتستدعي نفسها.
- تفهم الحالة الأساسية (Base Case) وليه من غيرها بينفجر البرنامج.
- تتتبع النداءات بـ Call Stack.
- تعرف إمتى تستخدم Recursion وإمتى تستخدم Loop.
{{< /learn >}}

{{< prereq >}}
درس الدوال ودرس Scope.
{{< /prereq >}}

## المشكلة

عايز تحسب مضروب رقم (Factorial): `5! = 5 × 4 × 3 × 2 × 1`.

بتكتب لفة، وبتشتغل. بس بعدها بتقابل مسألة شجرة، أو مجلد جواه مجلدات، أو بحث في هيكل متداخل. اللفة بتبقى معقدة جداً، والكود بيبقى مش مقروء.

## محاولتك الأولى

بتكتب دالة بتنادي نفسها وتنسى حالة التوقف:

```python
def fact(n):
    return n * fact(n - 1)
```

ندتها بـ `fact(5)`، وحصل `RecursionError: maximum recursion depth exceeded`.

السبب: مفيش حالة بتوقف. الدالة بتفضل تنادي نفسها لحد ما بايثون يقفها عند حد أقصى (حوالي 1000 نداء).

## التشبيه

تخيل إنك واقف في طابور طويل، وعايز تعرف رقمك. بتسأل اللي قدامك «إنت رقم كام؟»، وهو بيسأل اللي قدامه، وهكذا لحد أول واحد في الطابور.

أول واحد بيقول «أنا 1». وكل واحد بيرجع لللي وراه ويقول «أنا رقمه + 1». لما الإجابة ترجعلك، إنت عرفت رقمك.

**فين التشبيه بيقف؟** الطابور ليه أول. لو مفيش أول، الأسئلة هتفضل رايحة ومفيش إجابة هترجع. ده بالظبط الـ Base Case.

## الرسمة

```text
fact(4)
  4 * fact(3)
        3 * fact(2)
              2 * fact(1)
                    1        <- base case
              = 2 * 1 = 2
         = 3 * 2 = 6
   = 4 * 6 = 24
```

النداءات بتتكدس لتحت، والقيم بترجع لفوق. الجزء اللي بيتكدس اسمه **Call Stack**.

## التتبع بالإيد

```python
def fact(n):
    if n <= 1:
        return 1
    return n * fact(n - 1)

print(fact(4))
```

| الخطوة | النداء | بيرجع |
|---|---|---|
| 1 | fact(4) | 4 × fact(3) |
| 2 | fact(3) | 3 × fact(2) |
| 3 | fact(2) | 2 × fact(1) |
| 4 | fact(1) | 1 |
| 5 | رجوع | 2×1=2 |
| 6 | رجوع | 3×2=6 |
| 7 | رجوع | 4×6=24 |

**مثال تاني: مجموع قائمة.**

```python
def total(items):
    if not items:
        return 0
    return items[0] + total(items[1:])
```

| النداء | بيرجع |
|---|---|
| total([1,2,3]) | 1 + total([2,3]) |
| total([2,3]) | 2 + total([3]) |
| total([3]) | 3 + total([]) |
| total([]) | 0 |

الناتج 6.

ملاحظة: `items[1:]` بتعمل قائمة جديدة كل مرة، فده **O(n²)** في المساحة. في بايثون الأفضل تستخدم فهرس أو لفة.

{{< fade name="recursion-factorial" />}}

## المعنى العلمي

كل نداء دالة بيتحط في الـ **Call Stack**، وهو جزء من الذاكرة. كل نداء بياخد إطار (Frame) فيه المتغيرات المحلية ومكان الرجوع.

بايثون عنده حد أقصى للعمق (عادة 1000). تقدر تغيّره بـ `sys.setrecursionlimit`، بس ده مش حل حقيقي لأن الذاكرة الفعلية محدودة.

في بعض اللغات، الـ **Tail Recursion** بيتحول للفة تلقائياً (Tail Call Optimization)، فمفيش مشكلة عمق. بايثون مش بيعمل كده، عشان كده Recursion العميق في بايثون خطر.

{{< warning title="خد بالك: RecursionError" >}}
`RecursionError` مش معناه إن الكود غلط بالضرورة، ممكن يكون المدخل كبير.

لو عندك شجرة بمليون عنصر، الحل مش زيادة الحد الأقصى، الحل إنك تحوّل لـ Iterative باستخدام Stack يدوي:

```python
def fact_iter(n):
    result = 1
    for i in range(2, n + 1):
        result = result * i
    return result
```

ده بيكلف O(1) ذاكرة إضافية، مقابل O(n) في Recursion.
{{< /warning >}}

## كود

```python
def fact(n):
    if n < 0:
        raise ValueError("مفيش مضروب لرقم سالب")
    if n <= 1:
        return 1
    return n * fact(n - 1)


def fib(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib(n - 1, memo) + fib(n - 2, memo)
    return memo[n]


print(fact(5))
print(fib(30))
```

`fib` العادي بيكلف **O(2ⁿ)** لأن كل نداء بيعيد حساب نفس القيم. مع `memo` (تخزين النتائج) بقى **O(n)**. ده أول لقاء مع **Memoization**، وهنشرحه بالتفصيل في DP.

{{< trace name="recursion-factorial" />}}

{{< trace name="recursion-fib" />}}

## التعقيد

| الحالة | الوقت | المساحة |
|---|---|---|
| `fact(n)` | O(n) | O(n) بسبب الـ Stack |
| `fib(n)` بدون memo | O(2ⁿ) | O(n) |
| `fib(n)` مع memo | O(n) | O(n) |
| مجموع قائمة بـ slicing | O(n²) | O(n²) |

{{< parsons name="l1-recursion-factorial" />}}

## تمارين

**سهل:** اكتب دالة Recursive بتحسب مجموع الأرقام من 1 لـ n.

**متوسط:** اكتب دالة Recursive بتعكس نص.

**تحدي:** اكتب دالة Recursive بتحسب عدد الملفات في مجلد جواه مجلدات (تقدر تفترض بنية قواميس).

{{< solution >}}

**سهل:**

```python
def total(number):
    if number <= 0:
        return 0
    return number + total(number - 1)


print(total(10))
print(total(100))
```

الناتج `55` و`5050`.

تحقق: مجموع 1 لـ 10 = 55، ومجموع 1 لـ 100 = 5050 (القاعدة `n(n+1)/2`). الرقمين متطابقين.

الحالة الأساسية `number <= 0` هي اللي بتوقف العودية. من غيرها، الدالة هتفضل تنادي نفسها لحد ما الذاكرة تخلص وتطلع `RecursionError`.

لاحظ إن بايثون حدها الافتراضي 1000 مستوى عودية (`sys.getrecursionlimit()`). جربت `total(1000)` عليه فطلع `RecursionError`، مش `500500`. السبب إن كل نداء بياخد مستوى، والدالة بتحتاج مستويات زيادة فوق الـ 1000. `total(990)` عدّى ورجع `490545`. فالقاعدة `n(n+1)/2` هي الحل الصح لهذا النوع من المسائل، والعودية هنا للتعليم بس.

**متوسط:**

```python
def reverse(text):
    if len(text) <= 1:
        return text
    return reverse(text[1:]) + text[0]


print(reverse("مرحبا"))
print(reverse("abc"))
print(reverse(""))
```

الناتج `ابحرم` و`cba` وسلسلة فاضية.

تحقق: عكس "مرحبا" هو "ابحرم". الفكرة إنك تشيل أول حرف، تعكس الباقي، وتلزق الحرف في الآخر. كل نداء بيقصّر النص بحرف، فبتوصل للحالة الأساسية لما يفضل حرف واحد أو صفر.

`text[1:]` بتعمل نسخة جديدة من النص في كل نداء. لنص طويل، ده بيكلف وقت وذاكرة `O(n²)`. الطريقة التكرارية `text[::-1]` بتعملها في `O(n)`.

**تحدي:**

```python
def count_files(node):
    if not isinstance(node, dict):
        return 0

    total = 0
    for key, value in node.items():
        if isinstance(value, dict):
            total += count_files(value)
        else:
            total += 1
    return total


tree = {
    "main.py": 1,
    "src": {
        "utils.py": 1,
        "lib": {
            "a.py": 1,
            "b.py": 1,
        },
    },
    "tests": {
        "test_main.py": 1,
    },
}

print(count_files(tree))
```

الناتج `5`.

العدّ: `main.py` (1) + `src/utils.py` (1) + `src/lib/a.py` (1) + `src/lib/b.py` (1) + `tests/test_main.py` (1) = 5.

الفكرة: الدالة بتلف على عناصر القاموس. لو القيمة قاموس، ده مجلد فبتنادي نفسها عليه. لو مش قاموس، ده ملف فبتزود واحد. ده **Recursive traversal**، وده نفس اللي بيحصل في `os.walk`.

فيه نقطة مهمة: `isinstance(value, dict)` بتفرّق المجلد من الملف. في الواقع الحقيقي، الملفات مش بتبقى قاموس، فبتستخدم `Path.is_dir()` بدلها.

حالة خطر: لو فيه رابط دائري (folder جواه نفس الـ folder)، العودية مش هتخلص. في الأنظمة الحقيقية بتحدد عمق أقصى أو تتبع المسارات المزارة.

{{< /solution >}}

## جرّب بنفسك

{{< game name="recursion" title="شوف الـ Call Stack بعينك" >}}
كل خطوة بتضيف إطار جديد فوق، ولما توصل للحالة الأساسية الإطارات بتبدأ تتقفل واحد ورا التاني.
{{< /game >}}

## بنستخدمه فين في الشغل

- المرور على الأشجار (شجرة الملفات، DOM، شجرة البحث).
- Divide and Conquer زي Merge Sort.
- تحليل النصوص المتداخلة (JSON، تعبيرات رياضية).
- Backtracking في حل الألغاز.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Recursion أنضف في الأشجار؟ لأن الشجرة نفسها معرّفة بشكل متكرر: عقدة، وكل عقدة ليها أبناء شبهها. لما الكود يتبع شكل البيانات، بيبقى أقصر وأوضح. اللفة بتخليك تدير Stack بإيدك، وده شغل زيادة.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">إيه اللي بيحصل لو نسيت الـ Base Case؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rc1" value="1"><span>بيرجع 0</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rc1" value="2"><span>RecursionError</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rc1" value="3"><span>بيشتغل عادي</span></label>
</div>
<p class="quiz__explain">النداءات بتفضل تتكدس لحد الحد الأقصى.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`fib` بدون memo، تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rc2" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rc2" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rc2" value="3"><span>O(2ⁿ)</span></label>
</div>
<p class="quiz__explain">كل نداء بيعيد حساب نفس القيم مرتين.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">بايثون بيعمل Tail Call Optimization؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rc3" value="1"><span>لأ، عشان كده Recursion العميق خطر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rc3" value="2"><span>أيوه دايماً</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rc3" value="3"><span>أيوه لو استخدمت return</span></label>
</div>
<p class="quiz__explain">بايثون مش بيعملها، فكل نداء بياخد إطار.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Recursion على قائمة بـ slicing، مساحته؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rc4" value="1"><span>O(1)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rc4" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rc4" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">كل slice بيعمل قائمة جديدة بحجم أصغر.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إمتى Recursion أنضف من Loop؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rc5" value="1"><span>لما البيانات متداخلة زي الشجر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rc5" value="2"><span>لما تحتاج سرعة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rc5" value="3"><span>لما البيانات قائمة أرقام</span></label>
</div>
<p class="quiz__explain">الكود بيتبع شكل البيانات.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مستكشف مجلدات" >}}
اكتب دالة Recursive بتطبع شجرة مجلدات من قاموس متداخل.

**معايير النجاح:**
- كل مستوى بيتطبع بمسافة زيادة.
- بتطبع عدد الملفات الكلي في الآخر.
- بتتعامل مع مجلد فاضي.
- بتوقف عند عمق معين لو حددته.

**تحدي إضافي:** خليها ترجع قائمة بكل المسارات الكاملة للملفات.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه مشكلة Recursion في بايثون؟

**الإجابة:** كل نداء بياخد إطار في الـ Stack، وبايثون عنده حد أقصى للعمق، ومش بيعمل Tail Call Optimization. فالمدخلات الكبيرة بتعمل `RecursionError` أو تستهلك ذاكرة كتير.

اللي بيفرّقك: إنك تقول إن الحل مش زيادة الحد الأقصى، الحل تحويلها لـ Iterative أو استخدام Memoization لو المشكلة تكرار حسابات.
{{< /interview >}}

{{< summary >}}
- Recursion = حالة أساسية + خطوة بتصغّر المشكلة.
- كل نداء بياخد إطار في الـ Call Stack.
- fib بدون memo = O(2ⁿ)، مع memo = O(n).
- بايثون مابيعملش Tail Call Optimization.
{{< /summary >}}

{{< again >}}
تخيل إنك بتفك صندوق جواه صندوق جواه صندوق. كل مرة بتفتح صندوق، بتعمل نفس الحركة. لما توصل لصندوق فاضي، بتبدأ تقفلهم واحد ورا التاني. الصندوق الفاضي هو الـ Base Case.
{{< /again >}}

{{< grandma >}}
زي ما تسأل جارك عن رقم شقة حد، وهو يسأل جاره، وهكذا. لازم يكون فيه واحد يعرف الإجابة، وإلا الكل هيفضل يسأل ومحدش هيرد.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
