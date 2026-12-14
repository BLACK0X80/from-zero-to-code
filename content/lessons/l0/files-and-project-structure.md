---
title: "الملفات وبنية المشروع"
level: "L0"
weight: 7
date: 2026-12-10
tags: ["tools"]
description: "ليه مشروع بيتقسم لأكتر من ملف، وإزاي ترتب مجلدك قبل ما تكتب سطر كود."
reviewed: false
---

{{< learn >}}
- تقرا وتكتب ملفات من بايثون.
- ترتب مشروع في مجلدات واضحة.
- تفرّق بين المسار النسبي والمطلق.
- تعرف ليه `main.py` مش اسم كافي.
{{< /learn >}}

{{< prereq >}}
درس «قراءة رسالة الخطأ». محتاج تكون شغّلت برنامج من الـ Terminal أكتر من مرة.
{{< /prereq >}}

## المشكلة

برنامجك بقى 200 سطر في ملف واحد. بقيت تايه. بتدور على الجزء اللي فيه المشكلة وتقعد تـ Scroll دقيقة.

وبعد كده تحاول تخلي البرنامج يقرا ملف على الجهاز، تلاقي `FileNotFoundError` وإنت متأكد إن الملف موجود.

المشكلتين ليهم نفس السبب: مفيش نظام.

## محاولتك الأولى

أغلب الناس بتحاول تحفظ كل حاجة في ملف واحد، وتكتب المسارات كاملة: `C:\Users\اسمك\Desktop\project\data.txt`.

ده بيشتغل عندك، وبيفشل عند أي حد تاني، ويفشل عندك لو نقلت المجلد.

## التشبيه

مشروعك زي مطبخ. لو حطيت كل حاجة في درج واحد: السكاكين والبهارات والكتب والموبايل، هتلاقي كل حاجة بس بعد 10 دقايق.

والدرج المنظم مش رفاهية: كل حاجة ليها مكان، ولما تحتاجها إيدك بتروح على طول.

**فين التشبيه بيقف؟** في المطبخ الترتيب شخصي. في الكود في ترتيب متعارف عليه بيعرفه أي حد يفتح مشروعك، وده اللي بيفرق.

## الرسمة

```
project/
├── main.py              نقطه الدخول
├── data/
│   ├── input.txt
│   └── output.txt
├── lib/
│   ├── reader.py
│   └── writer.py
├── tests/
│   └── test_reader.py
├── README.md
└── .gitignore
```

## التتبع بالإيد

**القراءة والكتابة:**

```python
with open("data/input.txt", "r", encoding="utf-8") as f:
    content = f.read()

with open("data/output.txt", "w", encoding="utf-8") as f:
    f.write(content.upper())
```

`open` بتفتح ملف. `"r"` للقراية، `"w"` للكتابة (بتمسح الموجود)، `"a"` للإضافة في الآخر.

`with` بتقفل الملف أوتوماتيك حتى لو حصل خطأ. من غيرها لازم تقفل بإيدك، وإذا نسيت الملف بيفضل مفتوح.

`encoding="utf-8"` مهم جداً مع العربي. لو نسيته، ويندوز ممكن يقرا الملف بترميز مختلف وتطلع رموز غريبة.

**المسارات:**

| النوع | مثال | من فين بيبدأ |
|---|---|---|
| نسبي | `data/input.txt` | من مكان تشغيل البرنامج |
| مطلق | `C:\project\data\input.txt` | من جذر الهارد |
| خاص | `__file__` | مكان الملف نفسه |

القاعدة الذهبية: **استخدم مسار نسبي لمكان الملف نفسه، مش مكان التشغيل.**

```python
from pathlib import Path

here = Path(__file__).parent
data_file = here / "data" / "input.txt"
print(data_file.exists())
```

ده بيشتغل بغض النظر عن المجلد اللي شغّلت منه.

{{< trace caption="تتبع: FileNotFoundError" >}}
شغّلنا الكود ده من مجلد `Desktop`، والملف الحقيقي مكانه جوّه `project`:

```python
with open("input.txt") as f:
    print(f.read())
```

| الحاجة | المسار |
| --- | --- |
| مكان التشغيل | `C:\Users\me\Desktop` |
| مكان الملف | `C:\Users\me\Desktop\project\input.txt` |
| الرسالة | `FileNotFoundError: [Errno 2] No such file or directory: 'input.txt'` |

التحليل:

- المسار نسبي، فبيبدأ من مكان التشغيل.
- مكان التشغيل Desktop، والملف في Desktop\project.
- فبايثون بيدور على Desktop\input.txt، مش لاقيه.

الحل:

- تغيّر المجلد قبل التشغيل: cd project
- أو تستخدم Path(__file__) عشان المسار يبقى من مكان الملف.
{{< /trace >}}

## المعنى العلمي

الملف في النظام عبارة عن سلسلة بايتات على الهارد، وليه اسم ومسار. المسار إما نسبي (بيتحسب من مكان معين) أو مطلق (كامل من الجذر).

الـ **Working Directory** هو المجلد اللي البرنامج بيعتبره نقطة البداية. لما تشغّل `python main.py` من مجلد، الـ working directory هو المجلد ده، **مش** مجلد `main.py` نفسه. الوضع ده سبب أكتر من نص مشاكل المبتدئين.

`Path` من مكتبة `pathlib` بتتعامل مع المسارات بشكل آمن على كل الأنظمة، وبتفصل ويندوز عن لينكس.

{{< warning title="خد بالك: وضع w بيمسح" >}}
`open("file.txt", "w")` بيمسح كل محتوى الملف قبل ما يكتب.

لو عايز تضيف في الآخر، استخدم `"a"`.

لو عايز تقرا وتكتب، استخدم `"r+"`.

ناس كتير مسحت ملفات بياناتها بسبب `"w"` بدل `"a"`. خد بالك.
{{< /warning >}}

## كود

```python
from pathlib import Path

base = Path(__file__).parent
data_dir = base / "data"
data_dir.mkdir(exist_ok=True)

input_file = data_dir / "words.txt"
input_file.write_text("سلام\nمرحبا\nأهلاً\n", encoding="utf-8")

lines = input_file.read_text(encoding="utf-8").splitlines()
print("عدد السطور:", len(lines))

for index, line in enumerate(lines, start=1):
    print(index, line)
```

`mkdir(exist_ok=True)` بتعمل المجلد لو مش موجود، وماتعملش مشكلة لو موجود. `write_text` و`read_text` اختصارات مريحة. `splitlines` بتقسم النص لسطور.

## التعقيد

قراءة ملف بيكلف **O(n)** في حجم الملف. لازم تعدي على كل بايت.

`readlines()` بتحمّل الملف كله في الذاكرة، وده **O(n)** مساحة. لو الملف جيجا، هتقع.

الحل: اقرا سطر بسطر:

```python
with open("big.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

ده بياخد **O(1)** ذاكرة إضافية، لأن كل سطر بيتقرا لوحده.

## تمارين

**سهل:** اعمل مجلد فيه ملف نصي، واقرا محتواه واطبعه.

**متوسط:** برنامج بيقرا ملف كلمات، ويكتب ملف تاني فيه الكلمات مرتبة أبجدياً.

**تحدي:** برنامج بيعدّ كلمات ملف كبير سطر بسطر من غير ما يحمّل الملف كله، ويطبع أكتر 10 كلمات.

{{< solution >}}

**سهل:**

```python
from pathlib import Path

folder = Path("practice")
folder.mkdir(exist_ok=True)
file = folder / "notes.txt"
file.write_text("سطر أول\nسطر تاني\n", encoding="utf-8")
print(file.read_text(encoding="utf-8"))
```

الناتج سطرين بالظبط زي ما اتكتبوا. لاحظ `encoding="utf-8"`، من غيرها ويندوز ممكن يقرا العربي غلط.

**متوسط:** بتقرا الملف، بتقصّ الأسطر، بتشيل الفراغات، وبتطلع قائمة مرتبة.

```python
from pathlib import Path

words_path = Path("words.txt")
out_path = Path("words_sorted.txt")

lines = [line.strip() for line in words_path.read_text(encoding="utf-8").splitlines()]
lines = [line for line in lines if line]

out_path.write_text("\n".join(sorted(lines)) + "\n", encoding="utf-8")
print(out_path.read_text(encoding="utf-8"))
```

جربت على ملف فيه `banana` و`apple` و`cherry` و`apple`. الناتج:
```text
apple
apple
banana
cherry
```
`apple` اتكرر مرتين لأن الترتيب مش بيشيل المكرر. لو عايز تشيله استخدم `sorted(set(lines))`، بس خد بالك إن ده بيغيّر المعنى لو التكرار مهم.

**تحدي:** المفتاح إنك متقراش الملف مرة واحدة بـ `read_text`، لأن ده بيحمّل الملف كله في الذاكرة. `open` + حلقة بتقرا سطر سطر.

```python
from collections import Counter
from pathlib import Path

counter = Counter()
with Path("big.txt").open(encoding="utf-8") as handle:
    for line in handle:
        counter.update(line.split())

for word, count in counter.most_common(10):
    print(word, count)
```

جربت على ملف 3 أسطر، والناتج:
```text
ياكل 2
السمك 2
القط 1
الكلب 1
اللحمة 1
والسمك 1
في 1
الماء 1
```

استخدمت `Counter` من المكتبة القياسية. لو عايز تعملها بإيدك، `dict` عادي و`counts[w] = counts.get(w, 0) + 1` بيعمل نفس الشغل.

ملاحظة على السطر سطر: `for line in handle` مش بيحمّل الملف كله، بيقرا بلوك بلوك. ده اللي بيخلي البرنامج يشتغل على ملف أكبر من الرام لو الملف سطوره قصيرة.

{{< /solution >}}

## بنستخدمه فين في الشغل

- السيرفرات بتقرا ملفات إعدادات (config) في الأول.
- تحليل البيانات بيقرا ملفات ضخمة، ومستحيل يحمّلها كلها.
- الـ Logs بتتقرا سطر سطر عشان تلقى الخطأ.
- أي مشروع حقيقي فيه أكتر من ملف، والتقسيم هو أول مهارة هندسية.

{{< bit state="normal" >}}
ملف واحد = مشروع صغير. مشروع كبير = ملفات ليها مسؤوليات. الفرق مش في الحجم، الفرق في إن كل ملف ليه شغلة واحدة واضحة.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`open("file.txt", "w")` بيعمل إيه لو الملف موجود؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b7q1" value="1"><span>بيضيف في الآخر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b7q1" value="2"><span>بيمسح كل حاجة ويكتب من الأول</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b7q1" value="3"><span>بيرمي خطأ</span></label>
</div>
<p class="quiz__explain">وضع w بيمسح. للإضافة استخدم a.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه نستخدم `with open(...)`؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b7q2" value="1"><span>بيقفل الملف أوتوماتيك حتى لو حصل خطأ</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b7q2" value="2"><span>بيسرّع القراية</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b7q2" value="3"><span>بيحول الترميز لوحده</span></label>
</div>
<p class="quiz__explain">with هي ضمان إغلاق الملف.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">المسار النسبي بيبدأ من فين؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b7q3" value="1"><span>من مكان ملف المشروع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b7q3" value="2"><span>من جذر الهارد</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b7q3" value="3"><span>من مجلد التشغيل الحالي</span></label>
</div>
<p class="quiz__explain">عشان كده cd بتغيّر النتيجة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">ليه `encoding="utf-8"` مهم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b7q4" value="1"><span>بيسرّع القراية</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b7q4" value="2"><span>بيضمن إن العربي يتقرا صح</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b7q4" value="3"><span>بيضغط الملف</span></label>
</div>
<p class="quiz__explain">من غيره الملف العربي ممكن يتقرا غلط حسب النظام.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ملف جيجا واحد. إيه الأسوأ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b7q5" value="1"><span>قراية سطر سطر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b7q5" value="2"><span>قراية جزء جزء</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b7q5" value="3"><span>readlines() للملف كله</span></label>
</div>
<p class="quiz__explain">بيحمّل الجيجا كلها في الرام مرة واحدة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: منظّم ملفات" >}}
اعمل برنامج بيقرا ملف فيه أسطر فيها أرقام، ويطلع: المجموع، المتوسط، وأكبر وأصغر رقم، ويكتب النتيجة في ملف تاني.

**معايير النجاح:**
- الملف بيقرا بـ UTF-8.
- البرنامج بيشتغل من أي مجلد.
- لو الملف مش موجود، بيقول رسالة واضحة مش Traceback.
- لو فيه سطر مش رقم، بيتخطاه ويعدّه.

**تحدي إضافي:** خليه يشتغل على كل الملفات في مجلد، ويعمل تقرير واحد.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تقرا ملف كبير من غير ما تستهلك كل الرام؟

**الإجابة:** تقرا سطر سطر أو جزء جزء (chunk)، وتعالج كل جزء وتسيبه. `for line in file` أو `file.read(8192)`.

اللي بيفرّقك: إنك تفرّق بين تحميل الملف كله (O(n) ذاكرة) والمعالجة التدفقية (O(1) أو O(chunk)).
{{< /interview >}}

{{< summary >}}
- `with open` بتقفل لوحدها.
- `w` بيمسح، `a` بيضيف، `r` بيقرا.
- المسار النسبي من مجلد التشغيل.
- `Path(__file__)` بيخليك مستقل عن مكان التشغيل.
{{< /summary >}}

{{< again >}}
لو المسار لخبطك، اطبع اللي بايثون شايفه:

```python
from pathlib import Path
print(Path.cwd())
print(Path(__file__).resolve())
```

الأول بيقولك المجلد اللي شغال منه، والتاني بيقولك الملف فين. الفرق بينهم هو سبب 90% من أخطاء الملفات.
{{< /again >}}

{{< grandma >}}
زي ما بتحط مستنداتك في دوسيهات: الكهربا في دوسيه، والصحة في دوسيه. لو حطيت كل حاجة في كيس واحد، هتلاقيها بس بعد ما تقلب الدنيا.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [The Twelve-Factor App](https://12factor.net/) — إعداد ونشر التطبيقات
