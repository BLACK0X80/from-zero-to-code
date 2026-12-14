---
title: "مشروع من الأول للآخر"
level: "L6"
weight: 5
date: 2026-12-09
tags: ["project"]
description: "هنا بتجمع كل حاجة: فكرة، تصميم، كود، اختبار، نشر، وتوثيق. المشروع ده هو اللي هتكلم عنه في الانترفيو."
reviewed: false
---

{{< learn >}}
- تختار فكرة مشروع مناسبة لمستواك.
- تقسم المشروع لمراحل صغيرة.
- تعمل نشر حقيقي على الإنترنت.
- توثّق المشروع بحيث حد تاني يفهمه.
{{< /learn >}}

{{< prereq >}}
كل المستويات السابقة. والأفضل تكون خلصت درس Git وGitHub.
{{< /prereq >}}

## المشكلة

عندك معرفة نظرية، بس مفيش حاجة تشاور عليها. في الانترفيو، بتتكلم عن مفاهيم، ومفيش مشروع بيقول «ده شغل حقيقي».

المشكلة التانية: كل ما تبدأ مشروع، بيبقى كبير أوي، وبتوقف في النص. الأسباب: الفكرة واسعة، ومفيش خطة، ومفيش تعريف «خلصت».

## محاولتك الأولى

بتقول «هعمل تطبيق فيه كل حاجة». بعد أسبوع، بتعمل login. بعد أسبوعين، تعبت، وسيبت المشروع.

الحل: مشروع صغير **كامل** أفضل من مشروع كبير **ناقص**. الغرض مش العرض، الغرض الإثبات إنك تقدر تخلص.

## التشبيه

تخيل إنك بتخطط رحلة. مش بتحط كل مكان في العالم. بتختار مكان، وتخطط: أروح إزاي، أسكن فين، أعمل إيه.

لو رتبت كل التفاصيل من الأول، هتحس إنها مستحيلة. لو مشيت مرحلة مرحلة، بتوصل.

**فين التشبيه بيقف؟** الرحلة بتنتهي. المشروع بيكبر بعد ما ينشر، ومحتاج صيانة.

## الرسمة

```text
مراحل المشروع:

  1. الفكرة (ساعة)
     ↓
  2. المخطط (ساعتين)
     ↓
  3. MVP (3 أيام)      ← أصغر نسخة شغالة
     ↓
  4. ميزات (أسبوع)     ← إضافة وتستهلك
     ↓
  5. اختبار (يومين)
     ↓
  6. نشر (يوم)
     ↓
  7. توثيق (يوم)
     ↓
  مشروع مكتمل
```

```text
MVP (Minimum Viable Product):

  مش أصغر كود.
  أصغر نسخة بتعمل الوظيفة الأساسية من غير ما تقع.

  لو تطبيق مهام:
    MVP: تضيف مهمة، تشوفها، تمسحها.
    مش MVP: تصنيفات، أولويات، ترتيب، مشاركة، إشعارات.
```

## التتبع بالإيد

**اختيار الفكرة (معايير):**

```text
1. إنت بتستخدمها؟ (أسهل إنك تكمّل)
2. تقنية موجودة في مستواك؟
3. تنفع خلال 3-4 أسابيع؟
4. ليها عرض واضح (دقيقة واحدة)؟
5. مش مكررة حرفياً من درس (خد الفكرة، غيّر التنفيذ)
```

**أفكار مناسبة:**

| المستوى | الفكرة | الميزة الرئيسية |
|---|---|---|
| مبتدئ | قائمة مهام | CRUD + تخزين محلي |
| مبتدئ | حاسبة مصاريف | إدخال + تقارير |
| متوسط | مدير روابط | اختصار + إحصائيات |
| متوسط | متابعة تدريب | تسجيل + رسوم بيانية |
| متقدم | منصة أسئلة | مستخدمين + تصويت + بحث |
| متقدم | تحليل نص عربي | رفع + معالجة + نتيجة |

**المخطط (اكتبه في `PLAN.md`):**

```text
## الهدف
مساعدة الطلاب على تتبع ساعات المذاكرة.

## المستخدم
طالب بيذاكر 3-4 مواد.

## الميزات الأساسية (MVP)
- إضافة جلسة (مادة، دقائق، تاريخ)
- عرض إجمالي اليوم والأسبوع
- مسح جلسة

## مش في الـ MVP
- تسجيل دخول
- مشاركة
- إشعارات

## التقنيات
- Python + Flask
- SQLite
- HTML/CSS بسيط

## تعريف «خلصت»
- أقدر أضيف جلسة، وأشوف الإجمالي، وأمسح.
- شغال على الفون.
- منشور على الإنترنت.
- فيه README.
```

**جدول زمني واقعي (3 أسابيع):**

```text
الأسبوع 1:
  يوم 1-2: الإعداد والهيكل
  يوم 3-5: إضافة وعرض
  يوم 6-7: مسح وتعديل

الأسبوع 2:
  يوم 8-9: واجهة وتحسين
  يوم 10-11: اختبارات
  يوم 12-14: ميزة إضافية واحدة

الأسبوع 3:
  يوم 15-16: مراجعة الكود
  يوم 17: نشر
  يوم 18-19: توثيق
  يوم 20-21: احتياطي (دايماً في مفاجآت)
```

**النشر (خيارات):**

```text
1. GitHub Pages   (مواقع ثابتة: HTML/CSS/JS)
2. Render / Railway (تطبيقات فيها سيرفر)
3. Vercel / Netlify (Frontend + Functions)
4. VPS            (تحكم كامل، مسؤولية كاملة)
```

**الـ README (الأهم):**

```text
# اسم المشروع

سطر واحد: إيه المشروع.

## المشكلة
إيه اللي بيحله؟

## العرض التجريبي
رابط مباشر.

## الميزات
- ...
- ...

## التقنيات
- ...

## التشغيل المحلي
خطوات، أوامر.

## القرارات
ليه اخترت كذا؟ إيه البدائل؟

## إيه اللي اتعلمته
- ...

## الخطوات الجاية
- ...
```

## المعنى العلمي

**MVP** مصطلح من عالم الشركات الناشئة: أقل منتج بيدي قيمة حقيقية. الفكرة إن السوق بيحكم، مش إنت. بتطلق بسرعة، وبتتعلم.

**تعريف «خلصت» (Definition of Done):** لازم يكون مكتوب، وإلا المشروع بيكبر للأبد. «خلصت» ممكن يكون: كل الميزات الأساسية شغالة، فيه اختبارات، منشور، وفيه README.

**الـ Deployment:** النشر مش خطوة أخيرة، هو جزء من الشغل. النشر بيظهر مشاكل (مسارات، متغيرات بيئة، أداء) مش بتظهر محلياً.

**الـ Environment Variables:** المفاتيح والإعدادات بتتغير بين جهازك والسيرفر. متحطهاش في الكود.

**الـ Scope Creep:** كل ما تشتغل، بتلاقي ميزة «لازمة». ده بيقتل المشاريع. الحل: قائمة «مش دلوقتي» مكتوبة.

{{< warning title="غلطة شائعة: مشروع كبير أوي" >}}
أشهر سبب لفشل مشروع طالب: إنه اختار فكرة كبيرة (شبكة اجتماعية، متجر كامل، منصة تعليمية)، ووقف في النص.

المشروع الناقص مش بيدي انطباع كويس، حتى لو الكود حلو. المشروع الصغير الكامل بيدي انطباع أقوى بكتير.

القاعدة: اختار فكرة تقدر تخلصها في 3-4 أسابيع، وإنت بتشتغل ساعة-ساعتين في اليوم. لو مش متأكد، صغّر الفكرة للنص. بعد ما تخلص، كبّرها في نسخة تانية.

والمهم: مشروع منشور على الإنترنت + README واضح، أقوى من 10 مشاريع على جهازك.
{{< /warning >}}

## كود

```python
import json
import sqlite3
from datetime import date, timedelta
from pathlib import Path


class StudyTracker:
    def __init__(self, database="study.db"):
        self.connection = sqlite3.connect(database)
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject TEXT NOT NULL,
                minutes INTEGER NOT NULL CHECK (minutes > 0),
                day TEXT NOT NULL
            )
            """
        )
        self.connection.commit()

    def add_session(self, subject, minutes, day=None):
        day = day or date.today().isoformat()
        cursor = self.connection.execute(
            "INSERT INTO sessions (subject, minutes, day) VALUES (?, ?, ?)",
            (subject, minutes, day),
        )
        self.connection.commit()
        return cursor.lastrowid

    def remove_session(self, session_id):
        cursor = self.connection.execute(
            "DELETE FROM sessions WHERE id = ?", (session_id,)
        )
        self.connection.commit()
        return cursor.rowcount > 0

    def total_for_day(self, day=None):
        day = day or date.today().isoformat()
        row = self.connection.execute(
            "SELECT COALESCE(SUM(minutes), 0) FROM sessions WHERE day = ?", (day,)
        ).fetchone()
        return row[0]

    def total_for_week(self):
        start = date.today() - timedelta(days=6)
        row = self.connection.execute(
            "SELECT COALESCE(SUM(minutes), 0) FROM sessions WHERE day >= ?",
            (start.isoformat(),),
        ).fetchone()
        return row[0]

    def by_subject(self):
        rows = self.connection.execute(
            """
            SELECT subject, SUM(minutes) AS total
            FROM sessions
            GROUP BY subject
            ORDER BY total DESC
            """
        ).fetchall()
        return rows

    def close(self):
        self.connection.close()


def demo():
    path = Path("demo_study.db")
    if path.exists():
        path.unlink()

    tracker = StudyTracker("demo_study.db")
    tracker.add_session("رياضيات", 45)
    tracker.add_session("برمجة", 60)
    tracker.add_session("رياضيات", 30)

    print("إجمالي اليوم:", tracker.total_for_day(), "دقيقة")
    print("إجمالي الأسبوع:", tracker.total_for_week(), "دقيقة")
    for subject, total in tracker.by_subject():
        print(f"{subject}: {total} دقيقة")
    tracker.close()
    path.unlink()


demo()
```

`StudyTracker` بيوضح الحد الأدنى المفيد: إضافة، حذف، إجمالي، وتجميع. مفيش تسجيل دخول، ولا واجهة معقدة.

الـ `CHECK (minutes > 0)` بيمنع بيانات غلط على مستوى الداتابيز، مش بس في الكود.

`demo` بتمسح الداتابيز قبل وبعد، عشان تشغيل متكرر يبقى نضيف.

## التعقيد

| العملية | التعقيد |
|---|---|
| إضافة جلسة | O(1) |
| حذف جلسة | O(1) |
| إجمالي يوم | O(1) مع Index |
| إجمالي أسبوع | O(7) مع Index |
| تجميع بمادة | O(n) |

مع Index على `day`، الاستعلامات بتلمس عدد صغير من الصفوف.

## تمارين

**سهل:** أكمل `StudyTracker` بواجهة سطر أوامر: أوامر add وtotal وlist.

**متوسط:** اعمل واجهة ويب بسيطة (Flask) بتستخدم نفس الداتابيز.

**تحدي:** انشر المشروع على Render أو Railway، وضيف رابط مباشر في README.

{{< solution >}}

**سهل:** `StudyTracker` بواجهة سطر أوامر: `add` و`total` و`list`.

```python
import sqlite3
import tempfile
from datetime import date, timedelta
from pathlib import Path


db = Path(tempfile.gettempdir()) / "study_cli.db"
if db.exists():
    db.unlink()

connection = sqlite3.connect(str(db))
connection.execute(
    """
    CREATE TABLE IF NOT EXISTS sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject TEXT NOT NULL,
        minutes INTEGER NOT NULL CHECK (minutes > 0),
        day TEXT NOT NULL
    )
    """
)
connection.commit()


def add(subject, minutes, day=None):
    day = day or date.today().isoformat()
    cursor = connection.execute(
        "INSERT INTO sessions (subject, minutes, day) VALUES (?, ?, ?)",
        (subject, minutes, day),
    )
    connection.commit()
    return cursor.lastrowid


def total(day=None):
    day = day or date.today().isoformat()
    return connection.execute(
        "SELECT COALESCE(SUM(minutes), 0) FROM sessions WHERE day = ?", (day,)
    ).fetchone()[0]


def listing():
    return connection.execute(
        "SELECT id, subject, minutes, day FROM sessions ORDER BY id"
    ).fetchall()


def handle(command):
    parts = command.split()
    if not parts:
        return "أمر فاضي"
    if parts[0] == "add":
        if len(parts) != 3:
            return "الاستخدام: add <المادة> <دقايق>"
        subject, minutes = parts[1], parts[2]
        if not minutes.isdigit() or int(minutes) <= 0:
            return "الدقايق لازم رقم أكبر من صفر"
        return f"اتضاف #{add(subject, int(minutes))}"
    if parts[0] == "total":
        return f"إجمالي النهارده: {total()} دقيقة"
    if parts[0] == "list":
        rows = listing()
        if not rows:
            return "مفيش جلسات"
        return "\n".join(f"{row[0]}. {row[1]} - {row[2]} دقيقة - {row[3]}" for row in rows)
    return f"أمر مش معروف: {parts[0]}"


for command in ["add رياضيات 45", "add برمجة 60", "add رياضيات 30", "total", "list",
                "add برمجة 0", "add", "حذف 1"]:
    print(">", command)
    print(handle(command))
```

الناتج:
```text
> add رياضيات 45
اتضاف #1
> add برمجة 60
اتضاف #2
> add رياضيات 30
اتضاف #3
> total
إجمالي النهارده: 135 دقيقة
> list
1. رياضيات - 45 دقيقة - 2026-12-14
2. برمجة - 60 دقيقة - 2026-12-14
3. رياضيات - 30 دقيقة - 2026-12-14
> add برمجة 0
الدقايق لازم رقم أكبر من صفر
> add
الاستخدام: add <المادة> <دقايق>
> حذف 1
أمر مش معروف: حذف
```

**`45 + 60 + 30 = 135`.** مطابق لإجمالي `total`.

**`handle` بترجع نص، مش بتطبع.** الفرق مهم: الدالة اللي بترجع نص سهلة الاختبار، والدالة اللي بتطبع مش سهلة. لو حبيت تكتب اختبار، `assertEqual(handle("total"), "إجمالي النهارده: 135 دقيقة")` أسهل بكتير من قراءة `stdout`.

**`parts[0] == "add"` بيفصل الأمر عن الباقي.** `len(parts) != 3` بيمسك الحالات الغلط: `add` لوحده، أو `add رياضيات`، أو `add رياضيات 45 زيادة`.

**`minutes.isdigit()` قبل `int(minutes)`.** لو حاولت `int("abc")` من غير الفحص، هتاخد `ValueError` وهتقع الواجهة. الفحص بيرجّع رسالة مفهومة بدل traceback.

**`isdigit()` مش سحرية.** `"٤٥"` (أرقام عربية) بترجع `True` في بعض الحالات، و`int("٤٥")` بيرجّع `45`. و`"-5".isdigit()` بترجع `False`، فالسالب بيترفض من غير ما توصل لـ `CHECK`. ده مقصود.

**`CHECK (minutes > 0)` على مستوى الداتابيز:**

```python
try:
    connection.execute(
        "INSERT INTO sessions (subject, minutes, day) VALUES ('سالب', -5, '2026-12-14')"
    )
    connection.commit()
    print("accepted")
except sqlite3.IntegrityError as error:
    print("rejected:", error)
```

```text
rejected: CHECK constraint failed: minutes > 0
```

**الداتابيز رفضت السالب، مش الكود.** ده الفرق بين التحقق في طبقة واحدة والتحقق في طبقتين. لو حد فتح الداتابيز بأداة تانية، الـ `CHECK` لسه شغال.

**`COALESCE(SUM(minutes), 0)`:** لو مفيش صفوف، `SUM` بترجع `NULL`. `COALESCE` بتحوّلها `0`، عشان `total` ترجع رقم مش `None`.

**`total_for_week`:**

```python
today = date.today()
for offset in range(8):
    add("قديم", 10, (today - timedelta(days=offset)).isoformat())

start = today - timedelta(days=6)
week = connection.execute(
    "SELECT COALESCE(SUM(minutes), 0) FROM sessions WHERE day >= ?", (start.isoformat(),)
).fetchone()[0]
print("week", week)
```

```text
week 205
```

**التحقق بالإيد:** أضفت `10` دقايق لـ `8` أيام (`0` لـ `7`). الأسبوع بيغطي `0` لـ `6`، يعني `7` أيام × `10` = `70`. زائد `135` من الجلسات الأصلية = `205`. مطابق.

**اليوم `7` بره الأسبوع** (`start` = اليوم - 6). ده مقصود: `>= start` بتحسب 7 أيام بالظبط.

**`by_subject`:**

```text
[('قديم', 80), ('رياضيات', 75), ('برمجة', 60)]
```

**`رياضيات` = `45 + 30 = 75`، `برمجة` = `60`، `قديم` = `8 × 10 = 80`.** الترتيب تنازلي حسب الإجمالي، مطابق.

**متوسط:** واجهة ويب بتستخدم نفس الداتابيز.

النسخة دي بـ Flask، وبتشتغل على نفس schema بالظبط:

```python
import sqlite3
import tempfile
from pathlib import Path

import flask


db = Path(tempfile.gettempdir()) / "study_web.db"
if db.exists():
    db.unlink()


def connect():
    connection = sqlite3.connect(str(db))
    connection.row_factory = sqlite3.Row
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT NOT NULL,
            minutes INTEGER NOT NULL CHECK (minutes > 0),
            day TEXT NOT NULL
        )
        """
    )
    connection.commit()
    return connection


connect().close()
app = flask.Flask(__name__)


@app.get("/sessions")
def list_sessions():
    connection = connect()
    rows = connection.execute(
        "SELECT id, subject, minutes, day FROM sessions ORDER BY id"
    ).fetchall()
    connection.close()
    return flask.jsonify([dict(row) for row in rows])


@app.post("/sessions")
def add_session():
    payload = flask.request.get_json(silent=True) or {}
    subject = payload.get("subject")
    minutes = payload.get("minutes")
    if not subject or not isinstance(minutes, int) or minutes <= 0:
        return flask.jsonify({"error": "بيانات غير صالحة"}), 400
    connection = connect()
    cursor = connection.execute(
        "INSERT INTO sessions (subject, minutes, day) VALUES (?, ?, ?)",
        (subject, minutes, "2026-12-14"),
    )
    connection.commit()
    connection.close()
    return flask.jsonify({"id": cursor.lastrowid}), 201


@app.get("/total")
def total():
    connection = connect()
    value = connection.execute(
        "SELECT COALESCE(SUM(minutes), 0) FROM sessions"
    ).fetchone()[0]
    connection.close()
    return flask.jsonify({"total": value})


client = app.test_client()
print("post1", client.post("/sessions", json={"subject": "رياضيات", "minutes": 45}).status_code)
print("post2", client.post("/sessions", json={"subject": "برمجة", "minutes": 60}).status_code)
bad = client.post("/sessions", json={"subject": "رياضيات", "minutes": 0})
print("bad", bad.status_code, bad.get_json())
print("sessions", client.get("/sessions").get_json())
print("total", client.get("/total").get_json())
print("404", client.get("/nope").status_code)
```

الناتج:
```text
post1 201
post2 201
bad 400 {'error': 'بيانات غير صالحة'}
sessions [{'day': '2026-12-14', 'id': 1, 'minutes': 45, 'subject': 'رياضيات'}, {'day': '2026-12-14', 'id': 2, 'minutes': 60, 'subject': 'برمجة'}]
total {'total': 105}
404 404
```

**`201` للإضافة، `400` للبيانات الغلط، `200` للقراءة، `404` للمسار الغلط.** الأكواد دي هي الـ API، مش تفاصيل.

**`201 Created` مش `200 OK`:** `201` معناها «اتعمل مورد جديد». الـ client بيعرف من الكود إنه يقرأ الـ `id` من الرد.

**`test_client` بيشتغل من غير سيرفر.** Flask بيعمل request وهمي جوه نفس العملية، فتقدر تختبر الـ endpoints من غير `app.run`. ده اللي بيخلي اختبار الـ API ممكن من غير شبكة.

**`flask.request.get_json(silent=True) or {}`:** `silent=True` بترجع `None` بدل ما ترفع استثناء لو الـ body مش JSON. الـ `or {}` بتحوّل `None` لـ قاموس فاضي، فالـ `payload.get` مش هتقع.

**`isinstance(minutes, int)` مش `int(minutes)`:** لو الـ client بعت `"45"` كنص، `isinstance` بترفضه. ده مقصود: الـ JSON فيه أنواع، والقيمة لازم تكون رقم فعلاً.

**`row_factory = sqlite3.Row`:** بيخلي الصف يتقرأ بالاسم (`row["subject"]`) مش بالرقم (`row[1]`). أوضح، وأقل عرضة للخطأ لو ترتيب الأعمدة اتغير.

**`dict(row)`:** `sqlite3.Row` مش JSON-serializable مباشرة. `dict()` بتحوّلها قاموس عادي، و`jsonify` بتقدر تتعامل معاه.

**الفرق بين النسختين:** نفس الـ schema، نفس الـ SQL. اللي اتغير هو **الواجهة**. ده اللي بيخلي فصل طبقة الداتابيز عن الواجهة مفيد: `StudyTracker` في الدرس بيستخدم `self.connection`، والنسخة دي بتفتح اتصال لكل request.

**ليه اتصال لكل request؟** `sqlite3` مش thread-safe افتراضياً، و`Flask` بيخدم requests من threads مختلفة. اتصال مشترك واحد = أخطاء متقطعة. اتصال لكل request بطيء شوية، بس صحيح.

**تحدي:** النشر على Render أو Railway.

الجزء ده مش قابل للتشغيل من هنا، بس الملفات المطلوبة قابلة للفحص. الملفات الثلاثة اللي لازم تكون موجودة:

```text
project/
  app.py
  requirements.txt
  Procfile
```

**`requirements.txt`:**
```text
flask==3.1.3
gunicorn==23.0.0
```

**`Procfile`:**
```text
web: gunicorn app:app
```

**ملاحظة على قاعدة البيانات:** SQLite بيكتب في ملف. على Render وRailway، الملف بيتمسح مع كل deploy إلا لو حطيت `disk` (Render) أو `volume` (Railway). لو مش عايز تدفع لـ disk، استخدم Postgres المجاني.

**`gunicorn` مش بيشتغل على ويندوز.** للتشغيل المحلي، `flask run` كفاية. `gunicorn` للإنتاج على لينكس.

**`app:app`** معناها «ملف `app.py`، المتغير `app`». لو سميت الملف `main.py`، هتبقى `main:app`.

**التحقق من النشر:** رابط مباشر في README، وفحص إنه بيرد:

```python
import urllib.request

try:
    with urllib.request.urlopen("https://your-app.onrender.com/total", timeout=30) as response:
        print(response.status, response.read().decode("utf-8"))
except Exception as error:
    print("failed", type(error).__name__, error)
```

**`timeout=30` مش `5`:** الخطة المجانية بتنام بعد فترة خمول، وأول request بيصحّيها في `20-50` ثانية. `timeout` قصير هيعطيك فشل مش حقيقي.

**فخ:** أول deploy بيبني، وبعدها بيرد `502` لدقايق. متحكمش على النشر من أول محاولة.

**الدرس الحقيقي:** المشروع ده `~150` سطر. الحد الأدنى المفيد مش محتاج أكتر. اللي بيوقف الناس مش الكود، هو إنهم بيحاولوا يضيفوا auth و dashboard و tests قبل ما يكون عندهم شيء شغال.

**الترتيب الصح:**
1. `StudyTracker` بيشتغل من الترمينال.
2. واجهة سطر أوامر فوقه.
3. API فوقه.
4. نشر.
5. بس بعد كده، تحسينات.

كل خطوة بتشتغل قبل اللي بعدها. المشاريع اللي بتفشل هي اللي بتبدأ من الخطوة `4`.

{{< /solution >}}

## بنستخدمه فين في الشغل

- البورتفوليو (أهم حاجة في أول شغل).
- الانترفيو (بتتكلم عن قرارات حقيقية).
- التعلم (بتكتشف فجوات في معرفتك).
- المسابقات (مشاريع بتقدمها).
- العمل الحر (نماذج للعملاء).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه المشروع المنشور أقوى من المشروع المحلي؟ لأن النشر بيثبت حاجات مش بتظهر محلياً: إعداد البيئة، المسارات، الأداء الحقيقي، التعامل مع الأخطاء. ولأن أي حد يقدر يجربه في ثانية. ده بيدي مصداقية مش موجودة في «الكود على GitHub بس».
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">MVP معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cp1" value="1"><span>كل الميزات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cp1" value="2"><span>أصغر نسخة شغالة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cp1" value="3"><span>نسخة تجريبية بدون كود</span></label>
</div>
<p class="quiz__explain">بتعمل الوظيفة الأساسية.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">تعريف «خلصت» مهم ليه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cp2" value="1"><span>بيمنع المشروع من التمدد للأبد</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cp2" value="2"><span>بيخلي الكود أسرع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cp2" value="3"><span>بيقلل الميزات</span></label>
</div>
<p class="quiz__explain">حد واضح بيحميك.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Scope Creep معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cp3" value="1"><span>سرعة التطوير</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cp3" value="2"><span>حجم الكود</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cp3" value="3"><span>زيادة الميزات باستمرار</span></label>
</div>
<p class="quiz__explain">بيقتل المشاريع.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">README لازم فيه إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cp4" value="1"><span>كل سطر كود</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cp4" value="2"><span>المشكلة، التشغيل، والقرارات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cp4" value="3"><span>اسمك بس</span></label>
</div>
<p class="quiz__explain">حد تاني لازم يفهم.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">أهم خطوة بتفرق في البورتفوليو؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="cp5" value="1"><span>النشر + README واضح</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="cp5" value="2"><span>عدد الملفات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="cp5" value="3"><span>عدد الأسطر</span></label>
</div>
<p class="quiz__explain">حد يقدر يجربه فوراً.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مشروعك الكامل" >}}
نفّذ مشروع واحد من الأول للآخر.

**معايير النجاح:**
- `PLAN.md` فيه الهدف، الـ MVP، وتعريف «خلصت».
- 3 أسابيع كحد أقصى.
- كود على GitHub بتاريخ نضيف.
- منشور على الإنترنت برابط شغال.
- README كامل بكل الأقسام.
- 10 اختبارات على الأقل.
- عرض دقيقة واحدة (مكتوب) يشرح المشكلة والحل.

**تحدي إضافي:** اعمل فيديو 2 دقيقة بيعرض المشروع، وحطه في الـ README.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** كلمني عن مشروع عملته.

**الإجابة:** لازم تكون جاهز تحكي: إيه المشكلة، وإيه الحل، وليه اخترت التقنيات، وإيه أصعب حاجة، وإيه اللي كنت هتعمله غير كده.

اللي بيفرّقك: إنك تتكلم عن القرارات والمقايضات، مش عن الميزات. «استخدمت SQLite لأن البيانات صغيرة ومفيش تزامن» أقوى من «استخدمت SQLite». وتذكر حاجة اتعلمتها من مشكلة حقيقية (باج، أداء، نشر).
{{< /interview >}}

{{< summary >}}
- مشروع صغير كامل أقوى من كبير ناقص.
- MVP = أصغر نسخة مفيدة.
- تعريف «خلصت» بيحمي المشروع.
- النشر والتوثيق جزء من المشروع.
{{< /summary >}}

{{< again >}}
تخيل إنك بتحضر وجبة. مش بتحضر كل أكل العالم. بتختار طبق، وتجهزه كامل، وتقدمه. لو جهزت 10 أطباق ومكملتش ولا واحد، مفيش حاجة تتقدم. المشروع كده: طبق واحد كامل.
{{< /again >}}

{{< grandma >}}
زي ما تخيط قميص. بتخلصه، وبعدها بتلبسه. لو سيبت الخياطة في النص، مفيش قميص. المشروع كده: خلّصه، وانشره.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [The Twelve-Factor App](https://12factor.net/) — إعداد ونشر التطبيقات
- [SQLite Documentation](https://www.sqlite.org/docs.html) — SQL خفيف للتجريب
- [Google Engineering Practices](https://google.github.io/eng-practices/) — مراجعة الكود
