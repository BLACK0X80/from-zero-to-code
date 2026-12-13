**سهل:** 16 جيجا = `16 × 1024 = 16384` ميجا. كل تاب 300 ميجا.

```text
16384 ÷ 300 = 54.6
```

يعني 54 تاب كاملين، وفاضل `16384 - (54 × 300) = 184` ميجا مش كفاية لتاب خامس وخمسين.

```python
ram_mb = 16 * 1024
tab_mb = 300
tabs = ram_mb // tab_mb
left = ram_mb % tab_mb
print(tabs, left)
print(ram_mb - tabs * tab_mb)
```

الناتج `54 184` و`184`. استخدمت `//` (قسمة صحيحة) مش `/`، لأنك بتسأل عن عدد تابات كاملة، ومفيش "نص تاب".

**متوسط:**

```python
apps = [
    ("Chrome", 900),
    ("VS Code", 450),
    ("Terminal", 120),
    ("Spotify", 380),
    ("Discord", 300),
    ("Slack", 420),
    ("WhatsApp", 200),
    ("Notepad", 40),
    ("Photoshop", 1500),
    ("Steam", 600),
]

total = 0
for name, size in apps:
    print(name, size, "MB")
    total += size

print("المجموع:", total, "MB")
print("من الرام:", round(total / (16 * 1024) * 100, 1), "%")
```

المجموع `4910` ميجا، وده حوالي `30.0%` من 16 جيجا. استخدمت `tuple` جوه `list` عشان كل برنامج ليه اسم وحجم مع بعض، مش قائمتين منفصلين لازم تفضلوا متزامنين.

**تحدي:**

```python
ram_mb = 16 * 1024
used = 0

while used < ram_mb:
    text = input("حجم التاب بالميجا: ")
    try:
        size = float(text)
    except ValueError:
        print("اكتب رقم")
        continue

    if size <= 0:
        print("الحجم لازم يكون أكبر من صفر")
        continue

    used += size
    percent = used / ram_mb * 100
    print("استخدمت", round(percent, 1), "%")

    if percent >= 100:
        print("الرام امتلت")
        break
```

الـ `continue` بيرجع لبداية الحلقة من غير ما يضيف حاجة، فالمدخل الغلط مش بيأثر على الحساب. الـ `break` بيوقف بس لما النسبة توصل 100 أو أكتر.

خد بالك: ممكن تتجاوز 100% في آخر تاب، لأن الحلقة بتزيد وبعدين تتحقق. لو عايز تمنع التجاوز، اتحقق قبل ما تضيف: `if used + size > ram_mb: ... break`.
