---
title: "SQL عملي"
level: "L5"
weight: 7
date: 2026-12-11
tags: ["databases", "sql"]
description: "SQL مش أوامر بتحفظها. هي طريقة بتقول بيها للداتابيز عايز إيه، وهي بتقرر تجيبه إزاي. الفرق ده بيوفر عليك ساعات."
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
