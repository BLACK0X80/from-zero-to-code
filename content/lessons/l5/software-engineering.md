---
title: "هندسة البرمجيات"
level: "L5"
weight: 9
date: 2026-12-11
tags: ["engineering"]
description: "هندسة البرمجيات مش «كود نضيف». هي إزاي تبني حاجة تقدر تصلّحها بعد سنتين، ويشتغل عليها 5 ناس، ومتقعش أول ما البيانات تكبر."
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
