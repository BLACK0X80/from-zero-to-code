**سهل:**

```python
name = "أحمد"
for letter in name:
    print(letter, ord(letter))

codes = [0x0623, 0x062D, 0x0645, 0x062F]
print("".join(chr(code) for code in codes))
```

`ord` بيدي رقم Unicode للحرف، و`chr` بترجعه. للعربي الأرقام بين `0x0600` و`0x06FF`.

**متوسط:**

```python
def invert_hex(color):
    red = int(color[0:2], 16)
    green = int(color[2:4], 16)
    blue = int(color[4:6], 16)
    return "%02X%02X%02X" % (255 - red, 255 - green, 255 - blue)


print(invert_hex("38B764"))
```

الناتج `C7489B`. `38` بقى `C7` (لأن `255 - 56 = 199 = C7`)، و`B7` بقى `48`، و`64` بقى `9B`.

`%02X` معناها: اطبع الرقم بـ hex بحرفين على الأقل، ولو رقم واحد حط صفر في الأول. من غير `02`، الرقم `8` هيطلع `8` مكان `08`، واللون هيبقى غلط.

**تحدي:**

```python
def utf8_len(text):
    total = 0
    for char in text:
        code = ord(char)
        if code <= 0x7F:
            total += 1
        elif code <= 0x7FF:
            total += 2
        elif code <= 0xFFFF:
            total += 3
        else:
            total += 4
    return total


for sample in ["hello", "مرحبا", "aب", "€"]:
    print(repr(sample), utf8_len(sample), len(sample.encode("utf-8")))
```

الناتج:
```text
'hello' 5 5
'مرحبا' 10 10
'aب' 3 3
'€' 3 3
```

الحرف العربي في نطاق `0x0600`–`0x06FF`، فهو أكبر من `0x7F` وأصغر من `0x7FF`، يعني بايتين. عشان كده `مرحبا` (5 حروف) = 10 بايت. و`€` رقمه `0x20AC`، أكبر من `0x7FF`، فبياخد 3 بايت. الحروف اللي رقمها فوق `0xFFFF` (زي رموز CJK الموسّعة) بتاخد 4 بايت، وده الفرع الأخير في الدالة.

القواعد دي جاية من تصميم UTF-8 نفسه: البايت الأول بيقول للقارئ كام بايت جايين بعده، عشان كده الترميز ده بيتقرا صح من غير ما تعرف من فين الكلمة بتبدأ.

اختبار جانبي مهم: `len(sample)` بيدي عدد الحروف مش البايتات، فمينفعش تستخدمه للتحقق من حجم النص في الشبكة أو الملفات.
