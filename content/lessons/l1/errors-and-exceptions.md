---
title: "الأخطاء ومحاولة التعافي"
level: "L1"
weight: 10
date: 2026-12-30
tags: ["python", "debug"]
description: "الفرق بين برنامج بيتوقف عند أول مشكلة وبرنامج بيكمل. هنا بتتعلم تمسك الخطأ الصح، وتسيبه يطلع لو مش متوقع."
reviewed: false
---

{{< learn >}}
- تستخدم `try` / `except` / `finally` صح.
- تميّز بين الأخطاء اللي تمسكها واللي لازم تطلع.
- تعمل استثناء مخصص.
- ترفع الخطأ بنفسك بـ `raise` لما المدخل غلط.
{{< /learn >}}

{{< prereq >}}
درس الملفات ودرس قراءة رسالة الخطأ من L0.
{{< /prereq >}}

## المشكلة

برنامجك بيقرا ملف، ومرة الملف مش موجود، البرنامج بيقف ويطبع Traceback.

المستخدم مش هيفهم `FileNotFoundError` ولا هيعرف يعمل إيه. وإنت عايز البرنامج يقول «الملف مش موجود، تأكد من المسار» ويكمل شغله.

## محاولتك الأولى

بتلف كل حاجة في `try` وتكتب `except:` فاضي، أو `except Exception: pass`.

ده «بيشتغل» بمعنى إنه مابيوقفش، بس بيدفن المشكلة. البرنامج بيكمل وهو في حالة غلط، والنتيجة النهائية غلط من غير ما تعرف ليه.

## التشبيه

`try` زي إنك تقول «هجرّب أعمل كذا، ولو فشل، عندي خطة بديلة».

`except` هي الخطة البديلة. `finally` هي اللي بتعمله في كل الحالات، نجحت أو فشلت.

**فين التشبيه بيقف؟** في الحياة بتعرف تفشل ليه بالعين. في البرنامج لازم تحدد نوع الخطأ بدقة، وإلا هتمسك حاجات مش بتاعتك.

## الرسمة

```text
try:
    كود ممكن يفشل
except ValueError:
    لو الفشل من النوع ده
except (TypeError, KeyError) as err:
    لو من الأنواع دي
else:
    لو مفيش فشل
finally:
    دايماً، نجح أو فشل
```

## التتبع بالإيد

```python
def read_number(text):
    try:
        return int(text)
    except ValueError:
        return None
    finally:
        print("خلصنا المحاولة")

print(read_number("42"))
print(read_number("أحمد"))
```

| النداء | try | except | finally | الناتج |
|---|---|---|---|---|
| `"42"` | نجح | اتحطى | اتنفذ | 42 |
| `"أحمد"` | فشل | رجع None | اتنفذ | None |

لاحظ إن `finally` بتنفذ في الحالتين، وده مكان مناسب لقفل ملف أو تحرير مورد (Resource).

**الأنواع اللي بتتقابل كتير:**

| الخطأ | إمتى |
|---|---|
| `ValueError` | القيمة مش مناسبة للنوع |
| `TypeError` | النوع نفسه غلط |
| `KeyError` | مفتاح مش موجود |
| `IndexError` | فهرس برة النطاق |
| `FileNotFoundError` | ملف مش موجود |
| `ZeroDivisionError` | قسمة على صفر |
| `AttributeError` | الكائن مالوش الخاصية |

## المعنى العلمي

في بايثون، الخطأ اسمه **Exception**، وهو كائن. كل نوع بيرث من `Exception`. فيه تسلسل هرمي: `ValueError` و`TypeError` كلهم تحت `Exception`.

لما بتكتب `except Exception`، إنت بتمسك كل حاجة تحتيه. ده خطر لأنك هتمسك أخطاء برمجية حقيقية (زي `AttributeError` من اسم دالة غلط) وتخبيها.

القاعدة العملية: **امسك أضيق نوع ممكن، وأضف رسالة**.

الاستثناء المخصص:

```python
class BalanceError(Exception):
    pass
```

ده بيديك نوع خاص تعرف تميّزه عن أي خطأ تاني، وممكن تحمل فيه معلومات.

{{< warning title="غلطة شائعة: except فاضي" >}}
```python
try:
    do_something()
except:
    pass
```

ده بيمسك حتى `KeyboardInterrupt` و`SystemExit`، يعني المستخدم مش هيقدر يوقف البرنامج بـ Ctrl+C.

الصح:

```python
try:
    value = int(text)
except ValueError as err:
    print("قيمة غلط:", err)
```

ولو مش عارف تتعامل مع الخطأ، سيبه يطلع. رسالة الخطأ أنفع من برنامج بيكمل غلط.
{{< /warning >}}

## كود

```python
class InsufficientFunds(Exception):
    pass


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("المبلغ لازم يكون أكبر من صفر")
    if amount > balance:
        raise InsufficientFunds(f"الرصيد {balance} مش كفاية لسحب {amount}")
    return balance - amount


def safe_withdraw(balance, amount):
    try:
        new_balance = withdraw(balance, amount)
    except InsufficientFunds as err:
        print("مرفوض:", err)
        return balance
    except ValueError as err:
        print("مدخل غلط:", err)
        return balance
    else:
        print("تم السحب")
        return new_balance
    finally:
        print("عملية انتهت")


print(safe_withdraw(100, 30))
print(safe_withdraw(100, 300))
print(safe_withdraw(100, -5))
```

`raise` بيرمي الخطأ. `except` بيمسكه. `else` بيتنفذ بس لو مفيش خطأ، وده أنضف من حط الكود بتاع النجاح جوه `try`.

## التعقيد

`try` نفسها تكلفتها مهملة تقريباً لو مفيش خطأ.

رمي Exception ومسكه أغلى بكتير، لأن بايثون بيجمع الـ Traceback ويبني الكائن. عشان كده ما تستخدمهاش كتحكم في المسار العادي في لوب بيتكرر مليون مرة.

في بايثون الحديثة، التحقق بـ `if` أرخص من `try/except` في الحالات المتوقعة. استخدم `try` للحالات الاستثنائية فعلاً.

{{< parsons name="l1-errors-safe-div" />}}

## تمارين

**سهل:** اكتب دالة بتحوّل نص لرقم، وبترجع 0 لو النص مش رقم.

**متوسط:** برنامج بيقرا ملف إعدادات، ولو مش موجود بيستخدم إعدادات افتراضية، ولو موجود بس فيه JSON غلط بيقول رسالة واضحة.

**تحدي:** اكتب دالة بتقسم رقمين، وبترمي استثناء مخصص لو المقام صفر، ومعالج بيطبع رسالة حسب نوع الخطأ.

{{< solution >}}

**سهل:**

```python
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return 0


print(to_number("42"))
print(to_number("abc"))
print(to_number("4.5"))
```

الناتج `42` و`0` و`0`.

لاحظ الحالة التالتة: `int("4.5")` بيرمي `ValueError` برضه، لأن السلسلة فيها علامة عشرية. لو عايز تقبلها، استخدم `float` بعدين حوّل، بس خد بالك إن `float("abc")` بترمي برضه.

**متوسط:**

```python
import json
from pathlib import Path

defaults = {"theme": "dark", "font_size": 16, "language": "ar"}
config_path = Path("settings.json")

try:
    raw = config_path.read_text(encoding="utf-8")
except FileNotFoundError:
    settings = defaults
    print("مفيش ملف إعدادات، استخدمت الافتراضي")
else:
    try:
        settings = json.loads(raw)
    except json.JSONDecodeError as error:
        settings = defaults
        print("ملف الإعدادات فيه JSON غلط في السطر", error.lineno, "عمود", error.colno)
        print("السبب:", error.msg)
    else:
        print("الإعدادات اتقرأت")

print(settings)
```

جرّبت الحالات التلاتة. لما الملف مش موجود طبع "مفيش ملف إعدادات، استخدمت الافتراضي" والقاموس الافتراضي. لما حطيت فيه `{ broken json` طلع:

```text
ملف الإعدادات فيه JSON غلط في السطر 1 عمود 3
السبب: Expecting property name enclosed in double quotes
```

`JSONDecodeError` فيه `lineno` و`colno` و`msg`، واستخدامهم بيدي رسالة مفهومة بدل ما تطبع `Expecting property name...` لوحدها.

الـ `try` الخارجي بيمسك `FileNotFoundError`، والـ `try` الداخلي بيمسك `JSONDecodeError`. لو دمجتهم في `except` واحد، مش هتقدر تعرف إيه اللي حصل بالظبط، والرسالة هتبقى عامة.

**تحدي:**

```python
class ZeroDenominatorError(Exception):
    pass


def divide(a, b):
    if b == 0:
        raise ZeroDenominatorError("المقام صفر")
    return a / b


def show(expression):
    try:
        result = divide(*expression)
    except ZeroDenominatorError as error:
        print("خطأ من كودنا:", error)
    except TypeError as error:
        print("نوع المدخل غلط:", error)
    else:
        print("الناتج:", result)


show((10, 2))
show((10, 0))
show(("10", 2))
```

الناتج:
```text
الناتج: 5.0
خطأ من كودنا: المقام صفر
نوع المدخل غلط: unsupported operand type(s) for /: 'str' and 'int'
```

لاحظ إن `ZeroDenominatorError` مابتورثش من `ZeroDivisionError`، بس من `Exception` مباشرة. لو كنت وريثتها من `ZeroDivisionError`، كان أي `except ZeroDivisionError` في مكان تاني هيسمك خطأك، وده مش دايماً اللي عايزه.

الترتيب في `except` مهم برضه: لو حطيت `except Exception` الأول، هيمسك كل حاجة والبلوكات التانية مش هتشتغل.

{{< /solution >}}

## بنستخدمه فين في الشغل

- أي API بيتعامل مع مدخلات مستخدم لازم يتحقق منها.
- قراية ملفات واتصالات شبكة، كلها ممكن تفشل.
- في السيرفرات، الخطأ غير المتوقع بيتسجل ويترجع للمستخدم رسالة عامة، مش تفاصيل داخلية.
- `finally` أساسية في تحرير الموارد: ملفات، اتصالات، أقفال (Locks).

{{< bit state="confused" >}}
حاجة بتحصل لناس كتير: تمسك الخطأ وتسيبه من غير ما تحدد النوع، والبرنامج بيكمل، وبعد ساعة تلاقي البيانات غلط ومش عارف السبب. لو مش عارف تعمل إيه بالخطأ، سيبه يظهر. الظهور أنفع من الاختفاء.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="3">
<p class="quiz__question">`finally` بتتنفذ إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ex1" value="1"><span>لو نجح الكود بس</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ex1" value="2"><span>لو فشل الكود بس</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ex1" value="3"><span>في الحالتين</span></label>
</div>
<p class="quiz__explain">دايماً، بغض النظر عن النتيجة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه `except:` فاضي خطر؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ex2" value="1"><span>بيمسك كل حاجة حتى Ctrl+C ويخفي الأخطاء الحقيقية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ex2" value="2"><span>بطيء</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ex2" value="3"><span>مش موجود في بايثون</span></label>
</div>
<p class="quiz__explain">بيدفن المشاكل ويمنع الإيقاف.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`int("12a")` بيرمي إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ex3" value="1"><span>TypeError</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ex3" value="2"><span>KeyError</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ex3" value="3"><span>ValueError</span></label>
</div>
<p class="quiz__explain">النوع نص صح، لكن القيمة مش قابلة للتحويل.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`else` في try بتتنفذ إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ex4" value="1"><span>لو حصل خطأ</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ex4" value="2"><span>لو مفيش خطأ</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ex4" value="3"><span>دايماً</span></label>
</div>
<p class="quiz__explain">else للنجاح، finally للحالتين.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">إمتى تعمل استثناء مخصص؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ex5" value="1"><span>لما تحتاج نوع تعرف تميّزه عن أخطاء تانية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ex5" value="2"><span>لكل خطأ في البرنامج</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ex5" value="3"><span>عشان البرنامج يبقى أسرع</span></label>
</div>
<p class="quiz__explain">الاستثناء المخصص للأخطاء اللي ليها معنى في منطقك.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: قارئ إعدادات صلب" >}}
اعمل دالة بتقرا ملف إعدادات JSON، وبترجع إعدادات افتراضية لو حصل أي مشكلة.

**معايير النجاح:**
- بتتعامل مع: ملف مش موجود، JSON غلط، مفتاح ناقص.
- كل حالة ليها رسالة مختلفة.
- بترجع قاموس كامل دايماً، حتى لو الملف ناقص.
- مش بتستخدم `except:` فاضي ولا `except Exception: pass`.

**تحدي إضافي:** خليه يسجّل كل مشكلة في ملف `errors.log` مع الوقت.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `except ValueError` و`except Exception`؟

**الإجابة:** الأول بيمسك نوع واحد. التاني بيمسك كل حاجة تقريباً، وده بيخفي أخطاء برمجية حقيقية.

اللي بيفرّقك: تشرح إن المسك الواسع بيصعّب التشخيص، وإن الأفضل تمسك المتوقع وتسيبه يظهر لو مش متوقع، مع تسجيل (Logging) مناسب.
{{< /interview >}}

{{< summary >}}
- `try` للكود اللي ممكن يفشل، `except` لنوع محدد.
- `else` للنجاح، `finally` للحالتين.
- ماتمسكش كل حاجة، وامسك أضيق نوع.
- `raise` للتحقق من المدخلات.
{{< /summary >}}

{{< again >}}
تخيل إنك بتركب مكنة قهوة. لو الفلتر مش موجود، الأفضل إنها تقول «الفلتر ناقص» وتقف، مش تسخن الماية على البن وتعمل مشروب وحش وإنت مش عارف. رسالة واضحة أنفع من نتيجة غلط.
{{< /again >}}

{{< grandma >}}
زي ما البواب بيقولك «المفتاح مش معاك» بدل ما يسيبك تلف حول البيت. الكلام الواضح بيوفر وقت.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
