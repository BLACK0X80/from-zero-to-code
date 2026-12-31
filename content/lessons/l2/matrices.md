---
title: "المصفوفات"
level: "L2"
weight: 14
date: 2026-12-09
tags: ["math", "linear-algebra"]
description: "المصفوفة جدول أرقام، لكنها كمان عملية تحويل. الضرب فيها مش عشوائي، هو تطبيق تحويلين ورا بعض."
reviewed: false
---

{{< learn >}}
- تجمع وتضرب مصفوفات بإيدك.
- تفهم ليه الضرب مش تبادلي.
- تحسب المحدد (Determinant) والمصفوفة المعكوسة.
- تربط المصفوفات بالصور والرسومات والشبكات العصبية.
{{< /learn >}}

{{< prereq >}}
درس الكسور ودرس المتجهات لاحقاً.
{{< /prereq >}}

## المشكلة

عندك صورة 1000×1000 بكسل. عايز تدوّرها 90 درجة. لو عملت ده بلفة على كل بكسل، هتكتب كود معقد وممكن تنسى حالة.

المصفوفة بتقولك: كل التحويلات دي هي ضرب في مصفوفة 2×2. تدوير، تكبير، انعكاس، كلهم.

## محاولتك الأولى

بتفكر في المصفوفة كجدول بيانات بس. ده صحيح، لكنه ناقص. المصفوفة كمان **دالة** من متجه لمتجه.

## التشبيه

المصفوفة زي ماكينة تحويل: بتاخد نقطة (x,y)، وتطلع نقطة جديدة (x',y').

```text
[2 0]   [x]   [2x]
[0 2] × [y] = [2y]
```

ده تكبير مرتين. المصفوفة هي «الكبّر مرتين».

**فين التشبيه بيقف؟** الماكينة ممكن تتحكم فيها بمفتاح. المصفوفة ثابتة، لكن تقدر تضربها في غيرها لتكوين تحويل مركب.

## الرسمة

```text
A = [a b]      B = [e f]
    [c d]          [g h]

A + B = [a+e  b+f]
        [c+g  d+h]

A × B = [ae+bg  af+bh]
        [ce+dg  cf+dh]
```

## التتبع بالإيد

**الجمع:** عنصر بعنصر، لازم نفس الأبعاد.

**الضرب:** بعد A لازم يساوي بعد B. الناتج: صفوف A × أعمدة B.

```text
A = [1 2]    B = [5 6]
    [3 4]        [7 8]

A×B = [1×5+2×7  1×6+2×8]   [19 22]
      [3×5+4×7  3×6+4×8] = [43 50]
```

**الترتيب مهم:**

```text
B×A = [5×1+6×3  5×2+6×4]   [23 34]
      [7×1+8×3  7×2+8×4] = [31 46]
```

`A×B ≠ B×A`. الترتيب في الضرب مهم، وده مختلف عن الأرقام العادية.

**المحدد:**

```text
det([a b]) = ad − bc
    [c d]

det([1 2]) = 1×4 − 2×3 = −2
    [3 4]
```

المحدد بيقولك حاجتين:
- لو صفر، المصفوفة مش قابلة للعكس (بتضغط البُعد).
- القيمة المطلقة بتقولك نسبة تغيّر المساحة.

**المعكوسة:** `A⁻¹` بحيث `A × A⁻¹ = I`.

```text
A⁻¹ = 1/det × [ d -b]
              [-c  a]
```

**مصفوفة الوحدة:**

```text
I = [1 0]
    [0 1]
```

زي الرقم 1 في الضرب.

{{< fade name="matrices-multiply" />}}

## المعنى العلمي

المصفوفة هي تمثيل لدالة خطية. تحويل خطي بيحقق:

```text
f(u + v) = f(u) + f(v)
f(c·u) = c·f(u)
```

كل دالة خطية من ℝⁿ لـ ℝᵐ بتتقدر تتكتب كمصفوفة m×n.

**الاستخدامات:**

| المجال | المصفوفة بتعمل إيه |
|---|---|
| الرسومات | تدوير، تكبير، إسقاط |
| الشبكات العصبية | كل طبقة هي ضرب مصفوفة + انحياز |
| الإحصاء | مصفوفة التغاير |
| الأنظمة | حل معادلات خطية |
| الشبكات | مصفوفة التجاورية |

في الشبكة العصبية:

```text
output = W × input + b
```

`W` مصفوفة الأوزان. لو عندك 784 مدخل و128 خلية، W هي 128×784 = 100,352 وزن. ده سبب إن الموديلات كبيرة.

{{< warning title="غلطة شائعة: AB ≠ BA" >}}
في الأرقام: `3 × 5 = 5 × 3`. في المصفوفات: `A × B` مش بالضرورة `B × A`.

مثال:

```python
a = [[1, 2], [3, 4]]
b = [[0, 1], [1, 0]]
```

`a×b = [[2,1],[4,3]]`، لكن `b×a = [[3,4],[1,2]]`. مختلفين.

في الكود، لو بتعمل سلسلة تحويلات (تدوير ثم تكبير)، ترتيب الضرب بيغيّر النتيجة. التدوير ثم التكبير مش زي التكبير ثم التدوير.
{{< /warning >}}

## كود

```python
def matmul(a, b):
    rows_a = len(a)
    cols_a = len(a[0])
    rows_b = len(b)
    cols_b = len(b[0])
    if cols_a != rows_b:
        raise ValueError("الأبعاد مش متوافقة")
    result = [[0] * cols_b for _ in range(rows_a)]
    for i in range(rows_a):
        for k in range(cols_a):
            for j in range(cols_b):
                result[i][j] += a[i][k] * b[k][j]
    return result


def transpose(m):
    return [list(row) for row in zip(*m)]


def det2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]
print(matmul(a, b))
print(transpose(a))
print(det2(a))
```

الترتيب في الحلقات مهم للأداء. الترتيب الحالي (i-k-j) أسرع من (i-j-k) في بايثون لأن الوصول للذاكرة بيكون متتالي. المكتبات زي numpy بتستخدم ترتيب محسّن وBLAS.

## التعقيد

| العملية | الوقت |
|---|---|
| جمع (n×n) | O(n²) |
| ضرب عادي | O(n³) |
| ضرب Strassen | O(n^2.81) |
| ضرب بالمكتبات | قريب من O(n²·⁴) |

ضرب 1000×1000 مصفوفة بالطريقة العادية = مليار عملية. عشان كده الـ GPU والمكتبات المحسّنة مهمة في التعلم العميق.

## تمارين

**سهل:** اضرب مصفوفتين 2×2 بإيدك، وتأكد بالكود.

**متوسط:** اكتب دالة بتحسب المحدد لمصفوفة 3×3 (بقاعدة ساروس).

**تحدي:** اكتب دالة بتدوّر نقطة بـ 90 درجة باستخدام مصفوفة، وطبّقها على 4 نقاط.

{{< solution >}}

**سهل:** الضرب بيدوّر الصفوف في الأعمدة.

```text
A = |1 2|   B = |5 6|
    |3 4|       |7 8|

A×B = |1×5+2×7  1×6+2×8| = |19 22|
      |3×5+4×7  3×6+4×8|   |43 50|
```

```python
def multiply(left, right):
    rows = len(left)
    columns = len(right[0])
    inner = len(right)
    result = [[0] * columns for _ in range(rows)]
    for i in range(rows):
        for j in range(columns):
            total = 0
            for k in range(inner):
                total += left[i][k] * right[k][j]
            result[i][j] = total
    return result


a = [[1, 2], [3, 4]]
b = [[5, 6], [7, 8]]
print(multiply(a, b))
```

الناتج `[[19, 22], [43, 50]]`. مطابق للحساب اليدوي.

تحقق سريع لكل خلية: الخلية `[0][0]` = `1×5 + 2×7 = 5 + 14 = 19`. الخلية `[1][1]` = `3×6 + 4×8 = 18 + 32 = 50`.

`len(right)` داخلياً هو عدد الأعمدة في `left` وعدد الصفوف في `right`، وشرط الضرب إن الاتنين متساويين. لو مش متساويين، الكود هيطلع `IndexError` مش نتيجة غلط، وده أفضل من الخطأ الصامت.

**متوسط:** قاعدة ساروس للمصفوفة 3×3: مجموع الأقطار الثلاثة لليمين ناقص مجموع الأقطار الثلاثة للشمال.

```python
def determinant_3x3(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


m = [[1, 2, 3], [4, 5, 6], [7, 8, 10]]
print(determinant_3x3(m))
```

الناتج `-3`. قارنتها بـ `numpy.linalg.det` وطلعت `-3.0`. مطابقة.

الصيغة المكتوبة فوق هي **التوسيع بالعوامل المشتركة على الصف الأول**، مش قاعدة ساروس حرفياً، بس بتدي نفس النتيجة وبتتعمم على أي حجم. ساروس الحقيقي بيكتب الصفين الأولين تحت المصفوفة ويجمع 3 أقطار ويطرح 3:

```text
a×e×i + b×f×g + c×d×h - c×e×g - a×f×h - b×d×i
```

مشكلة ساروس إنها بتشتغل على 3×3 بس. الصيغة المشتركة بتتعمم، فلو حد طلب 4×4 بعدين، الأساس موجود.

خد بالك: لو المصفوفة فيها صفين متساويين أو صف مضاعف، المحدد بيطلع صفر. ده معناه إن المعادلات الخطية المرتبطة مالهاش حل وحيد، وده مهم في حل الأنظمة.

**تحدي:** الدوران 90 درجة بعكس عقارب الساعة: `(x, y) -> (-y, x)`.

```python
def rotate_90(point):
    x, y = point
    return (-y, x)


def rotate_with_matrix(point):
    matrix = [[0, -1], [1, 0]]
    x, y = point
    return (
        matrix[0][0] * x + matrix[0][1] * y,
        matrix[1][0] * x + matrix[1][1] * y,
    )


points = [(1, 0), (1, 1), (0, 2), (-1, 3)]
for point in points:
    print(point, rotate_90(point), rotate_with_matrix(point))
```

الناتج لكل نقطة متطابق بين الطريقتين:
```text
(1, 0) -> (0, 1)
(1, 1) -> (-1, 1)
(0, 2) -> (-2, 0)
(-1, 3) -> (-3, -1)
```

مصفوفة الدوران 90 درجة هي `[[cos90, -sin90], [sin90, cos90]]` = `[[0, -1], [1, 0]]`. لو عايز تدوير زاوية أي `θ`، تحط `cos θ` و`sin θ` مكان 0 و1.

تحقق بصري: النقطة `(1, 0)` على محور X الموجب. بعد الدوران 90 درجة عكس عقارب الساعة، بتصعد لمحور Y الموجب، يعني `(0, 1)`. صح.

لو عايز دوران مع عقارب الساعة، استخدم `(y, -x)` أو مصفوفة `[[0, 1], [-1, 0]]`. الاتنين صح، والفرق بس في اتجاه الدوران.

ملاحظة: تدوير 4 مرات متتالية لازم يرجّعك لنقطة البداية. جربها كاختبار:

```python
def rotate_4_times(point):
    for _ in range(4):
        point = rotate_90(point)
    return point

print(rotate_4_times((3, 5)))
```

هيرجع `(3, 5)`، وده تحقق جيد إن المصفوفة صح.

{{< /solution >}}

## بنستخدمه فين في الشغل

- الرسومات ثلاثية الأبعاد (OpenGL).
- التعلم العميق: كل طبقة ضرب مصفوفة.
- معالجة الصور (فلاتر).
- حل أنظمة معادلات.
- تحليل الشبكات (PageRank).
- الأنظمة الموزعة: تحليل التدفق.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه ضرب المصفوفات مهم في GPU؟ لأن كل عنصر في الناتج مستقل عن التاني، فتقدر تحسبهم كلهم في نفس الوقت. المعالج العادي بيعمل واحد ورا التاني، GPU بيعمل آلاف في نفس اللحظة. نفس العملية، سرعة مختلفة تماماً.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">`A×B` و`B×A`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mt1" value="1"><span>دايماً متساويين</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mt1" value="2"><span>دايماً مختلفين</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mt1" value="3"><span>غالباً مختلفين، مش ضروري يتساووا</span></label>
</div>
<p class="quiz__explain">الضرب مش تبادلي.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`det([1 2; 3 4])` = ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mt2" value="1"><span>-2</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mt2" value="2"><span>2</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mt2" value="3"><span>10</span></label>
</div>
<p class="quiz__explain">1×4 − 2×3 = -2.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">لو المحدد صفر، المصفوفة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mt3" value="1"><span>معكوسة عادي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mt3" value="2"><span>مش قابلة للعكس</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mt3" value="3"><span>مصفوفة وحدة</span></label>
</div>
<p class="quiz__explain">بتضغط البُعد.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ضرب مصفوفتين n×n بالطريقة العادية؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mt4" value="1"><span>O(n³)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mt4" value="2"><span>O(n²)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mt4" value="3"><span>O(n log n)</span></label>
</div>
<p class="quiz__explain">3 حلقات متداخلة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">في الشبكة العصبية، الطبقة الواحدة بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="mt5" value="1"><span>جمع فقط</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="mt5" value="2"><span>ترتيب البيانات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="mt5" value="3"><span>ضرب مصفوفة + انحياز</span></label>
</div>
<p class="quiz__explain">output = W×input + b.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مكتبة مصفوفات" >}}
اعمل مكتبة صغيرة لعمليات المصفوفات من غير numpy.

**معايير النجاح:**
- جمع، ضرب، تبديل، محدد 2×2 و3×3.
- بيرفض الأبعاد غير المتوافقة برسالة.
- اختبارات على 5 حالات.
- بيطبع مصفوفة بشكل مقروء.

**تحدي إضافي:** ضيف دالة بتحسب المعكوسة لمصفوفة 2×2، وتحقق إن `A × A⁻¹ = I`.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** ليه ضرب المصفوفات O(n³) لكن بيتنفذ بسرعة على GPU؟

**الإجابة:** لأن كل عنصر في الناتج مستقل، فالتوازي ممكن على مستوى كل عنصر. GPU عنده آلاف النوى، فبيوزعهم. مع تحسين الذاكرة (Tiling)، بيبقى أسرع بمرات.

اللي بيفرّقك: إنك تذكر إن التعقيد النظري مش بيقول كل حاجة، وإن الـ Constant Factor والتوازي بيفرقوا عملياً.
{{< /interview >}}

{{< summary >}}
- المصفوفة تحويل خطي، مش بس جدول.
- الضرب مش تبادلي، الترتيب مهم.
- المحدد صفر = مش قابلة للعكس.
- ضرب O(n³) عادي، وGPU بيسرّعه بالتوازي.
{{< /summary >}}

{{< again >}}
تخيل إن عندك شبكة نقاط على ورق. المصفوفة بتقولك كل نقطة هتروح فين. لو ضربت مصفوفتين، إنت بتعمل التحويل الأول وبعدين التاني. الترتيب مهم لأن التدوير ثم التكبير مش زي التكبير ثم التدوير.
{{< /again >}}

{{< grandma >}}
زي ما تعمل جدول ضرب: كل خانة نتيجة صف × عمود. المصفوفة نفس الفكرة، بس الأرقام بتمثل تحويلات، مش كميات.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [3Blue1Brown — Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra) — المتجهات والمصفوفات بالرسم
- [Khan Academy — Math](https://www.khanacademy.org/math) — شرح رياضيات بالأمثلة
