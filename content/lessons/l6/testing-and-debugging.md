---
title: "الاختبار والتنقيح"
level: "L6"
weight: 4
date: 2026-12-10
tags: ["engineering"]
description: "الباج مش عيب. العيب إنك تلاقيه بعد ما المستخدمين يلاقوه. الاختبار بيمنع الباج، والتنقيح بيلاقيه لما يحصل."
reviewed: false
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

{{< solution >}}

**سهل:** 3 اختبارات لدالة بتحسب الخصم.

```python
import unittest


def apply_discount(price, percent):
    if price < 0:
        raise ValueError("السعر ما ينفعش يكون سالب")
    if percent < 0 or percent > 100:
        raise ValueError("النسبة لازم بين 0 و100")
    return round(price * (1 - percent / 100), 2)


class TestDiscount(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(apply_discount(200, 25), 150.0)

    def test_zero_percent(self):
        self.assertEqual(apply_discount(200, 0), 200.0)

    def test_full_discount(self):
        self.assertEqual(apply_discount(200, 100), 0.0)

    def test_rounding(self):
        self.assertEqual(apply_discount(99.99, 15), 84.99)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            apply_discount(-10, 10)

    def test_percent_over_100(self):
        with self.assertRaises(ValueError):
            apply_discount(100, 150)


suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestDiscount)
result = unittest.TextTestRunner(verbosity=0).run(suite)
print("run", result.testsRun, "failures", len(result.failures), "errors", len(result.errors))
print("samples", apply_discount(200, 25), apply_discount(200, 0), apply_discount(200, 100), apply_discount(99.99, 15))
print("float raw", 99.99 * (1 - 15 / 100), round(99.99 * (1 - 15 / 100), 2))
```

الناتج:
```text
run 6 failures 0 errors 0
samples 150.0 200.0 0.0 84.99
float raw 84.99149999999999 84.99
```

**`6` اختبارات، `0` فشل.** كلهم عدّوا.

**`99.99 × 0.85 = 84.99149999999999` في الحقيقة.** الـ `round(..., 2)` بيرجّعه `84.99`. من غير `round`، الـ `assertEqual(..., 84.99)` كان هيفشل، لأن `84.99149999999999 != 84.99`.

**ده مش باج في بايثون، هو طبيعة الـ `float`.** `0.85` مش قابلة للتمثيل الثنائي بالظبط، فالضرب بيطلع رقم قريب مش مطابق.

**ليه `round` مش كفاية دايماً؟** `round` بتقرّب لأقرب رقم، وفي حالة `.5` بتقرّب للزوجي. للفلوس، الطريقة الصح هي `Decimal`:

```python
from decimal import Decimal, ROUND_HALF_UP


def money(price, percent):
    value = Decimal(str(price)) * (Decimal(1) - Decimal(str(percent)) / 100)
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


print(money("99.99", "15"), money("200", "25"))
```

```text
84.99 150.00
```

**`Decimal(str(...))` مش `Decimal(float)`.** لو مررت `Decimal(99.99)` مباشرة، هتاخد التمثيل الثنائي المكسور. `str()` بتمرر الرقم اللي شفته على الشاشة.

**3 اختبارات مفيش فيهم اختبار للحدود.** `200, 0` و`200, 100` و`-10` و`150` هما الحدود. اختبار `200, 25` لوحده مش كفاية: الكود ممكن يشتغل على النص ويبوظ على الصفر.

**متوسط:** باج متقطع، logging، و20 تشغيل.

```python
import io
import logging
import random


stream = io.StringIO()
handler = logging.StreamHandler(stream)
handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
logger = logging.getLogger("checkout")
logger.addHandler(handler)
logger.setLevel(logging.INFO)
logger.propagate = False


class Stock:
    def __init__(self, items):
        self.items = dict(items)

    def reserve(self, name, quantity):
        available = self.items.get(name, 0)
        if available < quantity:
            logger.warning("نقص مخزون: %s طلب %s متاح %s", name, quantity, available)
            return False
        self.items[name] = available - quantity
        return True


random.seed(11)
failures = 0
for run_index in range(20):
    stock = Stock({"كتاب": 3, "قلم": 10})
    order = {"كتاب": random.randint(1, 4), "قلم": random.randint(1, 3)}
    if not all(stock.reserve(name, qty) for name, qty in order.items()):
        failures += 1

print("runs 20 failures", failures)
print("warning lines", len(stream.getvalue().splitlines()))
print("first 3", stream.getvalue().splitlines()[:3])
```

الناتج:
```text
runs 20 failures 5
warning lines 5
first 3 ['WARNING: نقص مخزون: كتاب طلب 4 متاح 3', 'WARNING: نقص مخزون: كتاب طلب 4 متاح 3', 'WARNING: نقص مخزون: كتاب طلب 4 متاح 3']
```

**`5` فشل من `20`، و`5` سطور تحذير.** العددين متطابقين لأن كل فشل بيطبع تحذير واحد.

**النمط اللي الـ logging كشفه:** كل الفشل من `كتاب` لما الكمية المطلوبة `4`، والمخزون `3`. التحقق:

```python
import random
from collections import Counter

random.seed(11)
counter = Counter()
for _ in range(20):
    counter[random.randint(1, 4)] += 1
    random.randint(1, 3)
print(dict(counter))
```

```text
{4: 5, 2: 7, 1: 6, 3: 2}
```

**`4` طلعت `5` مرات، والـ `5` فشل كلهم منها.** النمط مش عشوائي: الكود بيفشل بس لما الطلب أكبر من المتاح، وده بيحصل مع الكمية `4` بس (`3` متاح).

**ده اللي الـ logging بيعمله:** بيحوّل «بيفشل ساعات» لـ «بيفشل لما `كتاب >= 4`». من غير السطور، كنت هتجرب 20 مرة وتشوف `5` فشل ومش عارف ليه.

**`logger.propagate = False`** بيمنع الرسالة من إنها تتطبع مرتين (مرة من الـ logger، ومرة من الـ root logger).

**`random.seed(11)`** بتخلي الفشل قابل للتكرار. من غيرها، كل تشغيل هيطلع عدد فشل مختلف، ومش هتعرف إذا إصلاحك أثّر ولا لأ.

**ليه `logging` مش `print`؟** `print` مش بيتشال من الإنتاج، ومش بيفرق بين `INFO` و`WARNING` و`ERROR`، ومش بيتحكم في مستواه من غير تعديل الكود. `logging` بتتحكم في المستوى بسطر واحد (`setLevel`)، وبتقدر توجهه لملف أو خدمة مراقبة.

**فخ:** `logging.basicConfig` بتشتغل **مرة واحدة بس**. لو ناديتها مرتين، التانية بتتجاهل. في الاختبارات، ده بيخلي الـ logger يطبع لـ `stderr` بدل الـ stream اللي إنت عايزه. الحل زي فوق: `getLogger` + `addHandler` صريح.

**تحدي:** `git bisect` في ريبو فيه 20 commit.

```python
import shutil
import subprocess
import tempfile
from pathlib import Path


root = Path(tempfile.gettempdir()) / "bisect_demo"
if root.exists():
    shutil.rmtree(root)
root.mkdir()


def run(args):
    result = subprocess.run(
        ["git"] + args, cwd=str(root), capture_output=True, text=True,
        encoding="utf-8", errors="replace",
    )
    return result.returncode, result.stdout.strip(), result.stderr.strip()


run(["init", "-b", "main"])
run(["config", "user.name", "demo"])
run(["config", "user.email", "demo@example.com"])

for index in range(1, 21):
    fallback = 0 if index < 13 else 10
    (root / "calc.py").write_text(
        "def average(values):\n"
        f"    return sum(values) / len(values) if values else {fallback}\n\n\n"
        f"VERSION = {index}\n",
        encoding="utf-8",
    )
    (root / "test_calc.py").write_text(
        "from calc import average\n\n"
        "def test_empty():\n"
        "    assert average([]) == 0\n",
        encoding="utf-8",
    )
    run(["add", "-A"])
    run(["commit", "-m", f"commit {index}"])

lines = run(["log", "--oneline"])[1].splitlines()
first_hash, last_hash = lines[-1].split()[0], lines[0].split()[0]

run(["bisect", "start"])
run(["bisect", "bad", last_hash])
run(["bisect", "good", first_hash])
code, out, err = run(["bisect", "run", "python", "-X", "utf8", "-m", "pytest", "-q", "test_calc.py"])

for line in out.splitlines():
    if "first 'bad' commit" in line or line.startswith("commit "):
        print(line)
print("bisect log:")
print(run(["bisect", "log"])[1])
run(["bisect", "reset"])
```

الناتج:
```text
41692dcbaaa1ea4c3a351ccc1a05763ebab955fc is the first 'bad' commit
commit 13
bisect log:
git bisect start
# bad: [966f1050128476c9d5b4db0687693b837c409649] commit 20
git bisect bad 966f1050128476c9d5b4db0687693b837c409649
# good: [eb0b94e1bbbf042dacd77b0e54d63663abad812a] commit 1
git bisect good eb0b94e1bbbf042dacd77b0e54d63663abad812a
# good: [76a71e3fd139b28a49b38f2e0f199decfca5cc31] commit 10
git bisect good 76a71e3fd139b28a49b38f2e0f199decfca5cc31
# bad: [3724e4361ecdfe631ffcbeedfea032b0e97c9d4c] commit 15
git bisect bad 3724e4361ecdfe631ffcbeedfea032b0e97c9d4c
# good: [e668743fb3a0bdb021c1dbc505ad45b6e543e476] commit 12
git bisect good e668743fb3a0bdb021c1dbc505ad45b6e543e476
# bad: [36effc93cb90f0358027dfe413bd06684857c364] commit 14
git bisect bad 36effc93cb90f0358027dfe413bd06684857c364
# bad: [41692dcbaaa1ea4c3a351ccc1a05763ebab955fc] commit 13
git bisect bad 41692dcbaaa1ea4c3a351ccc1a05763ebab955fc
# first 'bad' commit: [41692dcbaaa1ea4c3a351ccc1a05763ebab955fc] commit 13
```

**الباج كان في `commit 13`، والـ `bisect` لقاه بالظبط.**

**عدد الخطوات:** `commit 10`، `15`، `12`، `14`، `13` = `5` تجارب. `log2(20) = 4.32`، فالرقم المتوقع `5`. لو جربت بالترتيب، كنت هتجرب `13` مرة.

**إزاي بيشتغل؟** بيقسم المدى لنصين في كل خطوة:
1. `1` كويس و`20` وحش → يجرب `10` (كويس).
2. `10` كويس و`20` وحش → يجرب `15` (وحش).
3. `10` كويس و`15` وحش → يجرب `12` (كويس).
4. `12` كويس و`15` وحش → يجرب `14` (وحش).
5. `12` كويس و`14` وحش → يجرب `13` (وحش). خلاص.

**`git bisect run` بياخد أمر، ومش بياخد نتيجة.** الأمر بيرجع `0` = كويس، أي حاجة تانية = وحش. `pytest` بيرجع `1` لو الاختبار فشل، فبيشتغل مباشرة.

**`bisect log`** بيحفظ كل الخطوات. لو غلطت في خطوة، `bisect replay` بيعيدها، و`bisect reset` بيرجعك للفرع الأصلي.

**فخ كبير:** `git bisect` بيعمل `checkout` لكل commit. أي ملفات مش متعمولها commit هتضيع، أو هتمنع الـ `checkout`. اعمل `git stash` قبل ما تبدأ.

**فخ تاني:** لو الـ commit مش بيتبني أصلاً (dependency ناقصة)، الاختبار هيفشل، والـ `bisect` هيعتبره «وحش». ده بيوديك لـ commit غلط. استخدم `git bisect skip` للـ commits اللي مش قابلة للاختبار.

**الفرق بين `bisect` والبحث الخطي:** `bisect` بيشتغل لما تكون المشكلة **رجعية** (regression): نسخة كانت شغالة وبقت لا. لو الباج موجود من أول commit، مفيش مدى تبحث فيه، والـ `bisect` مش هيساعد.

**`bisect_demo` في الدرس:** بيرجع `(7, 4)`، يعني أول commit فيه باج هو `7`، في `4` خطوات. `log2(10) = 3.32`، فالرقم منطقي. على `1000` commit، `log2(1000) = 9.97`، يعني `10` خطوات بدل `1000`.

**الخلاصة:** الاختبارات بتلاقي **إن** فيه باج. الـ logging بيلاقي **إمتى**. الـ `bisect` بيلاقي **فين**. التلاتة أدوات مختلفة لأسئلة مختلفة.

{{< /solution >}}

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

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Google Engineering Practices](https://google.github.io/eng-practices/) — مراجعة الكود
- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
