---
title: "هندسة البرمجيات"
level: "L5"
weight: 9
date: 2026-12-11
tags: ["engineering"]
description: "هندسة البرمجيات مش «كود نضيف». هي إزاي تبني حاجة تقدر تصلّحها بعد سنتين، ويشتغل عليها 5 ناس، ومتقعش أول ما البيانات تكبر."
reviewed: false
---

{{< learn >}}
- تفهم دورة حياة تطوير البرمجيات (SDLC).
- تفرّق بين Agile وWaterfall.
- تفهم Git Flow والكود ريفيو والاختبار.
- تعرف مبادئ التصميم (SOLID، DRY) بشكل عملي.
{{< /learn >}}

{{< prereq >}}
درس الاختبار والتنقيح لو قرأته.
{{< /prereq >}}

## المشكلة

الكود بيشتغل على جهازك. بعد 3 شهور، حد تاني بيعدّل فيه، وبيكسر حاجة. بعد سنة، إنت نفسك بتبص عليه ومش فاهمه.

المشكلة مش في اللغة. المشكلة إن الكود اتكتب من غير تفكير في اللي بعده: الناس، التغيير، والاختبار.

## محاولتك الأولى

بتكتب كل حاجة في ملف واحد، بأسماء زي `data` و`temp`، وبتحفظ وتشغّل. شغال. بعد أسبوع، بتضيف ميزة، فبتكسر حاجة، ومش عارف فين.

هندسة البرمجيات بتحل ده: هيكل، اختبارات، مراجعة، وتوثيق.

## التشبيه

تخيل إنك بتبني عمارة. لو بنيت الدور الأول وطلعته من غير أساس، الدور التاني مش هيعرف يقف.

المعمار بيخطط الأساس، والسباكة، والكهربا، قبل ما يحط طوبة. الكود كده: التخطيط والهيكل بيخلوا البناء يكمل.

**فين التشبيه بيقف؟** العمارة مابتتغيرش بعد البناء. البرنامج بيتغير كل يوم، وده اللي بيخلي التخطيط أصعب.

## الرسمة

دورة الحياة (SDLC):

| المرحلة | بتعمل إيه |
| --- | --- |
| Requirements | بتجمع المطلوب وتفهمه |
| Design | بترسم الحل قبل ما تكتبه |
| Implementation | بتكتب الكود |
| Testing | بتتأكد إنه شغال |
| Deployment | بتنزّله للناس |
| Maintenance | بتصلح وتطوّر بعده |

بعد `Maintenance` بترجع لـ `Requirements` تاني، عشان كده الدورة بتلف.

Agile (Sprints):

| الـ Sprint | فيها إيه |
| --- | --- |
| Sprint 1 | خطة، كود، اختبار، عرض |
| Sprint 2 | خطة، كود، اختبار، عرض |

كل sprint أسبوعين عادةً، وفي الآخر نسخة قابلة للاستخدام.

## التتبع بالإيد

**رحلة ميزة (Feature):**

```text
1. Ticket: "أضف تسجيل دخول بالإيميل"
2. Branch: feature/email-login
3. كود + اختبارات
4. Commit صغيرة وواضحة
5. Push + Pull Request
6. Code Review (زميل بيقرا ويعلّق)
7. CI/CD (اختبارات آلية)
8. Merge لـ main
9. Deploy
10. مراقبة الأخطاء
```

**Code Review بيفحص إيه؟**

| البند | السؤال |
|---|---|
| الصحة | الكود بيعمل اللي مطلوب؟ |
| الوضوح | إنسان تاني يفهمه؟ |
| الاختبار | فيه اختبارات للحالات الحرجة؟ |
| الأمان | فيه مدخلات غير محمية؟ |
| الأداء | فيه حاجة هتبطأ مع الحجم؟ |
| الأسلوب | متوافق مع الفريق؟ |

**مبادئ عملية:**

```text
DRY: Don't Repeat Yourself
  لو نفس الكود اتكرر 3 مرات، اعمله دالة.

KISS: Keep It Simple
  أبسط حل بيشتغل أفضل من الحل الذكي.

YAGNI: You Aren't Gonna Need It
  متبنيش حاجة «ممكن تحتاجها بعدين».

SOLID:
  S: كل class ليه مسؤولية واحدة.
  O: مفتوح للتوسع، مقفول للتعديل.
  L: الابن يقدر يحل محل الأب.
  I: واجهات صغيرة متخصصة.
  D: اعتمد على abstractions مش تفاصيل.
```

**الاختبارات:**

```text
Unit Test:   يختبر دالة واحدة بسرعة
Integration: يختبر مكونات مع بعض
End-to-End:  يختبر النظام كامل من واجهة المستخدم
```

**هرم الاختبار:** كتير Unit، أقل Integration، قليل E2E. لأن الـ Unit سريع ورخيص، والـ E2E بطيء وغالي.

## المعنى العلمي

**Waterfall vs Agile:**

| البند | Waterfall | Agile |
|---|---|---|
| التخطيط | كامل من الأول | تدريجي |
| التغيير | صعب | متوقع |
| التسليم | مرة واحدة | كل sprint |
| المناسب | متطلبات ثابتة | متطلبات متغيرة |

**Git Flow:**

```text
main:      النسخة المستقرة
develop:   التطوير الجاري
feature/*: ميزة جديدة
release/*: تحضير إصدار
hotfix/*:  إصلاح عاجل
```

**CI/CD:**

- **CI (Continuous Integration):** كل push بيتعمل build واختبار تلقائي.
- **CD (Continuous Delivery):** الكود جاهز للنشر دايماً.
- **CD (Continuous Deployment):** النشر تلقائي بعد الاختبار.

**الديْن التقني (Technical Debt):** حل سريع بيوفّر وقت دلوقتي، بس بيكلّف أكتر بعدين. زي قرض: بتاخد دلوقتي، وبتدفع فايدة.

أنواعه:

- كود مكرر.
- اختبارات ناقصة.
- توثيق مش موجود.
- مكتبات قديمة.

القاعدة: الدَين مش عيب لو واعي بيه ومخطط تسدده. العيب إنك تنساه.

{{< warning title="غلطة شائعة: الاختبار بيبطأ الشغل" >}}
كثير بيقولوا «الاختبار بياخد وقت، هنكتبه بعدين». بعدين مابيجيش.

الاختبار بيكلّف 20% وقت في البداية، وبيرجّع 10 أضعافه في الصيانة. الكود اللي ليه اختبارات بتقدر تعدّله بثقة. الكود اللي ملهوش، بتخاف تلمسه.

القاعدة: اختبار للحالات الحرجة، مش لكل سطر. ركّز على اللي بيكسر: المدخلات الفارغة، الحدود، الأخطاء.

وفي نفس السياق: الاختبار اللي بيكتبه حد تاني مش هيحل مشكلة. الاختبار بيكتبه اللي بيعرف الكود.
{{< /warning >}}

## كود

```python
from dataclasses import dataclass


@dataclass
class OrderItem:
    name: str
    price: float
    quantity: int

    def total(self):
        return self.price * self.quantity


@dataclass
class Order:
    items: list

    def subtotal(self):
        return sum(item.total() for item in self.items)

    def total_with_tax(self, rate=0.14):
        return round(self.subtotal() * (1 + rate), 2)


class DiscountPolicy:
    def discount(self, order):
        raise NotImplementedError


class NoDiscount(DiscountPolicy):
    def discount(self, order):
        return 0.0


class BulkDiscount(DiscountPolicy):
    def __init__(self, threshold, percent):
        self.threshold = threshold
        self.percent = percent

    def discount(self, order):
        subtotal = order.subtotal()
        if subtotal >= self.threshold:
            return round(subtotal * self.percent, 2)
        return 0.0


class OrderService:
    def __init__(self, discount_policy=None):
        self.discount_policy = discount_policy or NoDiscount()

    def final_price(self, order, tax_rate=0.14):
        total = order.total_with_tax(tax_rate)
        discount = self.discount_policy.discount(order)
        return round(total - discount, 2)


def test_order_total():
    order = Order([OrderItem("كيبورد", 100.0, 2), OrderItem("ماوس", 50.0, 1)])
    assert order.subtotal() == 250.0
    assert order.total_with_tax() == 285.0


def test_bulk_discount():
    order = Order([OrderItem("شاشة", 1000.0, 1)])
    service = OrderService(BulkDiscount(threshold=500, percent=0.05))
    assert service.final_price(order) == round(1140.0 - 50.0, 2)


def test_no_discount_under_threshold():
    order = Order([OrderItem("كتب", 100.0, 1)])
    service = OrderService(BulkDiscount(threshold=500, percent=0.05))
    assert service.final_price(order) == 114.0


test_order_total()
test_bulk_discount()
test_no_discount_under_threshold()
print("كل الاختبارات نجحت")

order = Order([OrderItem("كيبورد", 100.0, 3)])
print(OrderService().final_price(order))
```

`OrderItem` مسؤولة عن حساب سطر واحد. `Order` مسؤولة عن جمع الأجزاء. `DiscountPolicy` abstraction، وكل سياسة خصم class منفصل.

ده مبدأ **Open/Closed**: لو عايز خصم جديد، بتضيف class، مش بتعدّل `OrderService`.

والاختبارات بتشغّل حالات: عادي، خصم، ومفيش خصم. ثلاثة أسطر بتحمي من كسر مستقبلي.

## التعقيد

| النشاط | تكلفة الإصلاح لو اتأخر |
|---|---|
| Requirements | 1x |
| Design | 5x |
| Code | 10x |
| Test | 20x |
| Production | 100x |

القاعدة: كل ما تلاقي الخطأ بدري، الإصلاح أرخص. ده جوهر هندسة البرمجيات.

## تمارين

**سهل:** خد دالة طويلة عندك، وقسّمها لدوال أصغر بأسماء واضحة.

**متوسط:** اكتب 5 اختبارات لدالة معقدة، وغطي الحالات الحدية.

**تحدي:** خد مشروع قديم، وطبّق مبدأ Open/Closed: استخرج جزء متغير لـ abstraction منفصل.

{{< solution >}}

**سهل:** تقسيم دالة طويلة لدوال أصغر بأسماء واضحة.

الدالة الطويلة قبل:

```python
def process(items, tax_rate=0.14, threshold=500, percent=0.05):
    total = 0.0
    for item in items:
        total += item["price"] * item["quantity"]
    with_tax = round(total * (1 + tax_rate), 2)
    discount = 0.0
    if total >= threshold:
        discount = round(total * percent, 2)
    return round(with_tax - discount, 2)
```

بعد التقسيم:

```python
def subtotal(items):
    return sum(item["price"] * item["quantity"] for item in items)


def with_tax(amount, rate=0.14):
    return round(amount * (1 + rate), 2)


def bulk_discount(amount, threshold=500, percent=0.05):
    if amount >= threshold:
        return round(amount * percent, 2)
    return 0.0


def final_price(items, tax_rate=0.14, threshold=500, percent=0.05):
    base = subtotal(items)
    return round(with_tax(base, tax_rate) - bulk_discount(base, threshold, percent), 2)
```

المقارنة بين النسختين على نفس المدخلات:

```python
small = [{"price": 100.0, "quantity": 3}, {"price": 50.0, "quantity": 1}]
big = [{"price": 1000.0, "quantity": 1}]

print("small", process(small), final_price(small))
print("small parts", subtotal(small), with_tax(subtotal(small)), bulk_discount(subtotal(small)))
print("big", process(big), final_price(big))
print("big parts", subtotal(big), with_tax(subtotal(big)), bulk_discount(subtotal(big)))
```

الناتج:
```text
small 399.0 399.0
small parts 350.0 399.0 0.0
big 1090.0 1090.0
big parts 1000.0 1140.0 50.0
```

**النسختين بيدوا نفس النتيجة بالظبط في الحالتين.** ده أول حاجة تتأكد منها قبل ما تعتبر التقسيم ناجح: التقسيم مش المفروض يغيّر السلوك.

**التحقق بالإيد على `small`:** `100×3 + 50×1 = 350`. الضريبة `350 × 1.14 = 399.0`. الخصم صفر لأن `350 < 500`. الناتج `399.0`. مطابق.

**على `big`:** `1000 × 1.14 = 1140.0`، والخصم `1000 × 0.05 = 50.0` لأن `1000 ≥ 500`. الناتج `1140 - 50 = 1090.0`. مطابق.

**ليه الحالتين مهمين؟** لو جربت `small` بس، مسار الخصم (`if total >= threshold`) مكانش هيتنفذ أصلاً، ومكانش هتعرف لو التقسيم كسر. لازم مدخل بيعدي كل فرع.

**الفايدة العملية:** لو الخصم بقى غلط بعد شهر، تعرف تروح لـ `bulk_discount` على طول. في النسخة القديمة، كان لازم تقرا الدالة كلها وتحسب بإيدك إيه اللي بيحصل.

**ملاحظة:** `process` القديمة كانت بتطبع كمان (`print`). النسخة الجديدة بترجع القيمة بس. ده تحسين مقصود: الدالة اللي بتحسب مش المفروض تطبع. الطباعة شغل الطبقة اللي فوق.

**متوسط:** 5 اختبارات لدالة معقدة، مع الحالات الحدية.

```python
def apply_discount(price, quantity, percent, minimum=0.0):
    if price < 0:
        raise ValueError("السعر مينفعش يكون سالب")
    if quantity < 0:
        raise ValueError("الكمية مينفعش تكون سالبة")
    if not 0 <= percent <= 100:
        raise ValueError("نسبة الخصم لازم تكون بين 0 و100")
    total = price * quantity
    if total < minimum:
        return 0.0
    return round(total * (1 - percent / 100), 2)


def naive_total(price, quantity, percent):
    return price * quantity * (1 - percent / 100)


def run(name, function, expected=None, expect_error=None):
    try:
        result = function()
    except Exception as error:
        status = "ok" if expect_error and isinstance(error, expect_error) else "FAIL"
        print(status, name, "raised", type(error).__name__, str(error))
        return
    if expect_error:
        print("FAIL", name, "expected", expect_error.__name__, "got", result)
        return
    print("ok" if result == expected else "FAIL", name, result, "expected", expected)


run("عادي", lambda: apply_discount(100.0, 2, 10), expected=180.0)
run("بدون خصم", lambda: apply_discount(100.0, 2, 0), expected=200.0)
run("خصم كامل", lambda: apply_discount(100.0, 2, 100), expected=0.0)
run("سعر سالب", lambda: apply_discount(-1.0, 2, 10), expect_error=ValueError)
run("كمية سالبة", lambda: apply_discount(100.0, -1, 10), expect_error=ValueError)
run("كمية صفر", lambda: apply_discount(100.0, 0, 10), expected=0.0)
run("خصم 150", lambda: apply_discount(100.0, 2, 150), expect_error=ValueError)
run("أقل من الحد", lambda: apply_discount(10.0, 1, 0, minimum=50.0), expected=0.0)
run("تقريب بدون round", lambda: naive_total(0.1, 3, 0), expected=0.3)
run("تقريب مع round", lambda: apply_discount(0.1, 3, 0), expected=0.3)
```

الناتج:
```text
ok عادي 180.0 expected 180.0
ok بدون خصم 200.0 expected 200.0
ok خصم كامل 0.0 expected 0.0
ok سعر سالب raised ValueError السعر مينفعش يكون سالب
ok كمية سالبة raised ValueError الكمية مينفعش تكون سالبة
ok كمية صفر 0.0 expected 0.0
ok خصم 150 raised ValueError نسبة الخصم لازم تكون بين 0 و100
ok أقل من الحد 0.0 expected 0.0
FAIL تقريب بدون round 0.30000000000000004 expected 0.3
ok تقريب مع round 0.3 expected 0.3
```

**تسعة من العشرة عدّوا، والفشل الوحيد كان في النسخة اللي من غير `round`.** ده أهم اكتشاف في التمرين.

**`0.1 × 3 = 0.30000000000000004`** في بايثون. السبب إن `0.1` مش قابلة للتمثيل الدقيق في النظام الثنائي، فالتقريب بيتراكم. `round(..., 2)` بتخفي المشكلة في الحالة دي، بس مش بتحلها.

**`round` بتخفي الأخطاء الصغيرة، ومش بتمنعها من التراكم.** جرّب:

```python
total = 0.0
for _ in range(1000):
    total += 0.01
print(total, total == 10.0)
```

```text
9.999999999999831 False
```

**بعد 1000 جمع، الخطأ بقى `1.7e-13`.** في الفواتير الصغيرة مش بيبان. في نظام محاسبي بيجمع ملايين العمليات، بيبان.

**`round` في بايثون مش «نص لفوق» زي ما الناس متوقعة:**

```python
print(round(0.5), round(1.5), round(2.5), round(2.675, 2))
```

```text
0 2 2 2.67
```

**`round(2.5)` بيدي `2`، مش `3`.** بايثون بيستخدم **Banker's Rounding**: بيقرّب للرقم الزوجي الأقرب. و`round(2.675, 2)` بيدي `2.67` لأن `2.675` نفسها مش ممثلة بدقة، فهي في الحقيقة `2.67499999...`.

**الحل الصح للفلوس:** `Decimal`.

```python
from decimal import Decimal, ROUND_HALF_UP


def apply_discount_decimal(price, quantity, percent):
    total = Decimal(str(price)) * Decimal(quantity)
    result = total * (Decimal(1) - Decimal(str(percent)) / 100)
    return result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


print(apply_discount_decimal("0.1", 3, 0))
print(apply_discount_decimal("19.99", 3, 10))
print(Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
```

```text
0.30
53.97
2.68
```

**`Decimal` بتحفظ التمثيل العشري بالظبط،** و`ROUND_HALF_UP` بتقرّب زي ما البشر متوقعين. `Decimal(str(price))` مهمة: `Decimal(0.1)` بتحوّل الخطأ الثنائي، لكن `Decimal("0.1")` بتقرا النص العشري الصح.

**الحالات الحدية اللي لازم تتغطى دايماً:**

| الحالة | ليه |
|---|---|
| صفر | قسمة على صفر، منطق مختلف |
| سالب | غالباً غير مسموح |
| فارغ | `len()` صفر |
| الحد الأدنى/الأقصى | `off-by-one` |
| القيم المتساوية | `>=` مقابل `>` |
| النصوص الفارغة | `""` مش `None` |
| `None` | الحالة اللي بتكسر كتير |
| التراكم | خطأ `float` بيتراكم مع الحجم |

**تحدي:** مبدأ Open/Closed — استخراج الجزء المتغير.

**قبل:**

```python
class OrderService:
    def final_price(self, order, tax_rate=0.14):
        subtotal = order.subtotal()
        total = round(subtotal * (1 + tax_rate), 2)
        if order.customer_type == "vip":
            total = round(total * 0.9, 2)
        elif order.customer_type == "student":
            total = round(total * 0.85, 2)
        elif order.coupon == "WELCOME":
            total = round(total - 50, 2)
        return total
```

**المشكلة:** كل نوع عميل جديد = تعديل في `OrderService`. وكل تعديل = خطر كسر نوع قديم. و`OrderService` بتعرف تفاصيل كل نوع.

**بعد:**

```python
from dataclasses import dataclass


@dataclass
class OrderItem:
    name: str
    price: float
    quantity: int

    def total(self):
        return self.price * self.quantity


@dataclass
class Order:
    items: list

    def subtotal(self):
        return sum(item.total() for item in self.items)


class PricingRule:
    def apply(self, total):
        raise NotImplementedError


class NoRule(PricingRule):
    def apply(self, total):
        return total


class PercentRule(PricingRule):
    def __init__(self, percent):
        self.percent = percent

    def apply(self, total):
        return round(total * (1 - self.percent / 100), 2)


class FixedRule(PricingRule):
    def __init__(self, amount):
        self.amount = amount

    def apply(self, total):
        return round(max(0.0, total - self.amount), 2)


class OrderService:
    def __init__(self, rule=None):
        self.rule = rule or NoRule()

    def final_price(self, order, tax_rate=0.14):
        total = round(order.subtotal() * (1 + tax_rate), 2)
        return self.rule.apply(total)


order = Order([OrderItem("كيبورد", 100.0, 2), OrderItem("ماوس", 50.0, 1)])
for label, rule in [
    ("عادي", None),
    ("VIP 10%", PercentRule(10)),
    ("طالب 15%", PercentRule(15)),
    ("كوبون 50 جنيه", FixedRule(50)),
]:
    print(label, OrderService(rule).final_price(order))
```

الناتج:
```text
عادي 285.0
VIP 10% 256.5
طالب 15% 242.25
كوبون 50 جنيه 235.0
```

**التحقق بالإيد:** `subtotal = 250`، مع الضريبة `250 × 1.14 = 285.0`.

- `VIP 10%`: `285 × 0.9 = 256.5`. صح.
- `طالب 15%`: `285 × 0.85 = 242.25`. صح.
- `كوبون 50`: `285 - 50 = 235.0`. صح.

**`OrderService` مابقاش بتعرف أي نوع عميل.** بتعرف `PricingRule` بس. لو عايز نوع جديد (مثلاً خصم موظف 20%)، بتضيف class أو تستخدم `PercentRule(20)`. **صفر تعديل في `OrderService`.**

**`FixedRule` بتستخدم `max(0.0, ...)`** عشان لو الكوبون أكبر من الإجمالي، النتيجة متبقاش سالبة. ده باج حقيقي في النسخة القديمة: `total - 50` على طلب بـ 20 جنيه كانت بترجع `-30`.

**`NoRule` بدل `None`:** `self.rule or NoRule()` بتخلي الكود في `final_price` مفيهوش `if`. الحالة الافتراضية بتتعامل زي أي حالة تانية.

**فخ:** الـ Open/Closed مش معناه «ممنوع تعدّل الكود». معناه «التوسع في مكان منفصل». لو الـ abstraction نفسه غلط، هتعدّل فيه. الهدف إن التعديل يبقى **محلي**، مش في كل مكان.

**علامة إنك محتاج abstraction:** `if/elif` متكرر على نوع. لما تلاقي `if customer_type ==` في 3 أماكن، الوقت جاء.

{{< /solution >}}

## بنستخدمه فين في الشغل

- كل فريق برمجي محترم.
- أي كود هيعيش أكتر من أسبوع.
- عندك حد تاني بيشتغل معاك.
- لما تحتاج تنشر بثقة.
- لما تحتاج ترجع تعدّل كود قديم.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Code Review مهم أكتر من الاختبارات في بعض الفرق؟ لأن الـ Review بيمسك حاجات الاختبارات مش هتمسكها: تصميم غلط، أسماء مربكة، منطق مش واضح. الاختبار بيتأكد إن الكود بيعمل اللي متوقع، والـ Review بيتأكد إنه بيعمل ده بالطريقة الصح. الاتنين مكملين لبعض.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">DRY معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="se1" value="1"><span>اكتب كود أقل</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="se1" value="2"><span>متكررش نفس المنطق</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="se1" value="3"><span>استخدم مكتبات</span></label>
</div>
<p class="quiz__explain">كرر المنطق = صيانة أصعب.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">CI معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="se2" value="1"><span>دمج واختبار تلقائي مع كل push</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="se2" value="2"><span>نشر تلقائي</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="se2" value="3"><span>مراجعة يدوية</span></label>
</div>
<p class="quiz__explain">Continuous Integration.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">أغلى إصلاح باج بيحصل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="se3" value="1"><span>في التصميم</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="se3" value="2"><span>في الاختبار</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="se3" value="3"><span>في الإنتاج</span></label>
</div>
<p class="quiz__explain">لأنه بيوصل للمستخدمين.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">YAGNI معناها؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="se4" value="1"><span>اكتب كل الاحتياطات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="se4" value="2"><span>متبنيش حاجة مش محتاجها دلوقتي</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="se4" value="3"><span>استخدم آخر تقنية</span></label>
</div>
<p class="quiz__explain">البساطة الأول.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">هرم الاختبار: أكتر حاجة إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="se5" value="1"><span>Unit</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="se5" value="2"><span>E2E</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="se5" value="3"><span>Manual</span></label>
</div>
<p class="quiz__explain">سريع ورخيص.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: نظام طلبات مصمم" >}}
خد نظام طلبات بسيط، وأعد تصميمه بمبادئ SOLID.

**معايير النجاح:**
- فصل المسؤوليات (Item، Order، Service، Policy).
- سياسة خصم قابلة للتوسع (زي ما في الكود).
- 10 اختبارات على الأقل.
- README يشرح الهيكل والقرارات.
- Pipeline بسيط (سكربت بيشغّل الاختبارات).

**تحدي إضافي:** ضيف سياسة خصم مركبة (خصم + كوبون) من غير تعديل أي class موجود.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين Waterfall وAgile؟

**الإجابة:** Waterfall بيخطط كل حاجة من الأول، وبيسلّم مرة واحدة، ومناسب لو المتطلبات ثابتة. Agile بيتسلّم على مراحل صغيرة (Sprints)، وبيتقبّل التغيير، ومناسب لو المتطلبات بتتغير.

اللي بيفرّقك: إنك تذكر إن Agile مش «مفيش تخطيط»، هو تخطيط مستمر. وتذكر إن الفريق هو اللي بيحدد الطريقة، والإطار بيتبني حسب المشروع مش العكس.
{{< /interview >}}

{{< summary >}}
- هندسة البرمجيات = كود يعيش ويتغيّر.
- Agile بيتسلّم على مراحل، وبيتقبّل التغيير.
- Review واختبارات وCI/CD بيحموا الكود.
- الدَين التقني مش عيب لو مخطط.
{{< /summary >}}

{{< again >}}
تخيل إنك بتكتب كتاب. لو كتبت كل صفحة مرة واحدة ونشرت، مش هتقدر تصلّح. لو راجعت كل فصل، وخلّيت حد يقرا، النتيجة أحسن. الكود كده: راجع واختبر قبل ما تنشر.
{{< /again >}}

{{< grandma >}}
زي ما تبني حيطة طوب. لو كل طوبة مش مستوية، الحيطة هتقع بعد شوية. لو كل طوبة مظبوطة، الحيطة بتقف سنين. الكود كده: كل جزء مظبوط، البرنامج بيعيش.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Google Engineering Practices](https://google.github.io/eng-practices/) — مراجعة الكود
- [The Twelve-Factor App](https://12factor.net/) — إعداد ونشر التطبيقات
