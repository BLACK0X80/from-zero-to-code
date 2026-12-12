---
title: "Backtracking"
level: "L4"
weight: 11
date: 2026-12-09
tags: ["algorithms"]
description: "Backtracking بتبني الحل خطوة خطوة، ولو الطريق وصل لسد، بترجع خطوة وتجرب غيرها. قوة البحث مع شوية ذكاء."
---

{{< learn >}}
- تفهم فكرة «ابنِ، جرّب، ارجع».
- تكتب backtracking بسيط لمسألة التوليفات والترتيبات.
- تستخدم التقليم (Pruning) لتحسين الأداء.
- تفهم ليه التعقيد أسّي وإمتى ينفع.
{{< /learn >}}

{{< prereq >}}
درس Divide and Conquer ودرس Recursion من L1.
{{< /prereq >}}

## المشكلة

عندك 8 ملكات، وعايز تحطهم على رقعة شطرنج 8×8 بحيث ما يهددوش بعض.

الحل الساذج: جرّب كل طرق وضع 8 ملكات على 64 خانة. ده عدد فلكي.

Backtracking بتحلها بذكاء: بتحط ملكة في صف، ولما توصل لصف مفيش فيه مكان، بترجع الصف اللي قبله وبتغيّر مكان الملكة.

## محاولتك الأولى

بتولّد كل التوليفات الممكنة، وبعدين تفلتر الصح منها. مع 64 خانة و8 ملكات، عدد التوليفات `C(64,8)` = ملايين، والفلترة بعدهم.

Backtracking بتبني الحل وبتوقف الطرق الميتة بدري، فبتوفّر أغلب الاحتمالات.

## التشبيه

تخيل إنك بتلف في متاهة. بتاخد طريق، ولو لقيت سد، بترجع للتقاطع اللي فات وتجرب طريق تاني.

إنت مش بتحفظ كل الطرق من الأول. بتقرر خطوة خطوة، وبترجع لما تحتاج.

**فين التشبيه بيقف؟** المتاهة ليها خريطة. في بعض المسائل، الحل مش أكيد موجود، وBacktracking ممكن تلف في كل الاحتمالات من غير ما تلاقي حل.

## الرسمة

```text
N-Queens (4×4)، بنحط ملكة في كل صف:

جرّب: القصر في (صف 0، عمود 0)
جرّب: القصر في (صف 1، عمود 2)  ← آمن
صف 2: كل الأعمدة متعارضة → ارجع لصف 1

جرّب: القصر في (صف 1، عمود 3)  ← آمن
صف 2: العمود 0 ← آمن، حطه
صف 3: كل الأعمدة متعارضة → ارجع

صف 2: العمود 1 ← آمن
صف 3: العمود 3 ← آمن  → وصلنا لحل

شجرة البحث:
        (صف 0)
      /   |   |   \
    عمود0 عمود1 عمود2 عمود3
      |
   (صف 1)
   /  |  |  \
  ...  ...  ...  ...
   |
  لو كل الفروع فشلت → ارجع للصف اللي فوق
```

## التتبع بالإيد

**القالب الثلاثي:**

```text
1. اختر (Choose): حط قيمة.
2. استكشف (Explore): كمل recursion.
3. ارجع (Unchoose): شيل القيمة.
```

الخطوة الثالثة هي اللي بتخليك تجرب غيرها. لو نسيتها، الحالة بتتلوّث.

**مثال: كل الترتيبات (Permutations) لـ [1,2,3]:**

```text
path = []
استكشف [1,2,3]

خد 1: path=[1]
  خد 2: path=[1,2]
    خد 3: path=[1,2,3] → سجّل [1,2,3]، ارجع
  شيل 2
  خد 3: path=[1,3]
    خد 2: path=[1,3,2] → سجّل، ارجع
  شيل 3
شيل 1

خد 2: path=[2]
  ... وهكذا
```

النتيجة 6 ترتيبات = 3!.

**مثال: N-Queens:**

```text
لكل صف:
  لكل عمود:
    لو المكان آمن (مفيش ملكة في العمود أو القطرين):
      حط ملكة
      كمل للصف اللي بعده
      شيل الملكة

آمن = مفيش تعارض في العمود، ولا في القطر (row+col)، ولا في القطر التاني (row-col)
```

الفحص السريع بيستخدم 3 مجموعات (Sets): أعمدة، أقطار رئيسية، أقطار فرعية. الفحص O(1) بدل O(n).

**التقليم (Pruning):** لو المجموع الحالي عدّى الهدف، متكملش. لو الخانات الباقية مش كفاية، متكملش. ده بيقصّ فروع كاملة من الشجرة.

## المعنى العلمي

Backtracking هي DFS على شجرة الحلول، مع رجوع. كل عقدة هي حالة جزئية، وكل ضلع هو قرار.

**التعقيد:** في الأسوأ، أسّي. Permutations = O(n! · n). Subsets = O(2ⁿ · n). N-Queens = O(n!) تقريباً، بس التقليم بيقللها كتير (N=8 بتحل بسرعة).

**مقارنة:**

| المسألة | عدد الحلول | التعقيد |
|---|---|---|
| Subsets | 2ⁿ | O(2ⁿ · n) |
| Permutations | n! | O(n! · n) |
| Combinations | C(n,k) | O(C(n,k) · k) |
| N-Queens | متغير | O(n!) مع تقليم |
| Sudoku | متغير | أسّي |

**Backtracking مش خوارزمية تحسين.** هي توليد حلول. لو عايز **أحسن** حل، بتستخدمها مع مقارنة، أو تستخدم DP/Greedy.

**التقليم هو اللي بيخليها عملية.** بدون تقليم، N=12 ممكن تاخد دقايق. مع تقليم ذكي، ثواني. وده الفرق بين حل «بيشتغل على الأمثلة» وحل «بيشتغل في الواقع».

{{< warning title="غلطة شائعة: نسيان خطوة الرجوع" >}}
أشهر باج: بتضيف العنصر للـ path، وبتنادي recursion، وبعدها **مابتشيلهوش**.

النتيجة إن كل الحلول بتطلع متسخة: العنصر بيفضل في المسار، والفرع التاني بيبدأ من حالة غلط.

القاعدة: كل `append` لازم يقابله `pop`. اكتبهم في نفس المكان عشان ما تنساهمش.

```python
path.append(value)
backtrack(...)
path.pop()
```
{{< /warning >}}

## كود

```python
def subsets(items):
    result = []
    path = []

    def backtrack(index):
        result.append(path.copy())
        for i in range(index, len(items)):
            path.append(items[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return result


def permutations(items):
    result = []
    used = [False] * len(items)
    path = []

    def backtrack():
        if len(path) == len(items):
            result.append(path.copy())
            return
        for i in range(len(items)):
            if used[i]:
                continue
            used[i] = True
            path.append(items[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result


def n_queens(n):
    result = []
    cols = set()
    diagonals = set()
    anti_diagonals = set()
    path = []

    def backtrack(row):
        if row == n:
            result.append(path.copy())
            return
        for col in range(n):
            if col in cols or (row + col) in diagonals or (row - col) in anti_diagonals:
                continue
            cols.add(col)
            diagonals.add(row + col)
            anti_diagonals.add(row - col)
            path.append(col)
            backtrack(row + 1)
            path.pop()
            cols.remove(col)
            diagonals.remove(row + col)
            anti_diagonals.remove(row - col)

    backtrack(0)
    return result


def combination_sum(numbers, target):
    result = []
    path = []

    def backtrack(start, remaining):
        if remaining == 0:
            result.append(path.copy())
            return
        if remaining < 0:
            return
        for i in range(start, len(numbers)):
            if numbers[i] > remaining:
                continue
            path.append(numbers[i])
            backtrack(i, remaining - numbers[i])
            path.pop()

    backtrack(0, target)
    return result


print(subsets([1, 2, 3]))
print(permutations([1, 2, 3]))
print(len(n_queens(4)))
print(combination_sum([2, 3, 6, 7], 7))
```

`combination_sum` بتسمح بتكرار نفس الرقم (بتنادي نفس الفهرس `i` مش `i+1`). لو عايز كل رقم مرة واحدة، استخدم `i + 1`.

`n_queens` بتستخدم 3 مجموعات للفحص السريع. الفحص بيبقى O(1) بدل ما تلف على الملكات الموجودة.

## التعقيد

| المسألة | الحلول الممكنة | التعقيد |
|---|---|---|
| Subsets | 2ⁿ | O(n · 2ⁿ) |
| Permutations | n! | O(n · n!) |
| N-Queens | n! | O(n!) مع تقليم، عملياً أقل |
| Combination Sum | متغير | أسّي |

## تمارين

**سهل:** نفّذ Subsets، وتأكد إن فيه 2ⁿ حل لـ n=5.

**متوسط:** نفّذ N-Queens، وحل لـ n=8، وقيس الوقت مع وبدون التقليم.

**تحدي:** نفّذ حل السودوكو بـ Backtracking، وابحث عن «أصعب سودوكو» وجربه.

## بنستخدمه فين في الشغل

- حل الألغاز (سودوكو، كلمة السر، المتاهة).
- توليد التوليفات في اختبارات البرامج.
- Regex Engines (في الحالات الصعبة).
- SAT Solvers.
- التخطيط والجدولة.
- حل مسائل القيود (Constraint Satisfaction).
- تحليل المسارات في الألعاب.

{{< bit state="thinking" >}}
سؤال يفرّقك: إزاي تعرف إن مشكلة معينة محتاجة backtracking مش DP؟ اسأل: «هل محتاج أستعرض كل الحلول، ولا محتاج أحسن قيمة؟» لو عايز كل الحلول، backtracking. لو عايز أحسن قيمة، الغالب DP أو Greedy. وفيه حالات بتحتاج الاتنين مع بعض.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">الخطوة اللي بتميز Backtracking؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bt1" value="1"><span>الاختيار</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bt1" value="2"><span>الاستكشاف</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bt1" value="3"><span>الرجوع (Unchoose)</span></label>
</div>
<p class="quiz__explain">هي اللي بتسمح بتجربة غيرها.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">لو نسيت `path.pop()` بعد الـ recursion، يحصل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bt2" value="1"><span>الحلول بتطلع متسخة والحالة بتتلوّث</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bt2" value="2"><span>الكود أسرع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bt2" value="3"><span>مفيش مشكلة</span></label>
</div>
<p class="quiz__explain">كل append لازم يقابله pop.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">التقليم (Pruning) بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bt3" value="1"><span>بيزود عدد الحلول</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bt3" value="2"><span>بيقصّ فروع كاملة من شجرة البحث</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bt3" value="3"><span>بيحوّل المسألة لـ DP</span></label>
</div>
<p class="quiz__explain">بيوقّف الطرق الميتة بدري.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">كل الترتيبات لـ 4 عناصر كام؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bt4" value="1"><span>8</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bt4" value="2"><span>16</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bt4" value="3"><span>24</span></label>
</div>
<p class="quiz__explain">4! = 24.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">N-Queens بيفحص التعارض إزاي بسرعة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="bt5" value="1"><span>ب3 مجموعات للأعمدة والأقطار</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="bt5" value="2"><span>بلف على كل الملكات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="bt5" value="3"><span>بالـ recursion بس</span></label>
</div>
<p class="quiz__explain">فحص O(1).</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مولّد حلول" >}}
اعمل برنامج بيمولد كل حلول لمسألة صغيرة، ويقيس التقليم.

**معايير النجاح:**
- Subsets وPermutations وN-Queens.
- عدّاد يطبع عدد الحالات اللي اتزارت.
- مقارنة مع/بدون تقليم لـ N-Queens.
- طباعة أول 5 حلول فقط، مع عدّ الحلول كلها.

**تحدي إضافي:** نفّذ «حل السودوكو»، وقيس عدد الحالات المزارة في سودوكو سهل وصعب.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تحل مسألة «المجموع الجزئي» (Subset Sum): هل فيه جزء مجموعه target؟

**الإجابة:** بـ Backtracking: جرّب تاخد كل عنصر أو تسيبه، وقلّل الـ target. لو وصلت صفر، الحل موجود. لو العناصر خلصت والـ target لسه أكبر، ارجع. التقليم: رتّب العناصر، ولو العنصر أكبر من الـ target، سيب الباقي كله.

اللي بيفرّقك: إنك تذكر إن المسألة دي كمان بتتحل بـ DP في O(n × target)، وإن Backtracking أسرع في الحالات اللي فيها حل قريب، والـ DP أضمن في أسوأ حالة.
{{< /interview >}}

{{< summary >}}
- Backtracking = اختيار، استكشاف، رجوع.
- كل append لازم يقابله pop.
- التقليم بيحوّلها من مستحيلة لعملية.
- التعقيد أسّي، فبتستخدمها للحلول مش للتحسين.
{{< /summary >}}

{{< again >}}
تخيل إنك بتختار هدوم للسفر. بتجرب قميص، وتكمل بالبنطلون، ولو مش لايق، بترجع تغيّر القميص. مش بتحط كل الهدوم مرة واحدة، وبتشيل اللي مش لايق. Backtracking كده: ابنِ، جرّب، وارجع.
{{< /again >}}

{{< grandma >}}
زي ما تدور على مفتاح في البيت. بتفتح درج، ولو مش فيه، بتقفله وتفتح اللي بعده. لو خلصت أوضه كلها، بترجع للأوضة اللي قبلها وتدور في مكان تاني. بترجع خطوة خطوة لحد ما تلاقيه.
{{< /grandma >}}
