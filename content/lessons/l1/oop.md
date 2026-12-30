---
title: "الكائنات: OOP من غير فلسفة"
level: "L1"
weight: 12
date: 2026-12-30
tags: ["python"]
description: "الكلاس مش رسم بياني فلسفي، هو طريقة تلمّ بيانات ودوال ليها علاقة في مكان واحد. وهنا بتتعلم تستخدمه من غير تعقيد."
reviewed: false
---

{{< learn >}}
- تعرّف كلاس وتبني منه كائن.
- تفهم `__init__` و`self` من غير حفظ.
- تفرّق بين متغير الكلاس ومتغير الكائن.
- تستخدم الوراثة (Inheritance) بحساب.
{{< /learn >}}

{{< prereq >}}
درس الدوال ودرس Scope.
{{< /prereq >}}

## المشكلة

عندك نظام طلبات. كل طلب فيه: اسم العميل، المبلغ، الحالة، تاريخ الإنشاء. وعايز دوال تحسب الضريبة، تطبع فاتورة، وتغيّر الحالة.

لو استخدمت قاموس، الكود هيبقى:

```python
order = {"customer": "أحمد", "amount": 100, "status": "new"}
print(order["amount"] * 1.14)
```

ده شغال، بس مفيش أي ضمان إن `amount` موجود، ولا إن الحالة قيمة صالحة. وكل دالة هتاخد القاموس وتفترض إنه بالشكل الصح.

## محاولتك الأولى

بتستخدم قاموس لكل حاجة، وتكتب دوال حرة. لما المشروع يكبر، كل دالة بتحتاج تعرف شكل القاموس، وأي تعديل في الشكل بيكسر كذا مكان.

الكلاس بيحل ده: البيانات والدوال بتاعة الطلب في مكان واحد، والشكل معرّف مرة واحدة.

## التشبيه

الكلاس زي **المخطط** (Blueprint) لبيت. الكائن هو البيت الفعلي اللي مبني من المخطط.

من نفس المخطط تقدر تبني 100 بيت، كل واحد ليه لون وعنوان مختلف، بس كلهم بنفس الشكل.

**فين التشبيه بيقف؟** البيت الثابت مبيتغيرش. الكائن بيغيّر قيمه طول عمره. أقرب تشبيه هو قالب كيك، وكل كيكة ليها حجم وحشو مختلف.

## الرسمة

```text
class Order          <- المخطط
    customer
    amount
    status
    total()
    invoice()

order1 = Order("أحمد", 100)   <- كائن 1
order2 = Order("سارة", 250)   <- كائن 2
```

## التتبع بالإيد

```python
class Order:
    tax_rate = 0.14

    def __init__(self, customer, amount):
        self.customer = customer
        self.amount = amount
        self.status = "new"

    def total(self):
        return self.amount * (1 + self.tax_rate)

o = Order("أحمد", 100)
print(o.total())
```

| الخطوة | اللي بيحصل |
|---|---|
| تعريف الكلاس | بيتعمل قالب، مفيش كائن |
| `Order("أحمد", 100)` | بينادي `__init__` |
| `self` | بيشاور على الكائن الجديد |
| `self.amount = 100` | بيتخزن على الكائن |
| `o.total()` | `self` بيشاور على `o` |

`self` مش كلمة سحرية، هي بس أول وسيط في كل ميثود، وبايثون بيبعته تلقائياً.

**متغير الكلاس مقابل متغير الكائن:**

```python
o1 = Order("أحمد", 100)
o2 = Order("سارة", 200)

print(o1.tax_rate)
Order.tax_rate = 0.15
print(o2.tax_rate)
```

`tax_rate` مشترك بين كل الكائنات. `amount` خاص بكل كائن.

{{< warning title="غلطة شائعة: قائمة كمتغير كلاس" >}}
```python
class Cart:
    items = []
```

ده خطر: `items` مشترك بين كل الكائنات. لو ضفت عنصر في كارت، هيظهر في كل الكروت.

الصح:
```python
class Cart:
    def __init__(self):
        self.items = []
```

القاعدة: أي حاجة قابلة للتغيير لازم تتعمل جوه `__init__`.
{{< /warning >}}

## المعنى العلمي

الكلاس في بايثون كائن نفسه (Class Object). الكائنات اللي بتتبني منه ليها **Namespace** خاص بيها، والبحث عن الخاصية بيبدأ من الكائن، وبعدين الكلاس، وبعدين الأب.

**الوراثة:**

```python
class Animal:
    def speak(self):
        return "صوت"

class Dog(Animal):
    def speak(self):
        return "هوهو"
```

`Dog` بيرث من `Animal`، وبيغيّر `speak`. ده اسمه **Method Overriding**.

**الدوال الخاصة (Dunder):**

| الميثود | بتشتغل إمتى |
|---|---|
| `__init__` | عند الإنشاء |
| `__str__` | مع `print` |
| `__repr__` | في الـ Debug |
| `__len__` | مع `len()` |
| `__eq__` | مع `==` |

`__str__` للعرض للمستخدم، `__repr__` للمطور. لو مش معرّفين، بايثون بيطبع مكان الكائن في الذاكرة، وده مش مفيد.

## كود

```python
class Order:
    tax_rate = 0.14

    def __init__(self, customer, amount):
        if amount <= 0:
            raise ValueError("المبلغ لازم يكون موجب")
        self.customer = customer
        self.amount = amount
        self.status = "new"

    def total(self):
        return round(self.amount * (1 + self.tax_rate), 2)

    def pay(self):
        if self.status == "paid":
            raise ValueError("الطلب مدفوع بالفعل")
        self.status = "paid"

    def __str__(self):
        return f"طلب {self.customer} · {self.total()} · {self.status}"


class DiscountedOrder(Order):
    def __init__(self, customer, amount, discount):
        super().__init__(customer, amount)
        self.discount = discount

    def total(self):
        base = super().total()
        return round(base * (1 - self.discount), 2)


o = Order("أحمد", 100)
o.pay()
print(o)

d = DiscountedOrder("سارة", 100, 0.1)
print(d)
```

`super()` بتنادي الأب. هنا استخدمناها مرتين: مرة في `__init__` عشان نبني الجزء الأساسي، ومرة في `total` عشان نحسب الأساس قبل الخصم.

## التعقيد

إنشاء كائن بيكلف **O(1)** لو الحقول ثابتة.

الوراثة العميقة بتضيف بحث في سلسلة الكلاسات (MRO) لما تنده ميثود، وده عادة مهمل، لكن السلاسل الطويلة بتصعّب الفهم.

القاعدة العملية: **الوراثة للعلاقة «هو نوع من»، والتركيب (Composition) للعلاقة «عنده»**. لو محتاج تستخدم `has-a`، حط الكائن جوه الكلاس بدل ما ترث.

{{< parsons name="l1-oop-counter" />}}

## تمارين

**سهل:** اعمل كلاس `Student` فيه اسم ودرجة، وميثود بترجع التقدير.

**متوسط:** اعمل كلاس `BankAccount` فيه إيداع وسحب، وبيرفض السحب لو الرصيد مش كفاية.

**تحدي:** اعمل كلاس `Shape`، وكلاسات `Circle` و`Rectangle` بترث منه، وكل واحدة بتحسب مساحتها. اطبع مساحة كل الأشكال في قائمة واحدة.

{{< solution >}}

**سهل:**

```python
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def rating(self):
        if self.grade >= 90:
            return "امتياز"
        if self.grade >= 80:
            return "جيد جداً"
        if self.grade >= 70:
            return "جيد"
        if self.grade >= 60:
            return "مقبول"
        return "راسب"


for name, grade in [("أحمد", 92), ("سارة", 85), ("محمد", 71), ("ليلى", 65), ("علي", 40)]:
    student = Student(name, grade)
    print(student.name, student.rating())
```

الناتج:
```text
أحمد امتياز
سارة جيد جداً
محمد جيد
ليلى مقبول
علي راسب
```

الترتيب تنازلي من الأعلى. لو بدأت بـ `>= 60`، كل الدرجات هتطلع "مقبول" لأن 92 برضه أكبر من 60. ده أشهر خطأ في سلاسل `if` المرتبة.

`return` بتوقف الدالة، فمش محتاج `elif`. لو استخدمت `elif` برضه شغال، بس `return` أوضح إن كل فرع بينهي الشغل.

**متوسط:**

```python
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return "مبلغ غير صالح"
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            return "مبلغ غير صالح"
        if amount > self.balance:
            return "الرصيد مش كفاية"
        self.balance -= amount
        return self.balance


account = BankAccount(100)
print(account.deposit(50))
print(account.withdraw(200))
print(account.withdraw(30))
print(account.balance)
```

الناتج `150` و`الرصيد مش كفاية` و`120` و`120`.

أهم سطر هو `if amount > self.balance` **قبل** الخصم. لو خصمت الأول وبعدين تحققت، الرصيد هيبقى سالب، وممكن يفضل سالب لو نسيت ترجعه.

لاحظ التحقق `amount <= 0` في الدالتين. من غيره، `withdraw(-50)` كانت هتزود الرصيد! ده مش خطأ نظري، ده ثغرة حقيقية بتتكرر في أنظمة الدفع.

فيه أكتر من تصميم. ممكن ترمي استثناء (`ValueError`) بدل ما ترجع نص، وده أنضف لو الكود اللي بيستخدم الكلاس محتاج يتعامل مع الفشل بالكود مش بالرسالة.

**تحدي:**

```python
import math


class Shape:
    def area(self):
        raise NotImplementedError("كل شكل لازم يحسب مساحته")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


shapes = [Circle(2), Rectangle(3, 4), Circle(1)]
for shape in shapes:
    print(type(shape).__name__, round(shape.area(), 2))

print("المجموع:", round(sum(shape.area() for shape in shapes), 2))
```

الناتج:
```text
Circle 12.57
Rectangle 12
Circle 3.14
المجموع: 27.71
```

تحقق: مساحة الدايرة بنص قطر 2 = `π × 4 ≈ 12.57`، والدايرة بنص 1 = `π ≈ 3.14`، والمستطيل 3×4 = 12. المجموع `12.57 + 12 + 3.14 = 27.71`.

الفايدة الحقيقية من الوراثة هنا إن الحلقة مش عارفة نوع الشكل. بتنده `shape.area()` وكل كلاس بيعرف يعملها إزاي. ده اسمه **Polymorphism**، وهو اللي بيخليك تضيف `Triangle` بعدين من غير ما تلمس الحلقة.

`Shape.area` بترمي `NotImplementedError` مش بترجع `0`. لو رجعت `0`، هتخبي غلطة: هتحسب مجموع ناقص من غير ما تحس. الاستثناء بيوقفك على طول.

{{< /solution >}}

## بنستخدمه فين في الشغل

- أي إطار عمل (Django, Flask) مبني على كلاسات.
- النماذج (Models) في قواعد البيانات.
- الأخطاء المخصصة (زي اللي عملناها في الدرس السابق).
- تغليف (Encapsulation) المنطق المعقد ورا واجهة بسيطة.

{{< bit state="normal" >}}
نصيحة عملية: لو الكلاس بتاعك فيه ميثود واحدة بس، أو كلاس مالوش بيانات، غالباً مش محتاج كلاس. الدالة العادية أنضف. الكلاس بيكسب لما فيه بيانات ودوال مرتبطة بيهم.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">`self` في الميثود معناها إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="op1" value="1"><span>الكلاس نفسه</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="op1" value="2"><span>الكائن اللي الميثود اتنادت عليه</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="op1" value="3"><span>كلمة محجوزة للوراثة</span></label>
</div>
<p class="quiz__explain">بايثون بيبعته تلقائياً كأول وسيط.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه `items = []` كمتغير كلاس خطر؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="op2" value="1"><span>لأنها مشتركة بين كل الكائنات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="op2" value="2"><span>لأنها بطيئة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="op2" value="3"><span>لأنها مينفعش تكون قائمة</span></label>
</div>
<p class="quiz__explain">التعديل فيها بيظهر في كل الكائنات.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`__str__` بتشتغل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="op3" value="1"><span>عند الإنشاء</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="op3" value="2"><span>مع len()</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="op3" value="3"><span>مع print()</span></label>
</div>
<p class="quiz__explain">العرض للمستخدم.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">إمتى تستخدم الوراثة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="op4" value="1"><span>لكل علاقة بين كائنين</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="op4" value="2"><span>لما تكون العلاقة «هو نوع من»</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="op4" value="3"><span>عشان توفير كتابة كود</span></label>
</div>
<p class="quiz__explain">لعلاقة is-a، وللـ has-a استخدم التركيب.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`super().__init__()` بتعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="op5" value="1"><span>بتنادي مُنشئ الأب</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="op5" value="2"><span>بتنشئ كائن جديد</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="op5" value="3"><span>بتحذف الكائن</span></label>
</div>
<p class="quiz__explain">عشان تبني الجزء الأساسي من الأب.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: نظام طلبات" >}}
اعمل كلاسات لنظام طلبات صغير: طلب عادي، طلب بخصم، وطلب Express برسوم زيادة.

**معايير النجاح:**
- كل نوع بيحسب الإجمالي بطريقته.
- بيرفض المبلغ السالب.
- بيطبع فاتورة لكل طلب.
- في قائمة بتجمع كل الطلبات، وبتطبع الإجمالي الكلي.

**تحدي إضافي:** ضيف حالة للطلب (new, paid, shipped) وبيرفض الانتقالات غير المنطقية.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين متغير الكلاس ومتغير الكائن؟

**الإجابة:** متغير الكلاس معرّف على الكلاس ومشترك بين كل الكائنات. متغير الكائن بيتعمل في `__init__` وخاص بكل كائن.

اللي بيفرّقك: إنك تذكر إن القيم القابلة للتغيير كمتغير كلاس بتبقى مشكلة مشتركة، وإن الثوابت (زي معدل ضريبة) هي الاستخدام الصح لمتغير الكلاس.
{{< /interview >}}

{{< summary >}}
- الكلاس مخطط، الكائن نسخة.
- `self` هو الكائن الحالي، بايثون بيبعته تلقائياً.
- متغير الكلاس مشترك، متغير الكائن خاص.
- الوراثة لعلاقة is-a، والتركيب لعلاقة has-a.
{{< /summary >}}

{{< again >}}
تخيل إن الكلاس هو استمارة فاضية. كل ما تملأ استمارة، بتبقى كائن. كل استمارة ليها بياناتها، لكن كلهم نفس الشكل. لو الاستمارة نفسها اتغيرت، كل الاستمارات الجديدة بتتغير، والقديمة بتفضل زي ما هي.
{{< /again >}}

{{< grandma >}}
الكلاس زي وصفة كيكة، والكائن هو الكيكة اللي عملتها. نفس الوصفة بتعمل كيكات كتير، كل واحدة ليها سكر زيادة أو أقل، بس كلهم كيكة.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
