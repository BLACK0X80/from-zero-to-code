---
title: "SQL عملي"
level: "L5"
weight: 7
date: 2026-12-11
tags: ["databases", "sql"]
description: "SQL مش أوامر بتحفظها. هي طريقة بتقول بيها للداتابيز عايز إيه، وهي بتقرر تجيبه إزاي. الفرق ده بيوفر عليك ساعات."
reviewed: false
---

{{< learn >}}
- تكتب استعلامات من SELECT لحد JOIN وGROUP BY.
- تفهم ترتيب التنفيذ الحقيقي للاستعلام.
- تفرّق بين WHERE وHAVING.
- تعرف إزاي تقرا EXPLAIN وتحسّن استعلام بطيء.
{{< /learn >}}

{{< prereq >}}
درس قواعد البيانات.
{{< /prereq >}}

## المشكلة

عندك استعلام بيرجع 50 ألف صف، وبياخد 12 ثانية، والـ API بيقع. الـ SQL شكله صح، بس السيرفر بيدوّر في الجدول كله.

محتاج تفهم إيه اللي الداتابيز بتعمله فعلاً، مش بس تكتب جملة صحيحة.

## محاولتك الأولى

بتكتب:

```sql
SELECT * FROM orders WHERE YEAR(created_at) = 2026;
```

شغال، بس بطيء جداً، لأنك حطيت الدالة على العمود. الـ Index على `created_at` بقى مش مستخدم، والداتابيز بتحسب الدالة لكل صف.

الحل: خلي العمود لوحده على الشمال، واستخدم نطاق.

## التشبيه

SQL زي ما تطلب من طباخ. إنت بتقول «عايز طبق فيه كذا وكذا»، مش بتقول له «سخّن الزيت، حط البصل، حرّك». هو بيقرر إزاي ينفذ.

عشان كده نفس الطلب ممكن يتنفذ بطرق مختلفة، وبسرعة مختلفة. الـ Optimizer هو الطباخ اللي بيختار أسرع طريقة.

**فين التشبيه بيقف؟** الطباخ بيعرف الطريقة الوحيدة. الداتابيز عندها خطط كتير، وممكن تختار الخطة الغلط لو الإحصائيات قديمة.

## الرسمة

| الخطوة | ترتيب الكتابة | ترتيب التنفيذ الحقيقي |
| --- | --- | --- |
| 1 | SELECT | FROM |
| 2 | FROM | JOIN |
| 3 | JOIN | WHERE |
| 4 | WHERE | GROUP BY |
| 5 | GROUP BY | HAVING |
| 6 | HAVING | SELECT |
| 7 | ORDER BY | ORDER BY |
| 8 | LIMIT | LIMIT |

الفرق ده بيشرح ليه:

- مينفعش تستخدم `alias` في `WHERE`، لأن `SELECT` بتنفذ بعد `WHERE`.
- `HAVING` بيشتغل بعد التجميع، عشان كده بيقدر يفلتر على نتايج `GROUP BY`.
- `LIMIT` بيقلل الشغل في الآخر، مش في الأول.

## التتبع بالإيد

**جدولين:**

```text
customers                    orders
+----+-------+              +----+-------------+--------+
| id | name  |              | id | customer_id | total  |
+----+-------+              +----+-------------+--------+
| 1  | أحمد  |              | 1  | 1           | 250.0  |
| 2  | سارة  |              | 2  | 1           | 100.0  |
| 3  | منى   |              | 3  | 2           | 75.0   |
+----+-------+              +----+-------------+--------+
```

**استعلام: العملاء اللي صرفوا أكتر من 200:**

```sql
SELECT c.name, SUM(o.total) AS spent
FROM customers c
JOIN orders o ON o.customer_id = c.id
WHERE o.total > 0
GROUP BY c.id, c.name
HAVING SUM(o.total) > 200
ORDER BY spent DESC;
```

**التنفيذ خطوة بخطوة:**

```text
1. FROM: customers (3 صفوف)
2. JOIN: orders (3 صفوف) → 3 صفوف متطابقة
   أحمد-250، أحمد-100، سارة-75
3. WHERE: total > 0 → كلهم
4. GROUP BY c.id: 
   أحمد: [250، 100] = 350
   سارة: [75] = 75
5. HAVING > 200: أحمد بس
6. SELECT: name، spent
7. ORDER BY: صف واحد
```

**النتيجة:**

```text
أحمد | 350.0
```

**WHERE vs HAVING:**

| البند | بيشتغل على | بيستخدم إمتى |
|---|---|---|
| WHERE | صفوف قبل التجميع | فلترة عادية |
| HAVING | مجموعات بعد التجميع | فلترة على SUM/COUNT |

**أنواع الـ JOIN:**

```text
INNER JOIN:  الصفوف اللي موجودة في الاتنين
LEFT JOIN:   كل اليسار + المطابق من اليمين (أو NULL)
RIGHT JOIN:  كل اليمين + المطابق من اليسار
FULL JOIN:   الاتنين (مش موجود في MySQL، بيتعمل بـ UNION)
CROSS JOIN:  كل صف مع كل صف (حاصل ضرب)
```

## المعنى العلمي

**SQL** لغة وصفية (Declarative): بتقول إيه المطلوب، مش إزاي. المحرك بيختار الخطة.

**الـ Optimizer** بيقارن خطط: Full Scan، Index Scan، Index Seek، Nested Loop، Hash Join، Merge Join. بيستخدم إحصائيات (عدد الصفوف، توزيع القيم) عشان يقدّر التكلفة.

**متى الـ Index بيتجاهل؟**

- لو الدالة على العمود (`YEAR(col) = 2026`).
- لو مقارنة ضمنية بين أنواع مختلفة (نص مع رقم).
- لو الجدول صغير جداً (الـ Scan أرخص).
- لو النتيجة بترجع نسبة كبيرة من الجدول (أكتر من 10-20%).
- لو الإحصائيات قديمة، المحرك بيختار غلط.

**الـ Subquery vs JOIN:** أغلب الحالات JOIN أسرع، لكن `EXISTS` و`IN` ليهم حالات أفضل. القاعدة: قيس، متخمّنش.

**الـ Window Functions:** بتحسب على مجموعة من غير ما تدمج الصفوف. مثال: ترتيب العملاء حسب الصرف من غير GROUP BY.

```sql
SELECT name, total,
       RANK() OVER (ORDER BY total DESC) AS position
FROM orders;
```

**الـ CTE (`WITH`)** بيخلي الاستعلام المعقد مقروء. مش دايماً أسرع، لكن أوضح.

{{< warning title="غلطة شائعة: SELECT * في الإنتاج" >}}
`SELECT *` بياخد كل الأعمدة، حتى اللي مش محتاجها. ده بيكلّف نقل، وبيشتغل ضد الـ Covering Index، وممكن يكسر الكود لو الأعمدة اتغيرت.

والأخطر: لو فيه عمود كبير (نص طويل أو JSON)، كل صف بياخد مساحة. مع 100 ألف صف، الفرق بيبقى مئات الميجا.

القاعدة: اكتب الأعمدة اللي محتاجها. ولو بتقرا لتحسب، خلي الـ Index يغطيها.

وفي نفس السياق: `OFFSET` الكبير بطيء لأنه بيقرا ويتخطى. للـ Pagination استخدم `WHERE id > last_id`.
{{< /warning >}}

## كود

```python
import sqlite3


def setup():
    connection = sqlite3.connect(":memory:")
    cursor = connection.cursor()
    cursor.executescript(
        """
        CREATE TABLE customers (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        );
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            total REAL NOT NULL,
            created_at TEXT NOT NULL
        );
        INSERT INTO customers VALUES (1, 'أحمد'), (2, 'سارة'), (3, 'منى');
        INSERT INTO orders VALUES
            (1, 1, 250.0, '2026-01-10'),
            (2, 1, 100.0, '2026-02-15'),
            (3, 2, 75.0, '2026-02-20'),
            (4, 3, 500.0, '2026-03-01');
        """
    )
    return connection


def top_customers(connection):
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT c.name, SUM(o.total) AS spent, COUNT(o.id) AS orders_count
        FROM customers c
        JOIN orders o ON o.customer_id = c.id
        GROUP BY c.id, c.name
        HAVING SUM(o.total) > 100
        ORDER BY spent DESC
        """
    )
    return cursor.fetchall()


def monthly_report(connection):
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT substr(created_at, 1, 7) AS month,
               COUNT(*) AS orders_count,
               SUM(total) AS revenue
        FROM orders
        WHERE created_at >= '2026-02-01'
        GROUP BY month
        ORDER BY month
        """
    )
    return cursor.fetchall()


def running_total(connection):
    cursor = connection.cursor()
    cursor.execute(
        """
        SELECT id, total,
               SUM(total) OVER (ORDER BY id) AS running
        FROM orders
        """
    )
    return cursor.fetchall()


def explain(connection):
    cursor = connection.cursor()
    cursor.execute("CREATE INDEX idx_orders_customer ON orders(customer_id)")
    cursor.execute(
        "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1"
    )
    return cursor.fetchall()


connection = setup()
print(top_customers(connection))
print(monthly_report(connection))
print(running_total(connection))
for row in explain(connection):
    print(row)
connection.close()
```

`top_customers` بيجمع ويفلتر بعد التجميع (`HAVING`). `monthly_report` بيستخدم `substr` على التاريخ عشان يجمع بالشهر، وفيه `WHERE` قبل التجميع.

`running_total` بيستخدم `OVER (ORDER BY id)` — ده Window Function بيتحسب على كل الصفوف من الأول للصف الحالي.

## التعقيد

| العملية | بدون Index | مع Index |
|---|---|---|
| WHERE بمساواة | O(n) | O(log n) |
| Range Scan | O(n) | O(log n + k) |
| JOIN | O(n × m) | O(n log m) |
| GROUP BY | O(n log n) | O(n log n) |
| ORDER BY | O(n log n) | O(n log n) |

`k` = عدد الصفوف المطابقة. JOIN ممكن يستخدم Hash Join بـ O(n + m) لو الذاكرة كفاية.

## تمارين

**سهل:** اكتب استعلام بيرجع العملاء اللي معملوش ولا طلب (LEFT JOIN + IS NULL).

**متوسط:** اكتب استعلام بيرجع لكل شهر أعلى عميل صرف، باستخدام Window Function.

**تحدي:** عندك استعلام بياخد 3 ثواني. اقرا `EXPLAIN QUERY PLAN`، ولاقي الـ Full Scan، وضيف الـ Index المناسب، وقيس الفرق.

{{< solution >}}

**سهل:** العملاء اللي معملوش ولا طلب، بـ `LEFT JOIN` و`IS NULL`.

```python
import sqlite3

connection = sqlite3.connect(":memory:")
cursor = connection.cursor()
cursor.executescript(
    """
    CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
    CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL, total REAL NOT NULL, created_at TEXT NOT NULL);
    INSERT INTO customers VALUES (1, 'احمد'), (2, 'سارة'), (3, 'منى'), (4, 'كريم');
    INSERT INTO orders VALUES
        (1, 1, 250.0, '2026-01-10'),
        (2, 1, 100.0, '2026-02-15'),
        (3, 2, 75.0, '2026-02-20'),
        (4, 3, 500.0, '2026-03-01'),
        (5, 3, 25.0, '2026-03-11'),
        (6, 2, 300.0, '2026-01-05');
    """
)

for row in cursor.execute(
    """
    SELECT c.id, c.name
    FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.id
    WHERE o.id IS NULL
    """
):
    print(row)
```

الناتج:
```text
(4, 'كريم')
```

**`كريم` بس، وده صح.** عنده `id = 4` ومفيش له ولا صف في `orders`.

**ليه `LEFT JOIN` مش `INNER JOIN`؟** الـ `INNER JOIN` بيرجع الصفوف اللي ليها تطابق في الجدولين بس. `كريم` ملوش تطابق، فكان هيختفي من النتيجة تماماً. الـ `LEFT JOIN` بيحتفظ بكل صفوف `customers`، وبيحط `NULL` في أعمدة `orders` لما مفيش تطابق.

**ليه `WHERE o.id IS NULL` مش `WHERE o.customer_id IS NULL`؟** الاتنين شغالين في الحالة دي، لأن كلهم `NULL` لما مفيش تطابق. بس `o.id` أوضح، لأنه المفتاح الأساسي اللي مستحيل يكون `NULL` في صف حقيقي. لو العمود اللي بتفحصه ممكن يكون `NULL` أصلاً (زي `o.total`)، الفلتر هيغلط.

**فخ حقيقي:** لو حطيت شرط على `orders` في `WHERE`، الـ `LEFT JOIN` بيتحول لـ `INNER JOIN`:

```python
cursor.execute(
    """
    SELECT c.id, c.name
    FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.id
    WHERE o.total > 100
    """
).fetchall()
```

`كريم` هيختفي، لأن `o.total` عنده `NULL`، و`NULL > 100` مش `True`. لو عايز تحتفظ بيه، الشرط لازم يروح في `ON`:

```python
cursor.execute(
    """
    SELECT c.id, c.name
    FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.id AND o.total > 100
    """
).fetchall()
```

كده `كريم` بيرجع بـ `NULL` في أعمدة `orders`. الفرق بين شرط في `ON` وشرط في `WHERE` هو أشهر مصدر باج في الـ `JOIN`.

**البديل:** `NOT EXISTS`، وساعات أسرع:

```python
cursor.execute(
    """
    SELECT c.id, c.name
    FROM customers c
    WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id)
    """
).fetchall()
```

**متوسط:** أعلى عميل صرف في كل شهر، بـ Window Function.

```python
for row in cursor.execute(
    """
    WITH monthly AS (
        SELECT substr(created_at, 1, 7) AS month, customer_id, SUM(total) AS spent
        FROM orders
        GROUP BY month, customer_id
    ),
    ranked AS (
        SELECT
            month,
            customer_id,
            spent,
            RANK() OVER (PARTITION BY month ORDER BY spent DESC) AS position
        FROM monthly
    )
    SELECT month, customer_id, spent, position
    FROM ranked
    WHERE position = 1
    ORDER BY month
    """
):
    print(row)
```

الناتج:
```text
('2026-01', 2, 300.0, 1)
('2026-02', 1, 100.0, 1)
('2026-03', 3, 525.0, 1)
```

**التحقق بالإيد:**

- `2026-01`: `احمد` عنده `250`، `سارة` عنده `300`. الأعلى `سارة` (`300`). صح.
- `2026-02`: `احمد` عنده `100`، `سارة` عنده `75`. الأعلى `احمد` (`100`). صح.
- `2026-03`: `منى` عنده `500 + 25 = 525`. هي الوحيدة. صح.

**الـ CTE الأول (`monthly`)** بيجمع لكل عميل في كل شهر. **الـ CTE التاني (`ranked`)** بيرتب داخل كل شهر بـ `RANK() OVER (PARTITION BY month ORDER BY spent DESC)`.

**`PARTITION BY month`** هي المفتاح. من غيرها، الترتيب هيبقى على كل الصفوف مع بعض، وهتطلع أعلى عميل واحد في السنة كلها، مش في كل شهر.

**`RANK` مقابل `ROW_NUMBER` مقابل `DENSE_RANK`:**

| الدالة | لو فيه تعادل |
|---|---|
| `ROW_NUMBER` | أرقام مختلفة (`1`, `2`) |
| `RANK` | نفس الرقم، وبعدها قفزة (`1`, `1`, `3`) |
| `DENSE_RANK` | نفس الرقم، ومفيش قفزة (`1`, `1`, `2`) |

**لو عميلين صرفوا نفس المبلغ في نفس الشهر، `RANK` هيرجع الاتنين، و`ROW_NUMBER` هيرجع واحد عشوائي.** ده قرار عملي: هل عايز كل المتعادلين، ولا واحد بس؟ لو واحد، محتاج `ORDER BY` تاني (مثلاً `customer_id`) عشان النتيجة تبقى ثابتة.

**البديل من غير Window Functions:** self-join مع `MAX`:

```python
for row in cursor.execute(
    """
    SELECT month, customer_id, spent
    FROM (
        SELECT substr(created_at, 1, 7) AS month, customer_id, SUM(total) AS spent
        FROM orders
        GROUP BY month, customer_id
    ) AS totals
    WHERE spent = (
        SELECT MAX(inner_totals.spent)
        FROM (
            SELECT substr(created_at, 1, 7) AS month, customer_id, SUM(total) AS spent
            FROM orders
            GROUP BY month, customer_id
        ) AS inner_totals
        WHERE inner_totals.month = totals.month
    )
    ORDER BY month
    """
):
    print(row)
```

**نفس النتيجة، بس أطول وأبطأ.** الـ subquery بتتنفذ لكل صف، والـ CTE بتتنفذ مرة. الـ Window Functions اتعملت مخصوصاً عشان تلغي النوع ده من التكرار.

**تحدي:** `EXPLAIN QUERY PLAN`، Full Scan، Index، والقياس.

```python
import random
import sqlite3
import time

random.seed(7)
connection = sqlite3.connect(":memory:")
cursor = connection.cursor()
cursor.execute(
    "CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL, total REAL NOT NULL, created_at TEXT NOT NULL)"
)
rows = [
    (
        index,
        random.randint(1, 50_000),
        round(random.uniform(10, 900), 2),
        f"2026-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
    )
    for index in range(1, 500_001)
]
cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", rows)
connection.commit()

query = "SELECT COUNT(*), COALESCE(SUM(total), 0) FROM orders WHERE customer_id = 777"


def timed(sql, runs=3):
    best = None
    for _ in range(runs):
        start = time.perf_counter()
        result = cursor.execute(sql).fetchone()
        elapsed = time.perf_counter() - start
        best = elapsed if best is None else min(best, elapsed)
    return best, result


for label in ["before", "after"]:
    plan = [row[3] for row in cursor.execute("EXPLAIN QUERY PLAN " + query)]
    elapsed, result = timed(query)
    print(label, round(elapsed * 1000, 2), "ms", result, plan)
    if label == "before":
        cursor.execute("CREATE INDEX idx_orders_customer ON orders(customer_id)")
        connection.commit()
```

الناتج:
```text
before 22.51 ms (15, 7039.7699999999995) ['SCAN orders']
after 0.01 ms (15, 7039.7699999999995) ['SEARCH orders USING INDEX idx_orders_customer (customer_id=?)']
```

**`22.51` ملي ثانية قبل، `0.01` بعد. الفرق `2251` مرة.** والنتيجة نفسها بالظبط (`15` طلب، `7039.77`).

**`SCAN` معناها «اقرا الـ 500,000 صف كلهم».** `SEARCH ... USING INDEX` معناها «اقفز للـ 15 صف المطلوبين على طول». الـ `EXPLAIN QUERY PLAN` بيقولك إيه اللي بيحصل، مش إنت بتخمّن.

**ليه `0.01` مش `0.00`؟** لأن فيه تكلفة ثابتة لأي استعلام (تحليل، تخطيط، فتح cursor). `0.01` ملي ثانية هي أرضية القياس، مش وقت البحث.

**فخ الدالة على العمود:** لو الفلتر بيلف العمود في دالة، الـ Index بيتلغي:

```python
slow = "SELECT COUNT(*) FROM orders WHERE substr(created_at, 1, 4) = '2026'"
fast = "SELECT COUNT(*) FROM orders WHERE created_at >= '2026-01-01' AND created_at < '2027-01-01'"
```

بعد إضافة `CREATE INDEX idx_orders_created ON orders(created_at)`:

```text
substr plan ['SCAN orders USING COVERING INDEX idx_orders_created']
range plan ['SEARCH orders USING COVERING INDEX idx_orders_created (created_at>? AND created_at<?)']
substr 40.22 ms
range 18.32 ms
speedup 2.2
```

**`substr` على العمود خلت المحرك يقرا كل الصفوف (`SCAN`).** الـ `range` استخدم الـ Index للقفز (`SEARCH`)، وأسرع `2.2×` على نفس البيانات.

**الفرق مش `2251×` زي المثال الأول**، لأن الاستعلام بيرجع كل الـ 500,000 صف في الحالتين. الـ Index وفّر قراءة الفهرس بس، مش الصفوف. لما الفلتر يرجّع نسبة صغيرة، الفرق بيبقى ضخم.

**القاعدة:** خلّي العمود لوحده على جنب واحد من المقارنة. `WHERE created_at >= ...` بيستخدم الـ Index، و`WHERE YEAR(created_at) = 2026` لأ.

**فخ تاني:** الـ Index مش مجاني. كل `INSERT` و`UPDATE` و`DELETE` بيحدّث الـ Index كمان. جدول فيه 10 Indexes بيكتب أبطأ بـ 2-3 مرات. ضيف الـ Index اللي استعلاماتك محتاجاه، مش كل عمود.

**فخ تالت:** `SELECT *` بيمنع `COVERING INDEX`. لو الاستعلام محتاج عمودين بس، اكتبهم. الـ `COVERING INDEX` بيقرا من الفهرس نفسه بدون ما يلمس الجدول، وده أسرع بكتير. في المثال فوق، ظهر `USING COVERING INDEX` لأن `COUNT(*)` محتاجش أعمدة تانية.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تقارير المنتجات والمبيعات.
- لوحات التحكم (Dashboards).
- تحليل البيانات قبل أي نموذج.
- ترحيل البيانات (Migrations).
- تشخيص أداء الـ API.
- التحقق من سلامة البيانات (Data Quality).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `COUNT(*)` أسرع من `COUNT(col)` في بعض المحركات؟ لأن `COUNT(col)` بيتأكد إن القيمة مش NULL، فبيقرا العمود. `COUNT(*)` بيعدّ الصفوف بس. في PostgreSQL الاتنين بيتحسبوا بنفس الطريقة تقريباً، لكن في محركات تانية الفرق بيبان. القاعدة: استخدم اللي معناه صح، وبعدها قيس.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">HAVING بيشتغل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sq1" value="1"><span>قبل التجميع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sq1" value="2"><span>بعد التجميع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sq1" value="3"><span>قبل FROM</span></label>
</div>
<p class="quiz__explain">عشان بيفلتر على المجاميع.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه `WHERE YEAR(col) = 2026` بيبطأ؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sq2" value="1"><span>لأن YEAR دالة غلط</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sq2" value="2"><span>لأن WHERE مش مدعوم</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sq2" value="3"><span>لأن الدالة بتمنع استخدام الـ Index</span></label>
</div>
<p class="quiz__explain">الداتابيز بتحسبها لكل صف.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">LEFT JOIN بيرجع إيه لو مفيش تطابق؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sq3" value="1"><span>كل صفوف اليسار مع NULL</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sq3" value="2"><span>مفيش صف</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sq3" value="3"><span>خطأ</span></label>
</div>
<p class="quiz__explain">بس اليمين بيبقى NULL.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">ترتيب التنفيذ الحقيقي بيبدأ بإيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sq4" value="1"><span>SELECT</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sq4" value="2"><span>FROM</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sq4" value="3"><span>ORDER BY</span></label>
</div>
<p class="quiz__explain">بعدها JOIN وWHERE.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Pagination بـ OFFSET كبير بيبقى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="sq5" value="1"><span>أسرع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="sq5" value="2"><span>نفس السرعة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="sq5" value="3"><span>بطيء لأن بيقرا ويتخطى</span></label>
</div>
<p class="quiz__explain">الأفضل `WHERE id > last`.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: تقرير مبيعات" >}}
اعمل تقرير مبيعات على قاعدة بيانات SQLite.

**معايير النجاح:**
- 3 جداول: عملاء، منتجات، طلبات.
- تقرير: أعلى 10 منتجات مبيعًا.
- تقرير: إجمالي كل شهر مع نسبة النمو عن الشهر اللي قبله.
- تقرير: العملاء اللي معملوش طلب من 30 يوم.
- كل استعلام أقل من 100 مللي ثانية على 100 ألف صف.

**تحدي إضافي:** ضيف Window Function بتحسب ترتيب كل عميل جوه مدينته.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** عندك استعلام بطيء. إيه أول حاجة تعملها؟

**الإجابة:** أولاً `EXPLAIN` أو `EXPLAIN ANALYZE` عشان تشوف الخطة. بعدها تشوف لو فيه Full Scan على جدول كبير، لو محتاج Index، ولو الاستعلام فيه دوال على الأعمدة أو مقارنات ضمنية.

اللي بيفرّقك: إنك تذكر إنك متضيفش Index قبل ما تقيس، لأن الـ Index ببطّأ الكتابة. وتذكر إن الإحصائيات ممكن تكون قديمة، وإن الـ Optimizer مش دايماً بيختار صح.
{{< /interview >}}

{{< summary >}}
- SQL وصفية: بتقول إيه، مش إزاي.
- ترتيب التنفيذ بيبدأ بـ FROM.
- WHERE قبل التجميع، HAVING بعده.
- الدوال على الأعمدة بتقتل الـ Index.
{{< /summary >}}

{{< again >}}
تخيل إنك بتطلب أكل من مطعم. بتقول «عايز طبق مشوي»، والمطبخ بيقرر إزاي يجهزه. لو الطلب واضح، التنفيذ أسرع. لو الطلب معقد (دالة على عمود)، المطبخ بيتلخبط. SQL كده: الطلب الواضح بيتنفذ أسرع.
{{< /again >}}

{{< grandma >}}
زي ما تروح لخياط وتقول له «عايز قميص». هو بياخد مقاسك ويقص. لو قلت له «عايز قميص بس من غير ما تقص»، هيتلخبط. الطلب الواضح بيسهّل الشغل.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [PostgreSQL Documentation](https://www.postgresql.org/docs/current/) — مرجع SQL
- [Use The Index, Luke!](https://use-the-index-luke.com/) — الفهارس وأداء الاستعلامات
- [SQLite Documentation](https://www.sqlite.org/docs.html) — SQL خفيف للتجريب
