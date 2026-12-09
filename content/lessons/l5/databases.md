---
title: "قواعد البيانات"
level: "L5"
weight: 6
date: 2026-06-14
tags: ["databases"]
description: "قاعدة البيانات مش ملف كبير. هي نظام بيضمن إن البيانات صح، وبيوصلها بسرعة، وبيتحمل إن الكهربا تقطع في نص الكتابة."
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

```text
جدولين:

users
+----+--------+-------------------+
| id | name   | email             |
+----+--------+-------------------+
| 1  | أحمد   | ahmed@example.com |
| 2  | سارة   | sara@example.com  |
+----+--------+-------------------+

orders
+----+---------+--------+-------+
| id | user_id | total  | date  |
+----+---------+--------+-------+
| 1  | 1       | 250.00 | 6-01  |
| 2  | 1       | 100.00 | 6-02  |
| 3  | 2       | 75.00  | 6-02  |
+----+---------+--------+-------+

العلاقة: orders.user_id → users.id
```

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
