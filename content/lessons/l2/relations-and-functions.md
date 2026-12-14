---
title: "العلاقات والدوال"
level: "L2"
weight: 5
date: 2026-12-09
tags: ["math"]
description: "الدالة هي آلة: بتاخد مدخل، بتطلع مخرج واحد بس. العلاقة أوسع: بتسمح بأكتر من مخرج. الفرق ده بيحدد إمتى الكود بتاعك دالة فعلاً."
reviewed: false
---

{{< learn >}}
- تفرّق بين العلاقة والدالة.
- تفهم المدى والمجال (Domain وRange).
- تعرف الدالة العكسية وإمتى تكون موجودة.
- تفهم التركيب (Composition) وربطه بالكود.
{{< /learn >}}

{{< prereq >}}
درس المجموعات.
{{< /prereq >}}

## المشكلة

عندك دالة في الكود بترجع قيمة مختلفة في كل مرة بتتنادى بنفس المدخل:

```python
def get_time():
    return datetime.now()
```

هل دي دالة في المعنى الرياضي؟ لأ. نفس المدخل (مفيش)، ومخرجات مختلفة.

الفرق ده مهم، لأنه بيحدد إمتى تقدر تختبر الكود، وإمتى تقدر تعتمد على نتيجته.

## محاولتك الأولى

بتفتكر إن أي `def` في بايثون هي دالة رياضية. مش دايماً. الدالة الرياضية لازم ترجع مخرج واحد لكل مدخل، ودايماً نفس المخرج.

## التشبيه

الدالة زي ماكينة عصير: تحط برتقانة، تطلع عصير برتقان. نفس البرتقانة كل مرة، نفس العصير.

العلاقة زي سوق: ممكن شخص يشتري من أكتر من محل. مش مخرج واحد لكل مدخل.

**فين التشبيه بيقف؟** الماكينة ممكن تتكسر. الدالة الرياضية مابتتكسرش، هي علاقة ثابتة.

## الرسمة

```text
دالة:  لكل x في A، فيه y واحد بس في B

    A          B
    1  ------> a
    2  ------> b
    3  ------> b     (مسموح: عنصرين لنفس المخرج)

علاقة (مش دالة):
    1  ------> a
    1  ------> b     (ممنوع في الدالة)
```

## التتبع بالإيد

**دالة:** `f(x) = x²`.

| x | f(x) |
|---|---|
| -2 | 4 |
| -1 | 1 |
| 0 | 0 |
| 1 | 1 |
| 2 | 4 |

لاحظ إن `f(-2) = f(2) = 4`. ده مش مشكلة، الدالة مسموح إن عنصرين يدّوا نفس المخرج. الممنوع إن مدخل واحد يدّي مخرجين.

**المجال والمدى:**

| المصطلح | المعنى | مثال لـ `f(x)=√x` |
|---|---|---|
| المجال (Domain) | المدخلات المسموحة | x ≥ 0 |
| المدى (Range) | المخرجات الممكنة | y ≥ 0 |

في الكود، المجال هو اللي بتحققه في أول الدالة:

```python
def sqrt_safe(x):
    if x < 0:
        raise ValueError("مفيش جذر حقيقي لعدد سالب")
    return math.sqrt(x)
```

**الدالة العكسية:** بتشتغل لو الدالة **واحد لواحد** (Injective)، يعني كل مخرج جاي من مدخل واحد بس.

`f(x) = x²` مش واحد لواحد على كل الأعداد، لأن `f(-2)=f(2)`. لكن على الأعداد الموجبة بس، هي واحد لواحد، وعكسها `√x`.

**التركيب:** `(f ∘ g)(x) = f(g(x))`. في الكود ده `f(g(x))` بالظبط.

## المعنى العلمي

**العلاقة** هي مجموعة من الأزواج المرتبة. `R = {(1,a), (2,b), (1,c)}` علاقة.

**الدالة** هي علاقة بشرط: مفيش زوجين لهم نفس العنصر الأول واختلاف في التاني.

في البرمجة، المفهوم ده بيظهر في **Pure Function**: دالة مالهاش آثار جانبية، وبترجع نفس النتيجة لنفس المدخل.

```python
def add(a, b):
    return a + b
```

دي pure. الاختبار سهل، والتوازي آمن، والـ Cache ممكن.

```python
counter = 0

def increment():
    global counter
    counter += 1
    return counter
```

دي مش pure، لأنها بتعتمد على حالة خارجية وبتغيّرها.

في قواعد البيانات، **Functional Dependency** هي نفس الفكرة: `A → B` معناها قيمة A بتحدد قيمة B. وده أساس التطبيع (Normalization).

{{< warning title="غلطة شائعة: mutate المدخل" >}}
```python
def add_item(items, x):
    items.append(x)
    return items
```

دي مش pure، لأنها بتعدّل المدخل. لو ندتها مرتين بنفس القائمة، النتيجة مختلفة.

```python
def add_item(items, x):
    return items + [x]
```

دي pure: بترجع قائمة جديدة، والأصل زي ما هو.

القاعدة: **الدالة النقية بتعدّل حاجة واحدة بس: نتيجتها.**
{{< /warning >}}

## كود

```python
def f(x):
    return x ** 2

def g(x):
    return x + 1

def compose(fn1, fn2):
    return lambda x: fn1(fn2(x))

h = compose(f, g)
print(h(3))

def is_injective(func, values):
    seen = {}
    for x in values:
        y = func(x)
        if y in seen and seen[y] != x:
            return False
        seen[y] = x
    return True

print(is_injective(f, range(-5, 6)))
print(is_injective(g, range(-5, 6)))
print(is_injective(lambda x: x, range(-5, 6)))
```

`compose` بتاخد دالتين وترجع دالة تالتة. ده أساس الـ Middleware والـ Decorators في بايثون.

## التعقيد

تقييم دالة بسيطة **O(1)** في العدد.

لكن دالة بتلف على المدخل، زي `is_injective`, تكلف **O(n)**.

الدوال النقية أسهل في الـ Memoization: `cache[n]` بتخزن النتيجة، فالتكرار بيبقى O(1).

## تمارين

**سهل:** عندك `f(x)=2x+3`، احسب `f(0)` و`f(5)` و`f(-1)`.

**متوسط:** حدد هل `f(x)=x³` واحد لواحد، وليه `f(x)=x²` مش كذلك على كل الأعداد.

**تحدي:** اكتب دالة بتاخد دالتين وترجع التركيب بتاعهم، وتستخدمها لبناء سلسلة تحويلات نصية (تنظيف، تحويل لحروف صغيرة، إزالة التكرار).

{{< solution >}}

**سهل:** `f(x) = 2x + 3`.

```text
f(0)  = 2×0 + 3 = 3
f(5)  = 2×5 + 3 = 13
f(-1) = 2×(-1) + 3 = 1
```

```python
def f(x):
    return 2 * x + 3


print(f(0), f(5), f(-1))
```

الناتج `3 13 1`.

**متوسط:** `f(x) = x³` واحد لواحد على الأعداد الحقيقية، لأن أي رقمين مختلفين ليهم مكعبين مختلفين. لو `a³ = b³`، يبقى `a³ - b³ = 0`، و`(a-b)(a²+ab+b²) = 0`. والتاني دايماً موجب (مش صفر)، فـ `a = b`.

`f(x) = x²` مش واحد لواحد، لأن `f(2) = 4` و`f(-2) = 4`. رقمين مختلفين بيدو نفس الناتج.

```python
def is_injective(func, domain):
    values = [func(x) for x in domain]
    return len(set(values)) == len(domain)


domain = list(range(-50, 51))
print(is_injective(lambda x: x ** 3, domain))
print(is_injective(lambda x: x ** 2, domain))
print(len({x ** 2 for x in domain}))
```

الناتج `True` و`False` و`51`.

الـ 51 مهمة: المجال فيه 101 رقم، لكن المربعات الفريدة 51 بس، لأن كل رقم موجب ليه توأم سالب بنفس المربع (`2² = (-2)²`)، و`0` لوحده.

خد بالك: `x²` واحد لواحد لو حصرت المجال في الأعداد الموجبة بس. الدالة نفسها مش واحد لواحد على كل الأعداد، بس على `x ≥ 0` بتبقى كذلك. ده بيوضح إن "واحد لواحد" خاصية للدالة **مع مجالها**، مش للصيغة لوحدها.

**تحدي:** التركيب: `(f ∘ g)(x) = f(g(x))`. الترتيب مهم، وتطبيق التحويلات بالترتيب بيعمل خط أنابيب.

```python
def compose(*functions):
    def runner(value):
        for function in functions:
            value = function(value)
        return value

    return runner


def clean(text):
    return text.strip()


def lower(text):
    return text.lower()


def remove_duplicates(text):
    return "".join(dict.fromkeys(text))


pipeline = compose(clean, lower, remove_duplicates)
print(pipeline("  AABbCC  "))
```

الناتج `abc`.

تتبع التحويلات: `"  AABbCC  "` -> `clean` -> `"AABbCC"` -> `lower` -> `"aabbcc"` -> `remove_duplicates` -> `"abc"`.

`dict.fromkeys` بتحافظ على ترتيب أول ظهور، وده اللي بيخلي الناتج `"abc"` مش `"cab"`. لو استخدمت `set`، الترتيب هيبقى عشوائي.

الترتيب مش اختياري. لو بدأت بـ `lower` قبل `clean`، النتيجة نفسها هنا، بس لو التحويلات فيها شرط (زي "اقطع أول 3 حروف")، الترتيب بيغيّر الناتج تماماً.

ميزة `compose` دي إنك بتضيف أو تشيل خطوة من غير ما تعيد كتابة الدالة. لو عايز تحط خطوة "شيل الأرقام" بين `lower` و`remove_duplicates`، بتضيفها في `compose` وخلاص.

فيه أكتر من تصميم: ممكن `compose` تشتغل من اليمين للشمال (`compose(f, g)(x) = f(g(x))`) زي الرياضيات، أو من الشمال لليمين زي الكود فوق. اختر واحدة واكتبها في التوثيق، لأن الخلط بينهم بيعمل باجات صامتة.

{{< /solution >}}

## بنستخدمه فين في الشغل

- الـ Pure Functions هي أساس الاختبار والتوازي.
- التركيب (compose) في Middleware وPipelines.
- Map وFilter في معالجة البيانات هم دوال بتاخد دوال.
- المفاتيح الأساسية في قواعد البيانات مبنية على Functional Dependency.

{{< bit state="normal" >}}
حاجة عملية: لو الدالة بتقرا من ملف أو نت أو بتغيّر متغير عام، هي مش pure. ده مش عيب، لكن لازم تعرف. اختبار الدالة النقية سهل جداً، والدالة اللي على النت محتاجة Mock.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">إيه شرط الدالة الرياضية؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rf1" value="1"><span>مدخل واحد ومخرج واحد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rf1" value="2"><span>كل مدخل ليه مخرج واحد</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rf1" value="3"><span>كل مخرج ليه مدخل واحد</span></label>
</div>
<p class="quiz__explain">المخرج الواحد لكل مدخل. العكس هو واحد لواحد.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`f(x)=x²` واحد لواحد؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rf2" value="1"><span>لأ، لأن f(-2)=f(2)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rf2" value="2"><span>أيوه</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rf2" value="3"><span>حسب المجال</span></label>
</div>
<p class="quiz__explain">على الأعداد الموجبة بس يبقى واحد لواحد.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">إيه الدالة النقية (Pure)؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rf3" value="1"><span>دالة مالهاش وسائط</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rf3" value="2"><span>دالة بترجع None</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rf3" value="3"><span>نفس المدخل = نفس المخرج، بدون آثار جانبية</span></label>
</div>
<p class="quiz__explain">دي اللي بتتختبر بسهولة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`f(g(x))` اسمه إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rf4" value="1"><span>تركيب الدوال</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rf4" value="2"><span>عكس الدالة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rf4" value="3"><span>مجال الدالة</span></label>
</div>
<p class="quiz__explain">Composition، ونفس الاسم في البرمجة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">المجال (Domain) هو إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="rf5" value="1"><span>المخرجات الممكنة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="rf5" value="2"><span>المدخلات المسموحة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="rf5" value="3"><span>حجم الدالة</span></label>
</div>
<p class="quiz__explain">والـ Range هي المخرجات.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مكتبة تحويلات" >}}
اعمل مكتبة دوال نقية للتحويلات النصية، وابني منها Pipelines.

**معايير النجاح:**
- 5 دوال نقية على الأقل (trim، lower، remove digits، إلخ).
- دالة `compose` بتاخد أكتر من دالة.
- كل دالة ليها مثال في الـ docstring.
- البرنامج بيطبق Pipeline على 3 نصوص ويطبع النتيجة.

**تحدي إضافي:** ضيف `memoize` كـ Decorator بيرجع نفس النتيجة من الذاكرة بدل الحساب.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه فايدة الدالة النقية؟

**الإجابة:** نفس المدخل بيدي نفس المخرج، ومالهاش آثار جانبية. ده بيخلي الاختبار سهل، والتوازي آمن، وMemoization ممكن.

اللي بيفرّقك: إنك تدي مثال: دالة بتحسب الضريبة pure، ودالة بتحفظ في قاعدة البيانات لأ، وده بيغيّر شكل الاختبار تماماً.
{{< /interview >}}

{{< summary >}}
- الدالة: مدخل واحد، مخرج واحد.
- واحد لواحد = كل مخرج من مدخل واحد، وعندها عكسية.
- التركيب `f(g(x))` وبيظهر في الكود كـ Pipeline.
- Pure Function: نفس المدخل = نفس المخرج.
{{< /summary >}}

{{< again >}}
فكر فيها كده: لو قلت لصاحبك «حوّل 100 دولار لمصري»، هو بيرجعلك رقم. لو كل مرة تسأله يرجّعلك رقم مختلف لنفس الـ 100 دولار، ده مش سعر صرف، ده مزاج. الدالة لازم تكون ثابتة.
{{< /again >}}

{{< grandma >}}
زي ماكينة القهوة: تحط نفس النوع ونفس الكمية، تطلع نفس الكوباية. لو كل مرة تطلع حاجة مختلفة، الماكينة فيها مشكلة.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Mathematics for Computer Science — MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) — منطق وإثبات ومجموعات
- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
