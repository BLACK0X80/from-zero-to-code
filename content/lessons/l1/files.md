---
title: "الملفات: خزّن بياناتك"
level: "L1"
weight: 9
date: 2026-12-09
tags: ["python"]
description: "أي بيانات في الرام بتضيع لما البرنامج يقفل. الملفات هي الذاكرة الدائمة. وهنا بتتعلم تقرا وتكتب من غير ما تفقد بيانات."
reviewed: false
---

{{< learn >}}
- تقرا وتكتب ملفات نصية صح.
- تفرّق بين `read`, `readline`, `readlines`.
- تحفظ بيانات في JSON وترجع تقراها.
- تتجنب مسح الملف بالغلط.
{{< /learn >}}

{{< prereq >}}
درس القواميس والمجموعات. ودروس الملفات في L0 للمراجعة.
{{< /prereq >}}

## المشكلة

برنامجك بيجمع مصاريف، وبيشتغل كويس. قفلته، فتحته تاني، لقيت كل حاجة راحت.

السبب واضح: كل اللي في الذاكرة بيتمسح مع انتهاء البرنامج. لو عايز البيانات تفضل، لازم تكتبها على الهارد.

## محاولتك الأولى

بتكتب كل مصروف في سطر نصي مفصول بفاصلة، وبتقرا بـ `split`.

ده بيشتغل لحد ما يبقى عندك 1000 سطر، وبعدها تكتشف إنك مش عارف تعمل تقرير شهري، ولا تضيف حقل جديد من غير ما تكسر الملف القديم.

## التشبيه

الملف زي دفتر ملاحظات. البرنامج زي دماغك: شغالة طول ما إنت صاحي، وبعدين بتنسى.

الكتابة في الملف زي إنك تكتب على الورق. القراية زي إنك تفتح الورق تقرا.

**فين التشبيه بيقف؟** الورق بيتكتب مرة، وبيتقري كتير. الملفات بتتقري وبتتكتب، وكمان ليها ترتيب بايتات محدد لازم تحترمه.

## الرسمة

```text
البرنامج  --write-->  الملف  --read-->  البرنامج
 (ذاكرة)              (هارد)           (ذاكرة)

كل فتحة بتعمل ملف descriptor، ولازم تتقفل
```

## التتبع بالإيد

```python
with open("expenses.txt", "w", encoding="utf-8") as f:
    f.write("قهوة,25\n")
    f.write("مواصلات,10\n")

with open("expenses.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

| السطر | اللي بيحصل |
|---|---|
| `open(..., "w")` | بيفتح للكتابة، وبيمسح الموجود |
| `f.write` | بيكتب النص، ومش بيضيف سطر جديد لوحده |
| إغلاق `with` | بيحفظ ويقفل |
| `open(..., "r")` | بيفتح للقراية |
| `for line in f` | بيمشي سطر سطر |

الناتج:
```text
قهوة,25
مواصلات,10
```

لو ما استخدمتش `.strip()`، هيطبع سطرين فارغين زيادة، لأن كل سطر فيه `\n`.

**أوضاع الفتح:**

| الوضع | بيعمل إيه |
|---|---|
| `r` | قراية، خطأ لو مش موجود |
| `w` | كتابة، بيمسح الموجود |
| `a` | إضافة في الآخر |
| `x` | إنشاء، خطأ لو موجود |
| `r+` | قراية وكتابة |
| `rb` | قراية بايتات |

## المعنى العلمي

الملف في النظام هو سلسلة بايتات، وليه مؤشر (Pointer) بيرمز للمكان اللي هتقرا أو تكتب منه. لما بتقرا، المؤشر بيتحرك.

`f.read()` بتقرا من المؤشر للآخر وترجعه نص. بعدها لو ندتها تاني، بترجع نص فاضي لأن المؤشر في الآخر. ده سبب شائع لحيرة المبتدئين.

`f.seek(0)` بترجع المؤشر للبداية.

**JSON** هو صيغة نصية لتمثيل البيانات، مبنية على نفس أشكال بايثون: قاموس، قائمة، نص، رقم، bool، null. الفرق إن مفاتيح JSON لازم تكون نصوص.

{{< warning title="خد بالك: mode w" >}}
`open(path, "w")` بيمسح الملف **قبل** ما تكتب أي حاجة. لو حصل خطأ في الكود بعد الفتح، الملف بيفضل فاضي.

الحل: اكتب في ملف مؤقت، وبعد ما تخلص، استبدل الأصلي. أو استخدم `"a"` لو بتضيف.
{{< /warning >}}

## كود

```python
import json
from pathlib import Path

path = Path("expenses.json")

expenses = [
    {"item": "قهوة", "amount": 25},
    {"item": "مواصلات", "amount": 10},
]

path.write_text(
    json.dumps(expenses, ensure_ascii=False, indent=2),
    encoding="utf-8",
)

data = json.loads(path.read_text(encoding="utf-8"))
total = sum(e["amount"] for e in data)
print("الإجمالي:", total)

with open("report.txt", "a", encoding="utf-8") as f:
    f.write(f"الإجمالي: {total}\n")
```

`ensure_ascii=False` بتخلي العربي يتكتب عربي مش `\u0633`، والـ `indent=2` بتخلي الملف مقروء.

`sum(... for e in data)` هي Generator Expression، بتحسب بدون ما تبني قائمة في الذاكرة.

## التعقيد

قراية ملف بيكلف **O(n)** في حجمه.

`readlines` بيحمّل الملف كله في الذاكرة، **O(n)** مساحة. `for line in f` بياخد **O(1)** مساحة إضافية.

`json.loads` بيحمّل النص كله في الذاكرة كمان، فملف JSON بحجم جيجا مش هينفع.

## تمارين

**سهل:** اكتب 5 أسطر في ملف، واقراها واطبعها مرقّمة.

**متوسط:** برنامج بياخد مصاريف ويحفظها JSON، ولما يفتح تاني يقرا اللي موجود ويضيف عليه.

**تحدي:** برنامج بيدوّر على كلمة في ملف كبير سطر سطر، ويطبع رقم كل سطر فيه الكلمة.

{{< solution >}}

**سهل:**

```python
from pathlib import Path

path = Path("lines.txt")
path.write_text("سطر أول\nسطر تاني\nسطر تالت\nسطر رابع\nسطر خامس\n", encoding="utf-8")

for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
    print(number, line)
```

الناتج:
```text
1 سطر أول
2 سطر تاني
3 سطر تالت
4 سطر رابع
5 سطر خامس
```

`enumerate(..., start=1)` مهمة هنا. من غير `start=1`، الترقيم هيبدأ من `0`، وده بيبقى مربك للمستخدم اللي بيعدّ من 1.

`splitlines()` بتشيل علامة السطر الجديد من الآخر، فمش هتطبع سطر فاضي زيادة.

**متوسط:**

```python
import json
from pathlib import Path

path = Path("expenses.json")


def add_expense(amount):
    if path.exists():
        items = json.loads(path.read_text(encoding="utf-8"))
    else:
        items = []
    items.append(amount)
    path.write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
    return items


print(add_expense(50))
print(add_expense(30))
print(path.read_text(encoding="utf-8"))
```

الناتج `[50]` بعدين `[50, 30]`، والملف فيه `[50, 30]`.

الفكرة: بتقرا اللي موجود، بتضيف عليه، وبعدين بتكتب الكل من جديد. ده بسيط لكنه مش آمن لو البرنامج وقع في النص، لأن الملف ممكن يفضل نص مكتوب. الحل الحقيقي: تكتب في ملف مؤقت وتنقل فوق الأصلي بـ `Path.replace`، وده بيحصل في خطوة واحدة.

`ensure_ascii=False` بتخلي العربي يتكتب عربي في الملف بدل `\u0623...`. الملف بيبقى مقروء بالإيد، بس حجمه بيكبر شوية.

**تحدي:**

```python
from pathlib import Path

def find_word(path, word):
    matches = []
    with Path(path).open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, start=1):
            if word in line:
                matches.append((number, line.rstrip("\n")))
    return matches


for number, line in find_word("big.txt", "السمك"):
    print(number, line)
```

الفكرة إن `for line in handle` بتقرا سطر سطر مش الملف كله. لو الملف 10 جيجا، البرنامج بياخد ذاكرة قليلة، لأنه بيمسك سطر واحد في كل مرة.

خد بالك من تفصيلين:

`word in line` بتدوّر على النص جوه النص، فلو بتدوّر على "سمك" هتلاقيها جوه "السمك" برضه. لو عايز كلمة كاملة، لازم تقسم السطر لكلمات وتقارن: `if word in line.split()`.

الترقيم بـ `enumerate(handle, start=1)` بيدي رقم السطر الحقيقي في الملف. لو الملف فيه أسطر فاضية، هتتحسب برضه، وده الصح لما بتقول للمستخدم "الكلمة في سطر 47".

{{< /solution >}}

## بنستخدمه فين في الشغل

- إعدادات التطبيقات في ملفات JSON أو YAML.
- تصدير البيانات لتقارير CSV أو JSON.
- قراية الـ Logs للتحليل.
- حفظ حالة اللعبة أو التطبيق.

{{< bit state="normal" >}}
حاجة عملية: خليك دايماً بتحدد `encoding="utf-8"` صريح. لو سبتها، ويندوز ممكن يستخدم ترميز مختلف، والملف العربي هيتقرا غلط على جهاز تاني. سطر واحد بيفرق.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`open` بوضع `w` بيعمل إيه للملف الموجود؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fl1" value="1"><span>بيضيف في الآخر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fl1" value="2"><span>بيمسح كل حاجة ويكتب من الأول</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fl1" value="3"><span>بيرمي خطأ</span></label>
</div>
<p class="quiz__explain">للإضافة استخدم a.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`f.read()` اتنادت مرتين، التانية بترجع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fl2" value="1"><span>نص فاضي، لأن المؤشر في الآخر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fl2" value="2"><span>نفس المحتوى</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fl2" value="3"><span>خطأ</span></label>
</div>
<p class="quiz__explain">المؤشر بيتحرك مع القراية. seek(0) بترجعه.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه نحدد `encoding="utf-8"`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fl3" value="1"><span>بتسرّع القراية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fl3" value="2"><span>بتضغط الملف</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fl3" value="3"><span>بتضمن إن العربي يتقرا صح على أي جهاز</span></label>
</div>
<p class="quiz__explain">الترميز الافتراضي بيختلف بين الأنظمة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">إيه أحسن حاجة تقرا بيها ملف كبير؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fl4" value="1"><span>readlines()</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fl4" value="2"><span>for line in f</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fl4" value="3"><span>read()</span></label>
</div>
<p class="quiz__explain">بتقرا سطر سطر بذاكرة ثابتة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`ensure_ascii=False` في json.dumps بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="fl5" value="1"><span>بتكتب العربي عربي مش \uXXXX</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="fl5" value="2"><span>بتسرّع الكتابة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="fl5" value="3"><span>بتمنع الأخطاء</span></label>
</div>
<p class="quiz__explain">بتخلي الملف مقروء للإنسان.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: دفتر مصاريف" >}}
اعمل برنامج بيحفظ مصاريفك في JSON بشكل دائم، ويطلع تقرير.

**معايير النجاح:**
- لما يفتح، بيقرا المصاريف القديمة ويضيف عليها.
- بيطبع المجموع والعدد والمتوسط.
- بيطبع مصاريف الشهر الحالي بس.
- بيرفض المبلغ السالب أو الصفر.

**تحدي إضافي:** خليه يطلع ملف CSV جنب JSON، وخليه يقدر يحذف مصروف برقمه.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين JSON وCSV؟

**الإجابة:** JSON بيمثل بنية (قاموس وقائمة متداخلة)، وبيتحمل أنواع مختلفة. CSV جدول مستوي من صفوف وأعمدة، وكل حاجة فيه نص.

اللي بيفرّقك: تقول إن JSON أنسب للبيانات المتداخلة والإعدادات، CSV أنسب للجداول والتقارير وExcel، وإن CSV أرخص في الحجم لكن مفيش فيه بنية.
{{< /interview >}}

{{< summary >}}
- `with open` بتقفل لوحدها، ودايماً حدد utf-8.
- `w` بيمسح، `a` بيضيف، `r` بيقرا.
- `read()` بتقرا للآخر، والمؤشر بيتحرك.
- JSON أنسب لبيانات متداخلة، وسهل للقراية والكتابة.
{{< /summary >}}

{{< again >}}
فكر في البرنامج كطالب بيذاكر على طرابيزة. الطرابيزة (الذاكرة) بتتفضى لما يقفل. لو عايز يكمل بكرة، لازم يكتب ملاحظاته في كشكول (الملف). الكشكول بيفضل، الطرابيزة لأ.
{{< /again >}}

{{< grandma >}}
زي ما بتكتب المشتريات في ورقة قبل ما تنزل السوق. الورقة بتفضل في جيبك، والذاكرة بتنسى. لو الورقة ضاعت، مش هتعرف هتشتري إيه.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
