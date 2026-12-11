---
title: "Stack"
level: "L3"
weight: 3
date: 2026-04-01
tags: ["data-structures"]
description: "Stack هو آخر واحد يدخل أول واحد يخرج. أبسط هيكل، وأكتر هيكل بتستخدمه وإنت مش واخد بالك."
---

{{< learn >}}
- تفهم قاعدة LIFO وتطبيقاتها.
- تنفذ Stack بمصفوفة وبقائمة مترابطة.
- تعرف فين Stack موجود في الكود اللي بتكتبه كل يوم.
- تحل مسائل زي الأقواس المتوازنة وتراجع (Undo).
{{< /learn >}}

{{< prereq >}}
درس المصفوفات ودرس Linked List.
{{< /prereq >}}

## المشكلة

المستخدم بيكتب في محرر نصوص وبيعمل تراجع (Undo). عايز ترجع آخر حاجة عملها، وبعدين اللي قبلها، وهكذا.

إزاي تحفظ ترتيب العمليات وتسترجعهم بالعكس؟

## محاولتك الأولى

بتستخدم قائمة وتاخد آخر عنصر كل مرة. ده شغال، وفعلاً هو Stack. بس مش واخد بالك إنه Stack، فممكن تكتب كود بيلف على القائمة في اتجاه غلط.

## التشبيه

Stack زي رصة أطباق. بتحط طبق فوق، وبتاخد من فوق. مش بتقدر تسحب من النص من غير ما تشيل اللي فوقه.

**فين التشبيه بيقف؟** رصة الأطباق ليها حجم. الـ Stack في الكود ممكن يكبر لحد ما الذاكرة تخلص، أو تكبر لحد ما تاخد Stack Overflow.

## الرسمة

```text
push(1)   push(2)   push(3)   pop() → 3   peek() → 2

        [3]        [ ]        [ ]
        [2]        [2]        [2]
        [1]        [1]        [1]
        ↑ top      ↑ top      ↑ top
```

## التتبع بالإيد

**العمليات الأساسية:**

| العملية | المعنى | التعقيد |
|---|---|---|
| push(x) | ضيف فوق | O(1) |
| pop() | شيل من فوق | O(1) |
| peek() / top() | بص على اللي فوق | O(1) |
| isEmpty() | فاضي؟ | O(1) |
| size() | كام عنصر | O(1) |

**مثال: الأقواس المتوازنة.**

```text
المدخل: ( [ { } ] )

(  → push (
[  → push [
{  → push {
}  → pop { ... مطابق
]  → pop [ ... مطابق
)  → pop ( ... مطابق
فاضي → متوازن
```

لو حاولت `pop` والـ Stack فاضي، يبقى فيه قوس قافل زيادة. لو خلصت والـ Stack مش فاضي، يبقى فيه قوس فاتح من غير قافل.

**مثال: تحويل تعبير رياضي.**

```text
3 + 4 × 2

بترتيب العمليات:
push 3
push +
push 4
push ×   → × أعلى أولوية، فبيتنفذ الأول
النتيجة: 3 + (4×2) = 11
```

الـ Stack هو اللي بيحل مشكلة الأولويات.

## المعنى العلمي

الـ Stack هو هيكل LIFO (Last In First Out). في علم الحاسب، هو أساس:

1. **Call Stack**: كل نداء دالة بيتحط frame على Stack. لما الدالة تخلص، الـ frame بيتشال. عشان كده recursion بيعمل Stack Overflow.
2. **تقييم التعبيرات**: Compilers بتستخدم Stack لتحليل التعبيرات (Shunting Yard).
3. **DFS**: الـ Depth First Search بيستخدم Stack (صريح أو ضمني بالـ recursion).
4. **Backtracking**: كل اختيار بيتحفظ، ولو فشل، بترجع.
5. **Undo/Redo**: العمليات بتتحفظ في Stack.

في بايثون، `list` هو Stack جاهز: `append` للـ push، و`pop` للـ pop. مفيش داعي تعمل كلاس إلا لو عايز تمنع عمليات تانية.

في لغات زي C، الـ Call Stack محدود (مثلاً 8 ميجا). عشان كده recursion عميق بيعمل crash، وده اسمه **Stack Overflow** — نفس اسم الموقع، لأنه سُمّي على نفس المشكلة.

{{< warning title="غلطة شائعة: pop من Stack فاضي" >}}
```python
stack = []
stack.pop()
```

ده بيرمي `IndexError` في بايثون. في لغات تانية بيرجع قيمة غير معرّفة، وده أخطر.

الصح: تحقق قبل:
```python
if stack:
    value = stack.pop()
```

أو استخدم `try`. ولو بتكتب كلاس، خلي `pop` ترمي استثناء واضح.
{{< /warning >}}

## كود

```python
class Stack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if not self.items:
            raise IndexError("Stack فاضي")
        return self.items.pop()

    def peek(self):
        if not self.items:
            raise IndexError("Stack فاضي")
        return self.items[-1]

    def is_empty(self):
        return not self.items

    def size(self):
        return len(self.items)


def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for char in text:
        if char in "([{":
            stack.push(char)
        elif char in pairs:
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False
    return stack.is_empty()


def evaluate_rpn(tokens):
    stack = Stack()
    for token in tokens:
        if token in {"+", "-", "*", "/"}:
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.push(a + b)
            elif token == "-":
                stack.push(a - b)
            elif token == "*":
                stack.push(a * b)
            else:
                stack.push(a / b)
        else:
            stack.push(float(token))
    return stack.pop()


print(balanced("( [ { } ] )"))
print(balanced("( ]"))
print(evaluate_rpn(["3", "4", "2", "*", "+"]))
```

`evaluate_rpn` بتقيّم تعبير RPN (Reverse Polish Notation)، وده اللي الآلات الحاسبة القديمة كانت بتستخدمه. لاحظ الترتيب: `b` بيتشال الأول لأنه اللي فوق، وبعدها `a`.

## التعقيد

| العملية | Stack بمصفوفة | Stack بقائمة مترابطة |
|---|---|---|
| push | O(1) amortized | O(1) |
| pop | O(1) | O(1) |
| peek | O(1) | O(1) |
| مساحة | O(n) | O(n) + مؤشرات |

المصفوفة أسرع عملياً بسبب الـ Cache، والقائمة مترابطة آمنة لو عايز ضمان ذاكرة ثابتة لكل عملية.

## تمارين

**سهل:** اكتب دالة بتعكس نص باستخدام Stack.

**متوسط:** اكتب دالة بتحوّل تعبير عادي (Infix) لـ RPN، ثم تقيّمه.

**تحدي:** اكتب Stack بيدعم `getMin()` في O(1) — يعني بترجع أصغر عنصر في أي لحظة.

## جرّب بنفسك

{{< game name="stack-queue" title="جرّب الـ Stack" >}}
اعمل push و pop وشوف العناصر بتطلع بترتيب عكسي. ده اللي بيميز الـ Stack عن الـ Queue.
{{< /game >}}

## بنستخدمه فين في الشغل

- Call Stack في كل لغة برمجة.
- Undo في المحررات.
- تحليل التعبيرات في الـ Compilers.
- DFS وBacktracking.
- فحص HTML/JSON: هل الوسوم متوازنة؟
- Browser History (في بعض التصميمات).

{{< bit state="normal" >}}
حاجة بتفرّقك: لما تشوف مشكلة «آخر حاجة تحصل هي أول حاجة تهمني»، فكر في Stack على طول. ده بيشمل الأقواس، والتراجع، والـ DFS، وتحليل التعبيرات، والمشاكل اللي فيها تداخل. المشكلة بتتقسم لطبقات، والطبقة الأخيرة هي أول اللي بتتحل.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Stack شغال بأي قاعدة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sk1" value="1"><span>أول واحد يدخل أول واحد يخرج</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sk1" value="2"><span>آخر واحد يدخل أول واحد يخرج</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sk1" value="3"><span>الأولوية للأكبر</span></label>
</div>
<p class="quiz__explain">LIFO.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`push` و`pop` في Stack تعقيدهم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sk2" value="1"><span>O(1)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sk2" value="2"><span>O(n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sk2" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">آخر العناصر بس هي اللي بتتحرك.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">أنهي حاجة مش تطبيق مباشر للـ Stack؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sk3" value="1"><span>Undo</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sk3" value="2"><span>الأقواس المتوازنة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sk3" value="3"><span>ترتيب أولوية المهام (الأعلى أولاً)</span></label>
</div>
<p class="quiz__explain">ده Priority Queue / Heap.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`stack.pop()` على Stack فاضي في بايثون؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sk4" value="1"><span>بيرجع None</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sk4" value="2"><span>بيرمي IndexError</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sk4" value="3"><span>بيرجع 0</span></label>
</div>
<p class="quiz__explain">والأفضل تتحقق قبل.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Stack Overflow بيحصل ليه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sk5" value="1"><span>recursion عميق بيستهلك الـ Call Stack</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sk5" value="2"><span>الذاكرة الرئيسية خلصت</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sk5" value="3"><span>قائمة طويلة في الـ Heap</span></label>
</div>
<p class="quiz__explain">الـ Call Stack ليه حد أقصى.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: الآلة الحاسبة بـ Stack" >}}
اكتب آلة حاسبة بتاخد تعبير مكتوب بالطريقة العادية، وتحسبه باستخدام Stack.

**معايير النجاح:**
- بتدعم `+ - * /` والأقواس.
- بتدعم الأرقام العشرية والسالبة.
- بتطبع خطوات التحويل لـ RPN.
- بترفض التعبير الغلط برسالة واضحة، مش بكريش.

**تحدي إضافي:** ضيف الدوال (`min`, `max`, `abs`) واشتغل بيها.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تتحقق إن نص فيه أقواس متوازن؟

**الإجابة:** بلف على النص، وبـ Stack. لو لقيت قوس فاتح، بتحطه. لو لقيت قافل، بتشيل وتتحقق إنه مطابق. في الآخر، الـ Stack لازم يكون فاضي.

اللي بيفرّقك: إنك تذكر الحالات الحدية: نص فاضي (متوازن)، قوس قافل في الأول (مش متوازن)، وقوس فاتح في الآخر (مش متوازن).
{{< /interview >}}

{{< summary >}}
- Stack = LIFO، كل العمليات O(1).
- `list` في بايثون كفاية كـ Stack.
- Call Stack وUndo وDFS كلهم Stack.
- بيحل مشاكل التداخل والأولويات.
{{< /summary >}}

{{< again >}}
تخيل إنك بتحط كتب فوق بعض. آخر كتاب حطيته هو أول واحد هتشيله. لو عايز الكتاب اللي تحت، لازم تشيل كل اللي فوقه الأول. الـ Stack كده بالظبط، وده اللي بيخليه مفيد في كل حاجة فيها ترتيب معكوس.
{{< /again >}}

{{< grandma >}}
زي ما تكوّم أطباق بعد الغسيل. آخر طبق حطيتيه هو أول واحد هتاخديه. مش بتحاولي تسحبي من النص، ده هيكسر كل حاجة.
{{< /grandma >}}
