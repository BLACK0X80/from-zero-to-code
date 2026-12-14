---
title: "تسطيب Python وVS Code"
level: "L0"
weight: 4
date: 2026-12-11
tags: ["tools"]
description: "من غير تسطيب مفيش كود. هنا بنسطّب الحاجتين اللي هتشتغل بيهم السنة كلها، وإزاي تتأكد إنهم شغالين."
reviewed: false
---

{{< learn >}}
- تسطيب Python على Windows بشكل صح، وإزاي تتأكد إنه في الـ PATH.
- تسطيب VS Code وإعداداته الأساسية.
- تشغيل أول ملف من الـ Terminal جوه المحرر.
- إزاي تتعامل مع أكتر مشاكل تسطيب شائعة.
{{< /learn >}}

{{< prereq >}}
درس «الكمبيوتر بيشتغل إزاي». محتاج تكون فاهم إن البرنامج ملف نصي بيتنفذ.
{{< /prereq >}}

## المشكلة

فتحت فيديو على يوتيوب، وواحد بيقولك «اكتب pip install». بتكتبها في الـ CMD، تلاقي `pip is not recognized`. تدوّر، تلاقي حد بيقول «ضيف للـ PATH»، وحد تاني بيقول «استخدم Anaconda»، وتالت بيقول «المشكلة في الـ venv».

بعد ساعتين إنت مش عارف إنت فين، ولا ليه الحاجات دي أصلاً موجودة.

المشكلة الحقيقية إن مفيش حد قالك الخريطة: إيه المكونات، ومين بيكلم مين.

## محاولتك الأولى

أغلب الناس بتحاول تسطّب أي حاجة تقابلها. Python، بعدين Anaconda، بعدين PyCharm، بعدين نسخة تانية من Python، وبعدها الدنيا بتتلخبط.

القاعدة اللي هتريحك: **سطّب أقل عدد ممكن من الأدوات، وافهم كل واحدة قبل ما تضيف التانية.**

## التشبيه

تخيل إنك بتجهز مطبخ.

- **Python** هو المطباخ: اللي بيشتغل فعلاً وينفذ الأوامر.
- **VS Code** هو الطرابيزة والمنظم: المكان اللي بتكتب عليه الوصفات وترتب المكونات.
- **Terminal** هو الباب: الطريقة اللي بتتكلم بيها مع المطباخ.
- **pip** هو التوصيل: بيجيب مكونات جاهزة من برة.

لو المطباخ مش موجود، مفيش طبخ. لو الطرابيزة مش موجودة، هتطبخ على الأرض. الاتنين محتاجين، بس المهم المطباخ.

**فين التشبيه بيقف؟** المطباخ البشري بيشتغل لوحده. Python محتاج حد يقول له أنهي ملف يشغّل. عشان كده الـ Terminal مهم، مش رفاهية.

## الرسمة

| الأداة | دورها |
| --- | --- |
| VS Code | المحرر اللي بتكتب فيه الكود |
| ملف `.py` | نص عادي محفوظ على الهارد |
| Terminal | المكان اللي بتكتب فيه الأوامر |
| Python | المنفذ اللي بيقرا الملف وينفذه |

الدايرة بتلف كده: بتكتب في VS Code، الملف بيتحفظ، الـ Terminal بيشغّل Python على الملف، و Python بترجّع النتيجة في الـ Terminal تاني.

## التتبع بالإيد

خلينا نمشي على الخطوات بالترتيب، وكل خطوة ليها اختبار.

**الخطوة 1: تسطيب Python.**

نزّل من الموقع الرسمي `python.org`. في أول شاشة في السطّب، في مربع مكتوب عليه **Add python.exe to PATH**. علّم عليه قبل ما تدوس Install.

السبب: الـ PATH هو قائمة الأماكن اللي الويندوز بيدوّر فيها لما تكتب اسم برنامج. لو Python مش في القائمة، لما تكتب `python` الويندوز مش هيلاقيه.

**الخطوة 2: الاختبار.**

افتح `PowerShell` واكتب:

```
python --version
```

لازم يطلعلك رقم إصدار، زي `Python 3.12.1`. لو طلع رسالة خطأ، يبقى Python مش في الـ PATH.

**الخطوة 3: تسطيب VS Code.**

نزّل من `code.visualstudio.com`، وسطّب. بعد كده افتحه وسطّب إضافة **Python** من قائمة الإضافات (Extensions).

**الخطوة 4: أول مجلد.**

اعمل مجلد على سطح المكتب اسمه `code`. افتحه في VS Code من `File > Open Folder`.

مهم: افتح **مجلد**، مش ملف. VS Code بيفهم المشروع من المجلد، والـ Terminal بيبدأ من مكان المجلد ده.

**الخطوة 5: أول ملف.**

اعمل ملف اسمه `hello.py` جوه المجلد، واكتب فيه:

```python
print("أهلاً")
```

احفظ بـ `Ctrl+S`. في VS Code، دوس على السهم اللي فوق يمين (Run) أو `Ctrl+F5`.

**الخطوة 6: من الـ Terminal.**

افتح الـ Terminal من `Terminal > New Terminal`. المفروض يفتح في نفس المجلد. اكتب:

```
python hello.py
```

لازم يطلع «أهلاً».

{{< trace caption="تتبع: أخطاء شائعة وحلولها" >}}
| المشكلة | السبب | الحل |
| --- | --- | --- |
| `python is not recognized` | Python مش في الـ PATH | أعد السطّب وعلّم على Add to PATH، أو أضف المسار يدوياً |
| `python` بيفتح Microsoft Store | ويندوز عامل اختصار وهمي لـ python | سطّب Python من الموقع الرسمي، أو اكتب `py` بدل `python` |
| SyntaxError عند تشغيل ملف عربي | أحياناً الترميز | احفظ الملف UTF-8 من شريط الحالة تحت |
| Terminal بيفتح في مجلد غلط | فتحت ملف مش مجلد | File > Open Folder |
{{< /trace >}}

## المعنى العلمي

الـ **PATH** متغير بيئة (Environment Variable): قائمة نصية فيها مسارات مجلدات. لما تكتب أمر، نظام التشغيل بيدوّر في كل مجلد في القائمة بالترتيب لحد ما يلاقي ملف تنفيذي بنفس الاسم.

الـ **Terminal** هو برنامج بياخد الأوامر ويبعتها لنظام التشغيل. PowerShell في ويندوز، Bash في لينكس وماك. الأوامر بتختلف شوية، لكن الفكرة واحدة.

الـ **Interpreter** هو برنامج بيقرا ملف `.py` وينفذ سطر بسطر. مش بيترجم الملف لملف تنفيذي، بينفذ على الطاير. عشان كده أخطاء بتظهر وإنت شغال، مش قبل.

{{< warning title="خد بالك: نسختين من Python" >}}
لو سطّبت Python مرتين (مثلاً مرة من الموقع ومرة مع برنامج تاني)، ممكن `python` تشاور على النسخة القديمة، و`pip` تشاور على التانية.

علامة المشكلة: `pip install` بيقول إن الحاجة اتسطّبت، لكن الكود بيقول `ModuleNotFoundError`.

الحل: اكتب `where python` و`where pip` في PowerShell وشوف المسارات. لو مختلفين، فيه تعارض محتاج حل.
{{< /warning >}}

## كود

```python
import sys

print("إصدار Python:", sys.version)
print("مكان Python:", sys.executable)
print("مجلد الشغل:", sys.path[0])
```

الكود ده بيطبع معلومات عن البيئة اللي شغالة. أول سطر بيجيب مكتبة `sys` اللي فيها معلومات النظام. `sys.executable` بيقولك بالظبط أنهي نسخة Python شغالة، وده أهم سطر لو عندك تعارض.

## التعقيد

مفيش خوارزمية هنا، بس في ملاحظة عملية: كل مرة تفتح Terminal جديد، بيبدأ من مجلد معين. لو مش عارف المجلد ده فين، كل الأوامر هتشتغل في المكان الغلط.

`pwd` في لينكس و`Get-Location` في PowerShell بيقولوك إنت فين.

## تمارين

**سهل:** اطبع إصدار Python عندك، ومكانها.

**متوسط:** اعمل مجلد اسمه `exercises`، وجواه 3 ملفات `.py`، وشغّل كل واحد من الـ Terminal بأمر واحد بس.

**تحدي:** اعمل بيئة افتراضية (virtual environment) بأمر `python -m venv env`، وشوف إيه اللي اتغير في الـ Terminal لما تفعّلها.

{{< solution >}}

**سهل:** الأمرين اللي محتاجهم:

```bash
python --version
where python
```

على لينكس أو ماك، `where` مش موجودة، استخدم `which python3`. لو `python` مش معروف على ويندوز، جرب `py --version`، لأن مثبّت ويندوز بيحط `py` كأداة تشغيل عامة.

عندي على الجهاز: `3.14.7`، والمكان `C:\Users\hacke\AppData\Local\Programs\Python\Python314\python.exe`.

**متوسط:**

```bash
mkdir exercises
cd exercises
echo print\("ملف أول"\) > a.py
echo print\("ملف تاني"\) > b.py
echo print\("ملف تالت"\) > c.py
python a.py && python b.py && python c.py
```

`&&` معناها "نفّذ التالي لو اللي قبله نجح". لو عايز تنفّذهم مهما حصل، استخدم `;` في bash أو `;` في PowerShell.

على ويندوز PowerShell، `echo` و`>` بيكتبوا بترميز UTF-16 في بعض الإصدارات، والبايثون بيقرا UTF-8 افتراضياً. لو طلع خطأ ترميز، اكتب الملفات من داخل بايثون نفسه، أو استخدم `Out-File -Encoding utf8`.

الطريقة الأضمن: ملف واحد بيستدعي التلاتة.

```python
import subprocess
import sys

for name in ["a.py", "b.py", "c.py"]:
    result = subprocess.run([sys.executable, name], capture_output=True, text=True)
    print(name, "->", result.stdout.strip())
```

`sys.executable` هو مسار نفس البايثون اللي بيشغّل السكربت، فمش محتاج تعرف المسار.

**تحدي:**

```bash
python -m venv env
```

بعدها التفعيل:
- ويندوز PowerShell: `.\env\Scripts\Activate.ps1`
- ويندوز CMD: `env\Scripts\activate.bat`
- لينكس/ماك: `source env/bin/activate`

اللي بيتغير في الـ Terminal: اسم البيئة بيظهر في أول السطر، زي `(env) C:\...`. وده مش مجرد شكل، ده معناه إن `python` و`pip` بقوا بيشاوروا على نسخة جوه `env` مش على النسخة العامة.

تحقق:

```bash
python -c "import sys; print(sys.prefix)"
```

قبل التفعيل بيطبع مسار البايثون العام، وبعد التفعيل بيطبع مسار الـ `env`. أي مكتبة بتعملها `pip install` وإنت مفعّل بتتسطب جوه `env` بس، وده اللي بيمنع تعارض النسخ بين مشاريعك.

للخروج: `deactivate`.

{{< /solution >}}

## بنستخدمه فين في الشغل

كل فريق ليه إعدادات موحدة: نفس إصدار Python، نفس الأدوات. لو إعدادك مختلف، الكود بيشتغل عندك ويفشل عند غيرك. عشان كده في ملفات زي `requirements.txt` و`.python-version`.

والـ VS Code هو المحرر الأشهر، بس المهم إنك تعرف تشتغل من الـ Terminal. لأن على السيرفرات مفيش VS Code، في Terminal بس.

{{< bit state="normal" >}}
لو التسطيب زهّلك، اعرف إن دي أكتر خطوة بيعاني فيها الناس، ومش لأنهم أغبياء. هي فعلاً فيها تفاصيل كتير. خدها خطوة خطوة، واختبر بعد كل خطوة.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">الـ PATH بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b4q1" value="1"><span>بيحفظ ملفات المشروع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b4q1" value="2"><span>قائمة مجلدات نظام التشغيل بيدوّر فيها على الأوامر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b4q1" value="3"><span>بيحدد سرعة النت</span></label>
</div>
<p class="quiz__explain">لما تكتب أمر، النظام بيدوّر عليه في مجلدات الـ PATH بالترتيب.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه لازم تفتح مجلد مش ملف في VS Code؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b4q2" value="1"><span>عشان الـ Terminal والإعدادات يشتغلوا على المشروع كله</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b4q2" value="2"><span>عشان الملفات تبقى أسرع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b4q2" value="3"><span>عشان VS Code مايشتغلش من غير كده</span></label>
</div>
<p class="quiz__explain">المجلد هو اللي بيحدد سياق المشروع والـ Terminal.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">إيه وظيفة الـ Interpreter؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b4q3" value="1"><span>بيترجم الكود لملف تنفيذي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b4q3" value="2"><span>بيحفظ الملفات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b4q3" value="3"><span>بينفذ الكود سطر بسطر</span></label>
</div>
<p class="quiz__explain">Python interpreter بينفذ سطر بسطر، مش بيطلع ملف تنفيذي.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">`pip install` نجح لكن الكود بيقول ModuleNotFoundError. أول حاجة تشك فيها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b4q4" value="1"><span>النت فصل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b4q4" value="2"><span>pip وpython بيشاوروا على نسختين مختلفتين</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b4q4" value="3"><span>المكتبة مش موجودة أصلاً</span></label>
</div>
<p class="quiz__explain">ده أشهر تعارض. الحل: شوف where python وwhere pip.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">أمر تشغيل ملف Python من الـ Terminal؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="b4q5" value="1"><span>run hello.py</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="b4q5" value="2"><span>start hello.py</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="b4q5" value="3"><span>python hello.py</span></label>
</div>
<p class="quiz__explain">بتكتب اسم المفسر وبعده اسم الملف.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: صفحة إعداد" >}}
اعمل ملف `setup.py` بيطبع تقرير عن بيئة التطوير عندك: إصدار Python، مكانها، نظام التشغيل، ومجلد الشغل الحالي.

**معايير النجاح:**
- بيشتغل من أي مجلد.
- بيطبع كل معلومة في سطر منفصل بليبل واضح.
- لو معلومة مش متاحة، بيطبع «غير متاح» بدل ما يوقع.
- التقرير مقروء لو بعته لصاحبك.

**تحدي إضافي:** خليه يكتب نفس التقرير في ملف `setup-report.txt` كمان.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين Python 2 وPython 3؟

**الإجابة:** Python 2 وقفت سنة 2020. أهم فرق كان `print` (كان جملة وبقى دالة)، وقسمة الأعداد (في 2 كان `5/2` بيساوي 2، وفي 3 بيساوي 2.5). لو حد بيقولك مشروع بـ Python 2، اسأله ليه، لأن ده دين تقني.
{{< /interview >}}

{{< summary >}}
- Python هي اللي بتنفذ. VS Code هو اللي بتكتب فيه. Terminal هو اللي بتأمر بيه.
- الـ PATH قائمة أماكن الويندوز بيدوّر فيها.
- اختبر بعد كل خطوة تسطيب.
- افتح مجلد في VS Code، مش ملف.
{{< /summary >}}

{{< again >}}
لو التسطيب لخبطك، امسح كل حاجة وابدأ تاني بالترتيب: Python، اختبر، VS Code، اختبر، مجلد، ملف، شغّل.

مش عيب تعيد. العيب إنك تكمل وإنت مش متأكد إن الأساس سليم.
{{< /again >}}

{{< grandma >}}
زي ما بتشتري تليفون جديد: بتفتحه، بتحط الشريحة، بتتأكد إن فيه شبكة، وبعدها بتبدأ تكلم. لو حاولت تكلم قبل الشريحة، مش هتزعل على التليفون، هتزعل على نفسك إنك مش متأكد من الخطوات.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
