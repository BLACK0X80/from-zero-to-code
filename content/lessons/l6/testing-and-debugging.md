---
title: "الاختبار والتنقيح"
level: "L6"
weight: 4
date: 2026-07-07
tags: ["engineering"]
description: "الباج مش عيب. العيب إنك تلاقيه بعد ما المستخدمين يلاقوه. الاختبار بيمنع الباج، والتنقيح بيلاقيه لما يحصل."
---

{{< learn >}}
- تفرّق بين Testing وDebugging.
- تكتب Unit Test فعّال.
- تتبع باج بمنهج، مش بالتخمين.
- تعرف تتعامل مع الباجات اللي مابتحصلش دايماً.
{{< /learn >}}

{{< prereq >}}
درس هندسة البرمجيات.
{{< /prereq >}}

## المشكلة

عندك دالة بتحسب الضريبة. اشتغلت تمام على 1000 جنيه. المستخدم حط مبلغ سالب، وكانت النتيجة غريبة. المنتج خرج، والملاحظة وصلت بعد أسبوع.

المشكلة إنك اختبرت الحالة اللي في دماغك، مش الحالات اللي ممكن تحصل.

## محاولتك الأولى

بتستخدم `print` وتشغّل البرنامج وتجرّب. شغال في البداية، لحد ما الكود يكبر. بعد كده، كل تعديل بيحتاج تجربة يدوية لكل الحالات.

الاختبارات بتحل ده: بتكتب التجربة مرة، وكود بيشغّلها كل مرة تلقائياً.

## التشبيه

تخيل إنك بتعمل فحص لمصنع. مش بتفحص كل منتج بإيدك. بتحدد نقاط فحص، وبتشغل جهاز لكل نقطة.

كل ما تعدّل خط الإنتاج، بتشغّل الفحص تاني. الاختبار كده: نقاط فحص تلقائية.

**فين التشبيه بيقف؟** الفحص بيتأكد من الشكل. الاختبار بيتأكد من السلوك المنطقي، وممكن مايمسكش حالات نادرة.

## الرسمة

```text
هرم الاختبار:

      /\
     /  \      E2E (قليل، بطيء، غالي)
    /────\
   /      \    Integration (متوسط)
  /────────\
 /          \  Unit (كتير، سريع، رخيص)
/────────────\

التنقيح:

  الباج ظهر
    ↓
  1. أعد إنتاجه (خطوات ثابتة)
    ↓
  2. اعزله (أقل كود بيعمل المشكلة)
    ↓
  3. افهم السبب (مش الأعراض)
    ↓
  4. اصلح
    ↓
  5. اكتب اختبار يمنع الرجوع
```

## التتبع بالإيد

**باج: دالة متوسط بترجع خطأ**

```python
def average(numbers):
    return sum(numbers) / len(numbers)
```

لو ناديت `average([])` هتطلع `ZeroDivisionError`، لأن القائمة فاضية والطول صفر.

**خطوات التنقيح:**

```text
1. متى بيحصل؟ لما القائمة فاضية.
2. مين بينادي القائمة الفاضية؟ تقرير المبيعات.
3. إيه المفروض يحصل؟ يرجع 0 أو None.
4. الإصلاح: شرط مبكر.
5. اختبار: average([]) == 0
```

**الإصلاح:**

```python
def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
```

**اختبار فعّال:**

```python
def test_average_normal():
    assert average([2, 4, 6]) == 4

def test_average_empty():
    assert average([]) == 0

def test_average_negative():
    assert average([-2, 2]) == 0

def test_average_single():
    assert average([5]) == 5
```

الحالات الأربعة دي بتغطي: عادي، فاضي، سالب، عنصر واحد. مفيش كتابة كود لحالة مش محتملة.

**أنواع الاختبار:**

| النوع | بيختبر | السرعة |
|---|---|---|
| Unit | دالة واحدة | ميلي ثانية |
| Integration | مكونات مع بعض | ثواني |
| E2E | النظام كامل | دقائق |
| Regression | باج اتصلح ما يرجعش | حسب النوع |

**الـ Debugging بمنهج:**

```text
1. Reproduce
   اعمل الحالة تحصل بنفس الخطوات.
   لو مابتحصلش، فيه متغير (بيانات، توقيت).

2. Isolate
   شيل أجزاء لحد ما تعرف أقل كود بيعمل المشكلة.
   git bisect لو المشكلة بين commits.

3. Understand
   إيه الافتراض الغلط؟
   اقرا الرسالة، وافحص القيم.

4. Fix
   اصلح السبب، مش العرض.

5. Protect
   اختبار بيمنع الرجوع.
```

**أدوات التنقيح:**

في `pdb` في بايثون، بعد ما تحط `breakpoint()`، دي الأوامر اللي بتكتبها جوه الجلسة:

| الأمر | بيعمل إيه |
| --- | --- |
| `n` | السطر الجاي |
| `s` | ادخل الدالة |
| `c` | كمل |
| `p variable` | اطبع قيمة |
| `l` | السطور |

```text
logging:
  سجّل المدخلات والقيم في نقاط حرجة.
  أفضل من print لأنه بيتقفل في الإنتاج.
```

## المعنى العلمي

**Testing vs Debugging:** Testing بيلاقي وجود المشكلة. Debugging بيلاقي سببها ويصلحه. الاتنين مش بديلين لبعض.

**محاور اختبار:**

- **Happy Path:** الحالة العادية.
- **Edge Cases:** الحدود (0، سالب، فاضي، أكبر قيمة).
- **Error Cases:** مدخلات غلط.
- **Performance:** الوقت مع حجم كبير.

**الـ TDD (Test-Driven Development):** تكتب الاختبار الأول، فيفشل، وبعدين تكتب كود ينجح. الفكرة إن التصميم بيطلع أنضف لأنه بيتكتب من زاوية الاستخدام.

**الـ Coverage:** نسبة الكود اللي اتجرب. 80% كويس. 100% مش هدف، لأن بعض الكود بسيط، والوقت اللي بيتصرف عليه مش مجدي.

**الـ Flaky Tests:** اختبارات بتنجح وتفشل من غير تغيير. أسبابها: توقيت، ترتيب، شبكة، عشوائية. خطيرة، لأنها بتبني عادة تجاهل الفشل.

**الـ Bisect:** بحث ثنائي في تاريخ الـ commits لإيجاد commit اللي أدخل الباج. `git bisect start`، `good`، `bad`، وGit بيدوّر في `log n` خطوة.

{{< warning title="غلطة شائعة: إصلاح الأعراض" >}}
الباج بيظهر لأن `data` فاضية. بتضيف `if data:` وتكمل. المشكلة اختفت، بس السبب لسه موجود: حاجة تانية بتبعت `data` فاضية.

الأعراض بتختفي، والسبب بيرجع بشكل تاني، أو في مكان تاني.

القاعدة: اسأل «ليه ده حصل؟» خمس مرات. ليه `data` فاضية؟ ليه الـ API رجع فاضي؟ ليه الطلب فشل؟ ليه الـ endpoint مش موجود؟ ليه النشر ناقص؟

كل ما تنزل أعمق، الإصلاح يبقى أدوم. أحياناً الإصلاح السطحي صح (لو السبب معروف ومقبول)، لكن إنت لازم تعرف الفرق.
{{< /warning >}}

## كود

```python
import logging
import unittest


logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def divide_safe(first, second):
    if second == 0:
        logging.warning("قسمة على صفر: %s / %s", first, second)
        return None
    return first / second


def parse_age(text):
    try:
        age = int(text)
    except (TypeError, ValueError):
        raise ValueError(f"عمر غير صالح: {text!r}") from None
    if age < 0 or age > 150:
        raise ValueError(f"عمر خارج النطاق: {age}")
    return age


class TestCalculations(unittest.TestCase):
    def test_divide_normal(self):
        self.assertEqual(divide_safe(10, 2), 5)

    def test_divide_by_zero(self):
        self.assertIsNone(divide_safe(10, 0))

    def test_divide_negative(self):
        self.assertEqual(divide_safe(-10, 2), -5)

    def test_divide_float(self):
        self.assertAlmostEqual(divide_safe(1, 3), 0.3333, places=3)


class TestParsing(unittest.TestCase):
    def test_valid_age(self):
        self.assertEqual(parse_age("25"), 25)

    def test_invalid_text(self):
        with self.assertRaises(ValueError):
            parse_age("abc")

    def test_negative_age(self):
        with self.assertRaises(ValueError):
            parse_age("-5")

    def test_too_large(self):
        with self.assertRaises(ValueError):
            parse_age("200")


def bisect_demo():
    def is_buggy(commit_number):
        return commit_number >= 7

    low, high = 1, 10
    while low < high:
        mid = (low + high) // 2
        if is_buggy(mid):
            high = mid
        else:
            low = mid + 1
    return low


if __name__ == "__main__":
    print(divide_safe(10, 0))
    print(parse_age("30"))
    try:
        parse_age("-1")
    except ValueError as error:
        print("خطأ متوقع:", error)
    print("أول commit فيه باج:", bisect_demo())
    unittest.main(argv=[""], exit=False, verbosity=2)
```

`TestCalculations` و`TestParsing` بيغطوا الحالات العادية والحدية. `assertRaises` بيتأكد إن الخطأ بيحصل، مش بيتجنبه.

`bisect_demo` بيوضح فكرة `git bisect`: بدل ما تجرب 10 commits، بتجرب 3-4. الفرق بيكبر مع العدد (لـ 1000 commit، 10 خطوات).

## التعقيد

| العملية | التعقيد |
|---|---|
| Unit Test | O(1) لكل حالة |
| بحث خطي عن باج (10 commits) | 10 تجارب |
| Bisect (10 commits) | ~4 تجارب |
| Bisect (1000 commits) | ~10 تجارب |

## تمارين

**سهل:** اكتب 3 اختبارات لدالة بتحسب الخصم.

**متوسط:** عندك باج متقطع. أضف logging، وشغّل 20 مرة، ولاقي النمط.

**تحدي:** استخدم `git bisect` في ريبو فيه 20 commit، ولاقي commit اللي أدخل باج.

## بنستخدمه فين في الشغل

- كل commit بيعدي على اختبارات.
- قبل النشر (Smoke Tests).
- تشخيص مشاكل الإنتاج.
- تحسين الكود بثقة (Refactoring).
- توثيق السلوك المتوقع.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه بنكتب اختبار للباج بعد إصلاحه؟ لأن الباج ده أثبت إن الافتراض الغلط موجود. لو الاختبار مش موجود، أي تعديل مستقبلي ممكن يرجع نفس الباج، ومحدش هيلاحظ. الاختبار ده مش للكود الحالي، هو رسالة للمستقبل: «الحالة دي اتكسرت قبل كده، خد بالك».
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">Testing vs Debugging؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dbg1" value="1"><span>نفس الحاجة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dbg1" value="2"><span>الأول بيلاقي المشكلة، التاني بسببها</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dbg1" value="3"><span>التاني بيسبق الأول</span></label>
</div>
<p class="quiz__explain">اكتشاف مقابل إصلاح.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">أهم حالة اختبار لمتوسط؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dbg2" value="1"><span>قائمة كبيرة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dbg2" value="2"><span>قائمة أرقام موجبة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dbg2" value="3"><span>قائمة فاضية</span></label>
</div>
<p class="quiz__explain">الـ Edge Case الأشهر.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">git bisect بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dbg3" value="1"><span>بحث ثنائي عن commit الباج</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dbg3" value="2"><span>بيعمل merge</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dbg3" value="3"><span>بيمسح commits</span></label>
</div>
<p class="quiz__explain">log n تجارب.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Flaky Test معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dbg4" value="1"><span>اختبار بطيء</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dbg4" value="2"><span>بينجح ويفشل من غير تغيير</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dbg4" value="3"><span>اختبار مش مكتوب</span></label>
</div>
<p class="quiz__explain">بتعلّم الفريق يتجاهل الفشل.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">إصلاح الأعراض معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="dbg5" value="1"><span>أفضل إصلاح</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="dbg5" value="2"><span>إصلاح سريع وكافي</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="dbg5" value="3"><span>بيخفي المشكلة والسبب بيرجع</span></label>
</div>
<p class="quiz__explain">اسأل «ليه» خمس مرات.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مجموعة اختبارات" >}}
خد دالة أو module عندك، واكتب اختبارات منظمة.

**معايير النجاح:**
- 15 اختبار على الأقل.
- تغطية Happy Path وEdge Cases وError Cases.
- تشغيل تلقائي بسكربت واحد.
- تقرير coverage.
- تحاكي باج وتلاقيه بالاختبار.

**تحدي إضافي:** ضيف اختبار أداء: 1000 عملية أقل من ثانية.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تلاقي باج مش بيحصل دايماً؟

**الإجابة:** أول خطوة: أعد إنتاجه. حدد المتغيرات (بيانات، توقيت، ترتيب). أضف logging في النقاط الحرجة. لو باج متزامن، شوف الـ threads. لو بيعتمد على توقيت، شوف الـ race.

اللي بيفرّقك: إنك تذكر إن الباجات المتقطعة غالباً من: حالة مشتركة، توقيت، شبكة، أو ترتيب تنفيذ. وممكن تستخدم أداة زي `pytest -x` مع random seed ثابت لتحديد الحالة.
{{< /interview >}}

{{< summary >}}
- Testing بيلاقي، Debugging بيصلح.
- اختبر: عادي، حدي، خطأ.
- Bisect بيسرّع إيجاد السبب.
- كل باج بيتصلح لازم ياخد اختبار.
{{< /summary >}}

{{< again >}}
تخيل إنك بتفحص عربية قبل السفر. مش بتفحص كل مسمار، بتفحص الكاوتش والزيت والفرامل. الاختبار كده: نقاط حرجة بتأكد إن الحاجة شغالة.
{{< /again >}}

{{< grandma >}}
زي ما تتأكد الباب مقفول قبل ما تنام. مش بتفتحه وتقفله كل شوية، بس بتتأكد. الاختبار كده: تأكد إن اللي مهم شغال.
{{< /grandma >}}
