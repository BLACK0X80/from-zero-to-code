---
title: "Boss Fight: برنامج مصاريف كامل"
level: "L1"
weight: 13
date: 2026-12-09
tags: ["python"]
boss: true
description: "أول برنامج حقيقي بيكامل كل حاجة في L1: ملفات، قواميس، دوال، أخطاء، وكلاسات. مفيش شرح جديد هنا."
reviewed: false
---

{{< boss title="Boss Fight · L1" >}}
ده اختبار عملي. هتبني برنامج كامل بيشتغل من الـ Terminal، وبيحفظ بياناته في ملف، وبيتعامل مع مدخلات غلط من غير ما يقع.

ماتفتحش درس تاني وإنت بتكتب. خد 60 دقيقة. لو وقفت، ارجع للدرس المرتبط.
{{< /boss >}}

## المطلوب

برنامج اسمه `expenses.py` بيدير مصاريف شخص.

## الوظائف

البرنامج بيشتغل كقائمة أوامر، والمستخدم بيكتب رقم الأمر:

```text
1) أضف مصروف
2) اعرض الكل
3) اعرض تقرير
4) احذف مصروف
5) خروج
```

## القواعد

- البيانات بتتحفظ في `expenses.json` وبتفضل بعد إغلاق البرنامج.
- كل مصروف: مبلغ، تصنيف، تاريخ (سنة-شهر-يوم).
- المبلغ لازم يكون موجب. التصنيف مش فاضي. التاريخ بصيغة `YYYY-MM-DD`.
- البرنامج مايقفش لو المستخدم كتب حاجة غلط. يقول رسالة ويكمل.
- التقرير بيطلع: الإجمالي، المتوسط، أكتر تصنيف صرفت فيه، وإجمالي كل شهر.

## معايير النجاح

- [ ] بيقرا الملف لو موجود، ويبدأ فاضي لو مش موجود.
- [ ] بيحفظ بعد كل تعديل.
- [ ] بيرفض المبلغ السالب أو الصفر.
- [ ] بيرفض التاريخ الغلط.
- [ ] مالوش أي `except:` فاضي، ولا `except Exception: pass`.
- [ ] كل وظيفة في دالة مستقلة.
- [ ] فيه كلاس `Expense` واحد على الأقل.

## التسليم

ارفع `expenses.py` و`expenses.json` في ريبو، ومعاهم `README.md` فيه:

- إزاي تشغّل البرنامج.
- مثال تشغيل كامل (المدخلات والمخرجات).
- القرار التصميمي الواحد اللي إنت فخور بيه.
- الحاجة اللي وقفت فيها وإزاي حليتها.

---

## دليل الحل

الحل ده واحد من طرق كتير، مش الطريقة الوحيدة. قارن اختياراتك بيه.

**الهيكل:**

```python
import json
from datetime import date
from pathlib import Path


class Expense:
    def __init__(self, amount, category, day):
        if amount <= 0:
            raise ValueError("المبلغ لازم يكون أكبر من صفر")
        if not category.strip():
            raise ValueError("التصنيف مطلوب")
        try:
            parts = [int(x) for x in day.split("-")]
            date(*parts)
        except (ValueError, TypeError):
            raise ValueError("التاريخ لازم يكون YYYY-MM-DD")
        self.amount = amount
        self.category = category.strip()
        self.day = day

    def to_dict(self):
        return {"amount": self.amount, "category": self.category, "day": self.day}

    @staticmethod
    def from_dict(data):
        return Expense(data["amount"], data["category"], data["day"])

    def __str__(self):
        return f"{self.day} · {self.category} · {self.amount}"
```

**التحميل والحفظ:**

```python
DATA = Path(__file__).parent / "expenses.json"


def load():
    if not DATA.exists():
        return []
    try:
        raw = json.loads(DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("ملف البيانات تالف، هنبدأ بقائمة فاضية")
        return []
    result = []
    for item in raw:
        try:
            result.append(Expense.from_dict(item))
        except (ValueError, KeyError):
            print("تخطينا سطر تالف")
    return result


def save(expenses):
    payload = [e.to_dict() for e in expenses]
    DATA.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
```

**الإضافة:** لاحظ إن التحقق كله في `Expense`، وده يخلي أي مكان تاني يستخدم الكلاس محمي.

```python
def add(expenses):
    try:
        amount = float(input("المبلغ: "))
        category = input("التصنيف: ")
        day = input("التاريخ (YYYY-MM-DD): ")
        expenses.append(Expense(amount, category, day))
        save(expenses)
        print("تم الحفظ")
    except ValueError as err:
        print("مرفوض:", err)
```

**التقرير:** الجزء اللي بيحتاج قواميس.

```python
def report(expenses):
    if not expenses:
        print("مفيش بيانات")
        return
    total = sum(e.amount for e in expenses)
    print("الإجمالي:", round(total, 2))
    print("المتوسط:", round(total / len(expenses), 2))

    by_category = {}
    by_month = {}
    for e in expenses:
        by_category[e.category] = by_category.get(e.category, 0) + e.amount
        month = e.day[:7]
        by_month[month] = by_month.get(month, 0) + e.amount

    top = max(by_category.items(), key=lambda pair: pair[1])
    print("أكتر تصنيف:", top[0], top[1])

    for month in sorted(by_month):
        print(month, by_month[month])
```

**الحذف:**

```python
def delete(expenses):
    for index, e in enumerate(expenses, start=1):
        print(index, e)
    try:
        target = int(input("رقم المصروف: "))
        if not 1 <= target <= len(expenses):
            print("رقم برة النطاق")
            return
        expenses.pop(target - 1)
        save(expenses)
        print("اتحذف")
    except ValueError:
        print("اكتب رقم صحيح")
```

**الحلقة الرئيسية:**

```python
def main():
    expenses = load()
    actions = {
        "1": add,
        "2": lambda items: [print(e) for e in items] or print("العدد:", len(items)),
        "3": report,
        "4": delete,
    }
    while True:
        print("\n1) أضف  2) اعرض  3) تقرير  4) احذف  5) خروج")
        choice = input("اختيارك: ").strip()
        if choice == "5":
            break
        action = actions.get(choice)
        if action is None:
            print("اختيار غير معروف")
            continue
        action(expenses)
    print("سلام")


if __name__ == "__main__":
    main()
```

## نقاط التقييم

| النقطة | الوزن |
|---|---|
| البيانات بتفضل بعد إعادة التشغيل | 20 |
| التحقق من المدخلات | 20 |
| مفيش وقف عند خطأ | 20 |
| التقرير صح (إجمالي، تصنيف، شهور) | 20 |
| تقسيم الكود لدوال وكلاس واضح | 10 |
| README مفهوم | 10 |

## أخطاء شائعة

- حفظ الملف قبل التحقق، فيبقى فيه بيانات غلط.
- `except Exception: pass` بيخفي كل المشاكل.
- حساب المتوسط بالقسمة على صفر لما القائمة فاضية.
- استخدام `day[:7]` على تاريخ مكتوب بشكل غلط.
- `lambda` معقدة بدل دالة عادية، وده بيصعّب القراية.

## لو خلصت بدري

ضيف:

1. تصدير CSV.
2. فلترة بالمدة (من تاريخ لتاريخ).
3. حد أقصى شهري مع تحذير لو عدّيته.
4. اختبارات بـ `assert` لكل دالة تحقق.

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Python Documentation](https://docs.python.org/3/) — مرجع بايثون الرسمي
- [CS50 — Harvard](https://cs50.harvard.edu/x/) — مقدمة البرمجة والخوارزميات
