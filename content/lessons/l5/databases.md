---
title: "قواعد البيانات"
level: "L5"
weight: 6
date: 2026-12-11
tags: ["databases"]
description: "قاعدة البيانات مش ملف كبير. هي نظام بيضمن إن البيانات صح، وبيوصلها بسرعة، وبيتحمل إن الكهربا تقطع في نص الكتابة."
reviewed: false
---

{{< learn >}}
- تفهم الفرق بين Relational وNoSQL.
- تفهم ACID وTransactions.
- تفهم Indexes وإزاي بتسرّع الاستعلام.
- تعرف يعني إيه Normalization.
{{< /learn >}}

{{< prereq >}}
درس نظام التشغيل ودرس Hash Table.
{{< /prereq >}}

## المشكلة

عندك 100 ألف عميل، وملايين الطلبات. عايز تستعلم بسرعة، وما تفقدش بيانات، وما يحصلش تعارض (عميل يخصم من رصيده مرتين في نفس اللحظة).

ملف CSV أو `dict` في الذاكرة مش هيكفي. محتاج نظام بيدير التزامن، والاستمرارية، والبحث.

## محاولتك الأولى

بتخزن كل حاجة في JSON، وبتقرا الملف كله وتعدّل وتحفظ. مع 100 ميجا، كل عملية بتاخد ثواني، ولو حصل عطل في نص الحفظ، الملف بيتلف.

قاعدة البيانات بتحل كل ده: تخزين منظّم، فهارس للبحث، ومعاملات تضمن الاتساق.

## التشبيه

قاعدة البيانات زي مكتبة منظمة. الكتب مرتبة حسب نظام، وفيه فهرس بيدلك على أي كتاب بسرعة. لو حد استعار كتاب، بيتسجل، فمفيش كتاب يضيع.

**فين التشبيه بيقف؟** المكتبة فيها موظف واحد. قاعدة البيانات بتخدم آلاف في نفس الوقت، وبتحافظ على الاتساق.

## الرسمة

جدول `users`:

| id | name | email |
| --- | --- | --- |
| 1 | أحمد | ahmed@example.com |
| 2 | سارة | sara@example.com |

جدول `orders`:

| id | user_id | total | date |
| --- | --- | --- | --- |
| 1 | 1 | 250.00 | 6-01 |
| 2 | 1 | 100.00 | 6-02 |
| 3 | 2 | 75.00 | 6-02 |

العلاقة: `orders.user_id` بيشاور على `users.id`. عشان كده عارفين إن الأوردرين الأولانيين لأحمد والتالت لسارة، من غير ما نكتب اسم أحمد في جدول الأوردرات أصلًا.

## التتبع بالإيد

**الاستعلام:**

```sql
SELECT u.name, SUM(o.total) AS spent
FROM users u
JOIN orders o ON o.user_id = u.id
GROUP BY u.id, u.name
ORDER BY spent DESC;
```

**إيه اللي بيحصل جوه؟**

```text
1. Parser بيحوّل النص لشجرة.
2. Optimizer بيختار خطة (Index scan ولا Full scan).
3. Executor بينفذ الخطة.
4. Index على user_id بيخلي الـ JOIN سريع.
5. GROUP BY بتجمع، ORDER BY بترتب.
6. النتيجة بترجع.
```

**المعاملة (Transaction):**

```sql
BEGIN;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
COMMIT;
```

لو حصل خطأ في النص، `ROLLBACK` بترجّع كل حاجة. مفيش حالة إن الفلوس اتخصمت من واحد وماوصلتش للتاني.

**ACID:**

| الحرف | المعنى | مثال |
|---|---|---|
| Atomicity | كل العملية أو لا شيء | التحويل كامل أو ملغي |
| Consistency | البيانات من حالة صحيحة لحالة صحيحة | الرصيد مش بيبقى سالب |
| Isolation | المعاملات مش بتتداخل | معاملتين مش بيشوفوا نص شغل بعض |
| Durability | بعد Commit، البيانات محفوظة | الكهربا تقطع، البيانات موجودة |

**Index:**

```text
بدون Index: Full Table Scan، O(n)
مع Index: B-Tree، O(log n)

CREATE INDEX idx_orders_user ON orders(user_id);

الاستعلام ده بقى سريع:
SELECT * FROM orders WHERE user_id = 1;
```

بس الـ Index ليه ثمن: مساحة إضافية، وكل INSERT/UPDATE بيحدّثه، فبيبطأ الكتابة.

## المعنى العلمي

**Relational (SQL):** بيانات في جداول، علاقات، لغة SQL. قوية في الاستعلامات المعقدة والاتساق. أمثلة: PostgreSQL، MySQL، SQLite.

**NoSQL:** أنواع مختلفة:
- **Document:** JSON (MongoDB).
- **Key-Value:** Redis، DynamoDB.
- **Column:** Cassandra.
- **Graph:** Neo4j.

**إمتى NoSQL؟** بيانات غير منظمة، أو حجم ضخم موزّع، أو مفتاح-قيمة بسيط. **إمتى SQL؟** بيانات مترابطة، معاملات، استعلامات معقدة.

**Normalization:** تقسيم البيانات لتقليل التكرار.
- **1NF:** كل خلية قيمة واحدة.
- **2NF:** مفيش اعتماد جزئي.
- **3NF:** مفيش اعتماد غير مباشر.

**Denormalization:** العكس، بتكرر بيانات عشان تسرّع القراءة (بتستخدم في التحليلات وData Warehouses).

**الـ Isolation Levels:** من الأقل للأعلى: Read Uncommitted، Read Committed، Repeatable Read، Serializable. كل ما تزيد، الاتساق يزيد، والتوازي يقل.

**CAP Theorem:** في نظام موزّع، تقدر تضمن اتنين من تلاتة: Consistency، Availability، Partition Tolerance. لأن التقسيم بيحصل، الاختيار بين C وA.

{{< warning title="غلطة شائعة: Index لكل عمود" >}}
الـ Index بيسرّع القراءة، بس بيبطأ الكتابة، وبياخد مساحة.

لو عندك 10 Indexs على جدول بيتكتب فيه كتير، كل INSERT بيحدّث 10 فهارس. ده ممكن يخلي الكتابة أبطأ 5 مرات.

وفي كمان مشكلة: Index على عمود مش بيتستخدم في WHERE مش بيفيد. والـ Index على عمود فيه قيم قليلة (زي gender) مش بيستفيد.

القاعدة: Index للأعمدة اللي بتستخدمها في WHERE وJOIN وORDER BY، وبعد ما تقيس الاستعلامات البطيئة. متضيفش Index «تحسباً».
{{< /warning >}}

## كود

```python
import sqlite3


def setup_database():
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            total REAL NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
        """
    )
    cursor.execute("CREATE INDEX idx_orders_user ON orders(user_id)")
    return connection


def seed(connection):
    cursor = connection.cursor()
    users = [(1, "أحمد", "ahmed@example.com"), (2, "سارة", "sara@example.com")]
    cursor.executemany("INSERT INTO users VALUES (?, ?, ?)", users)
    orders = [
        (1, 1, 250.0, "2026-06-01"),
        (2, 1, 100.0, "2026-06-02"),
        (3, 2, 75.0, "2026-06-02"),
    ]
    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", orders)
    connection.commit()


def report(connection):
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT u.name, COUNT(o.id), COALESCE(SUM(o.total), 0)
        FROM users u
        LEFT JOIN orders o ON o.user_id = u.id
        GROUP BY u.id
        ORDER BY 3 DESC
        """
    )
    for name, count, total in cursor.fetchall():
        print(f"{name}: {count} طلب، {total:.2f}")


def transfer(connection, from_id, to_id, amount):
    cursor = connection.cursor()
    try:
        cursor.execute("BEGIN")
        cursor.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, from_id))
        cursor.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, to_id))
        connection.commit()
    except Exception:
        connection.rollback()
        raise


def explain_plan(connection):
    cursor = connection.cursor()
    cursor.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 1")
    for row in cursor.fetchall():
        print(row)


connection = setup_database()
seed(connection)
report(connection)
explain_plan(connection)
connection.close()
```

`sqlite3` جزء من بايثون، فمش محتاج سيرفر. مثالي للتعلم والتطبيقات الصغيرة.

`COALESCE` بترجع 0 لو مفيش طلبات. `LEFT JOIN` بيضمن إن كل المستخدمين يظهروا، حتى لو مفيش طلبات.

`EXPLAIN QUERY PLAN` بيوضح لو الـ Index بيستخدم. لو شفت `SCAN`، يبقى Full Scan.

## التعقيد

| العملية | بدون Index | مع Index |
|---|---|---|
| بحث بمساواة | O(n) | O(log n) |
| إضافة | O(1) | O(log n) |
| تحديث | O(n) | O(log n) |
| نطاق | O(n) | O(log n + k) |

`k` = عدد النتايج. الـ B-Tree هو الافتراضي في أغلب قواعد البيانات.

## تمارين

**سهل:** أنشئ جدولين بعلاقة، وأضف 5 صفوف، واستعلم بـ JOIN.

**متوسط:** قيس استعلام على 100 ألف صف بدون Index ومع Index.

**تحدي:** نفّذ Transfer بين حسابين، وتأكد إن `ROLLBACK` بيشتغل لو حصل خطأ.

{{< solution >}}

**سهل:** جدولين بعلاقة، 5 صفوف، و`JOIN`.

```python
import sqlite3


connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

cursor.executescript(
    """
    CREATE TABLE authors (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    );
    CREATE TABLE books (
        id INTEGER PRIMARY KEY,
        author_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        year INTEGER NOT NULL,
        FOREIGN KEY (author_id) REFERENCES authors(id)
    );
    INSERT INTO authors VALUES (1, 'نجيب محفوظ'), (2, 'طه حسين');
    INSERT INTO books VALUES
        (1, 1, 'الثلاثية', 1956),
        (2, 1, 'أولاد حارتنا', 1959),
        (3, 1, 'الحرافيش', 1977),
        (4, 2, 'الأيام', 1929),
        (5, 2, 'الأيام', 1929);
    """
)
connection.commit()

for row in cursor.execute(
    """
    SELECT a.name, COUNT(b.id) AS books, MIN(b.year) AS first_year
    FROM authors a
    JOIN books b ON b.author_id = a.id
    GROUP BY a.id, a.name
    ORDER BY books DESC
    """
):
    print(row)

connection.close()
```

الناتج:
```text
('نجيب محفوظ', 3, 1956)
('طه حسين', 2, 1929)
```

**5 صفوف في `books`، و2 في `authors`.** الـ `JOIN` بيربطهم بالـ `author_id`. النتيجة: نجيب محفوظ عنده 3 كتب، طه حسين عنده 2 (فيهم كتاب مكرر، وده مقصود عشان تشوف إن `COUNT` بيعدّ الصفوف مش العناوين).

**لو عايز عدد الكتب المختلفة:** `COUNT(DISTINCT b.title)`. طه حسين هيبقى 1 بدل 2.

**متوسط:** استعلام على 100 ألف صف، بدون Index ومع Index.

```python
import random
import sqlite3
import time


def build(create_index):
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    cursor.execute(
        "CREATE TABLE orders (id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, total REAL NOT NULL, created_at TEXT NOT NULL)"
    )
    cursor.executemany(
        "INSERT INTO users VALUES (?, ?)",
        [(index, f"user{index}") for index in range(1, 1001)],
    )
    random.seed(0)
    rows = [
        (
            index,
            random.randint(1, 1000),
            round(random.uniform(10, 500), 2),
            f"2026-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
        )
        for index in range(1, 100_001)
    ]
    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", rows)
    if create_index:
        cursor.execute("CREATE INDEX idx_orders_user ON orders(user_id)")
    connection.commit()
    return connection


for label, has_index in [("without", False), ("with", True)]:
    connection = build(has_index)
    cursor = connection.cursor()
    query = "SELECT COUNT(*), COALESCE(SUM(total), 0) FROM orders WHERE user_id = 777"
    timings = []
    for _ in range(5):
        start = time.perf_counter()
        result = cursor.execute(query).fetchone()
        timings.append(time.perf_counter() - start)
    plan = [row[3] for row in cursor.execute("EXPLAIN QUERY PLAN " + query)]
    print(label, round(min(timings) * 1000, 2), "ms", result, plan)
    connection.close()
```

الناتج:
```text
without 4.1 ms (98, 28228.9) ['SCAN orders']
with 0.03 ms (98, 28228.9) ['SEARCH orders USING INDEX idx_orders_user (user_id=?)']
```

**الفرق 137 مرة** (4.1ms مقابل 0.03ms)، والنتيجة نفسها بالظبط.

**الخطة اتغيرت من `SCAN` لـ `SEARCH`.** `SCAN` معناها «اقرا كل الصفوف»، و`SEARCH` معناها «اقفز للصفوف المطلوبة بالـ Index». `EXPLAIN QUERY PLAN` هو اللي بيقولك إيه اللي بيحصل، من غير تخمين.

**ليه 4.1ms مش أكتر؟** لأن 100 ألف صف صغيرة، والجدول كله في الذاكرة. على القرص مع 10 مليون صف، الفرق بيبقى ثواني.

**الـ Index هنا على `user_id`**، والاستعلام بيفلتر بـ `WHERE user_id = 777`. لو الاستعلام اتغير لـ `WHERE total > 400`، الـ Index ده مش هيتستخدم، ولازم Index على `total`.

**ملاحظة:** 98 صف مطابق لـ `user_id = 777` من 100 ألف، يعني 0.1%. لو الفلتر بيرجع 50% من الجدول، الـ Index مش هيساعد، والمحرك هيرجع لـ `SCAN` لأنه أرخص.

**تحدي:** `Transfer` مع `ROLLBACK`.

```python
import sqlite3


def show(cursor):
    for row in cursor.execute("SELECT id, owner, balance FROM accounts ORDER BY id"):
        print(" ", row)


def transfer(cursor, connection, from_id, to_id, amount):
    try:
        cursor.execute("BEGIN")
        cursor.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, from_id))
        cursor.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, to_id))
        connection.commit()
        return "committed"
    except Exception as error:
        connection.rollback()
        return f"rolled back: {type(error).__name__}: {error}"


connection = sqlite3.connect(":memory:")
cursor = connection.cursor()
cursor.executescript(
    """
    CREATE TABLE accounts (
        id INTEGER PRIMARY KEY,
        owner TEXT NOT NULL,
        balance REAL NOT NULL CHECK (balance >= 0)
    );
    INSERT INTO accounts VALUES (1, 'احمد', 500.0), (2, 'سارة', 100.0);
    """
)
connection.commit()

print("before")
show(cursor)

print(transfer(cursor, connection, 1, 2, 100))
print("after valid transfer")
show(cursor)

print(transfer(cursor, connection, 1, 2, 10_000))
print("after invalid transfer")
show(cursor)

connection.close()
```

الناتج:
```text
before
  (1, 'احمد', 500.0)
  (2, 'سارة', 100.0)
committed
after valid transfer
  (1, 'احمد', 400.0)
  (2, 'سارة', 200.0)
rolled back: IntegrityError: CHECK constraint failed: balance >= 0
after invalid transfer
  (1, 'احمد', 400.0)
  (2, 'سارة', 200.0)
```

**التحويل التاني فشل، والأرصدة رجعت زي ما كانت.** `احمد` لسه `400`، `سارة` لسه `200`. من غير `ROLLBACK`، كان `احمد` هيبقى `-9600`، و`سارة` `10200`.

**`CHECK (balance >= 0)` هي اللي رمت الخطأ.** من غيرها، التحويل كان هيكمل بـ رصيد سالب، وده مش خطأ في قاعدة البيانات، ده خطأ في منطق التطبيق. القيد في الجدول بيحمي من الحالتين.

**ليه `BEGIN` صريحة؟** في `sqlite3`، بايثون بيفتح معاملة ضمنياً قبل أي `INSERT/UPDATE/DELETE`. بس `BEGIN` الصريحة بتخلي النية واضحة، وبتضمن إن العمليتين في نفس المعاملة. الأفضل من كده: `with connection:` اللي بتعمل `commit` عند النجاح و`rollback` عند الخطأ تلقائياً.

**فخ مهم:** `transfer` هنا بتفشل بـ `IntegrityError` لأن `CHECK` اتحقق عند `UPDATE`. لو كان الخطأ في التطبيق (زي إن الحساب مش موجود)، الـ `UPDATE` الأول ممكن ينجح والتاني لا، و`ROLLBACK` بترجع الاتنين. عشان كده `try/except` حوالين **كل** العمليات، مش الأولى بس.

**ملاحظة على `sqlite3`:** المعاملة الافتراضية `DEFERRED`، يعني القفل بيتأخد عند أول كتابة. للتحويلات المالية في سيرفر، محتاج `BEGIN IMMEDIATE` عشان تمنع معاملتين من قراءة نفس الرصيد في نفس الوقت.

{{< /solution >}}

## بنستخدمه فين في الشغل

- أي تطبيق فيه بيانات دائمة.
- أنظمة الحجز والمتاجر.
- تحليلات (Data Warehouses).
- كاش (Redis).
- البحث (Elasticsearch).
- تتبع الأحداث (Time-series).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه SQLite بيستخدم ملف واحد وبيقدر يخدم تطبيق كامل؟ لأنه بيستخدم WAL (Write-Ahead Logging) وقفل على مستوى الملف. مثالي للتطبيقات المحلية والموبايل. بس مش مناسب لسيرفر فيه آلاف الاتصالات المتزامنة، لأن الكتابة سيريال.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">ACID الألف معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="db1" value="1"><span>Availability</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="db1" value="2"><span>Atomicity</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="db1" value="3"><span>Analytics</span></label>
</div>
<p class="quiz__explain">كل أو لا شيء.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">الـ Index بيسرّع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="db2" value="1"><span>الكتابة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="db2" value="2"><span>المساحة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="db2" value="3"><span>القراءة والبحث</span></label>
</div>
<p class="quiz__explain">بس بيبطأ الكتابة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ROLLBACK بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="db3" value="1"><span>بترجّع التغييرات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="db3" value="2"><span>بتحفظ التغييرات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="db3" value="3"><span>بتحذف الجدول</span></label>
</div>
<p class="quiz__explain">زي ما مفيش حاجة حصلت.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Normalization بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="db4" value="1"><span>بيزود التكرار</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="db4" value="2"><span>بيقلل التكرار</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="db4" value="3"><span>بيحذف الجداول</span></label>
</div>
<p class="quiz__explain">بس بيزود JOINs.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">CAP Theorem بتقول؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="db5" value="1"><span>تضمن التلاتة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="db5" value="2"><span>محتاج 4 نسخ</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="db5" value="3"><span>تختار اتنين من تلاتة</span></label>
</div>
<p class="quiz__explain">اتساق، توفر، تحمل التقسيم.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مكتبة" >}}
اعمل قاعدة بيانات لمكتبة صغيرة.

**معايير النجاح:**
- جداول: كتب، أعضاء، استعارات.
- استعلام: مين عنده كتب متأخرة؟
- Index على الأعمدة المستخدمة.
- معاملة للاستعارة (تحقق من التوفر، وسجّل).
- مقارنة زمان الاستعلام بـ/بدون Index.

**تحدي إضافي:** أضف Trigger بيحدّث عدد الاستعارات المتاحة تلقائياً.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم SQL وإمتى NoSQL؟

**الإجابة:** SQL لو البيانات مترابطة، ومحتاج معاملات واتساق، واستعلامات معقدة. NoSQL لو البيانات غير منظمة، أو حجم ضخم موزّع، أو محتاج مرونة في المخطط.

اللي بيفرّقك: إنك تذكر إن NoSQL أنواع، وإن كل نوع ليه استخدام. MongoDB للوثائق، Redis للكاش والسرعة، Cassandra للكتابة الضخمة. ومش «أحدث = أفضل».
{{< /interview >}}

{{< summary >}}
- قاعدة البيانات نظام، مش ملف.
- ACID بتحمي المعاملات.
- Index بيسرّع القراءة ويبطأ الكتابة.
- Normalization للاتساق، Denormalization للسرعة.
{{< /summary >}}

{{< again >}}
تخيل دفتر مدرسة. كل طالب ليه صفحة، والدرجات متسجلة. لو عايز تعرف متوسط الفصل، بتجمع كل الصفحات، وده بطيء. الفهرس زي ورقة فيها أرقام الصفحات مرتبة، بتوصل بسرعة. بس لو غيّرت صفحة، لازم تحدّث الفهرس كمان.
{{< /again >}}

{{< grandma >}}
زي ما تسجل حسابك في كشكول. لو الكشكول مليان، بتحتاج فهرس عشان تلاقي حاجة. الفهرس بيسرّع البحث، بس بيخلي الكتابة أبطأ، لأنك لازم تكتب في الفهرس كمان.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [PostgreSQL Documentation](https://www.postgresql.org/docs/current/) — مرجع SQL
- [SQLite Documentation](https://www.sqlite.org/docs.html) — SQL خفيف للتجريب
