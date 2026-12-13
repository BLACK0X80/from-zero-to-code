**سهل:**

```python
from pathlib import Path

folder = Path("practice")
folder.mkdir(exist_ok=True)
file = folder / "notes.txt"
file.write_text("سطر أول\nسطر تاني\n", encoding="utf-8")
print(file.read_text(encoding="utf-8"))
```

الناتج سطرين بالظبط زي ما اتكتبوا. لاحظ `encoding="utf-8"`، من غيرها ويندوز ممكن يقرا العربي غلط.

**متوسط:** بتقرا الملف، بتقصّ الأسطر، بتشيل الفراغات، وبتطلع قائمة مرتبة.

```python
from pathlib import Path

words_path = Path("words.txt")
out_path = Path("words_sorted.txt")

lines = [line.strip() for line in words_path.read_text(encoding="utf-8").splitlines()]
lines = [line for line in lines if line]

out_path.write_text("\n".join(sorted(lines)) + "\n", encoding="utf-8")
print(out_path.read_text(encoding="utf-8"))
```

جربت على ملف فيه `banana` و`apple` و`cherry` و`apple`. الناتج:
```text
apple
apple
banana
cherry
```
`apple` اتكرر مرتين لأن الترتيب مش بيشيل المكرر. لو عايز تشيله استخدم `sorted(set(lines))`، بس خد بالك إن ده بيغيّر المعنى لو التكرار مهم.

**تحدي:** المفتاح إنك متقراش الملف مرة واحدة بـ `read_text`، لأن ده بيحمّل الملف كله في الذاكرة. `open` + حلقة بتقرا سطر سطر.

```python
from collections import Counter
from pathlib import Path

counter = Counter()
with Path("big.txt").open(encoding="utf-8") as handle:
    for line in handle:
        counter.update(line.split())

for word, count in counter.most_common(10):
    print(word, count)
```

جربت على ملف 3 أسطر، والناتج:
```text
ياكل 2
السمك 2
القط 1
الكلب 1
اللحمة 1
والسمك 1
في 1
الماء 1
```

استخدمت `Counter` من المكتبة القياسية. لو عايز تعملها بإيدك، `dict` عادي و`counts[w] = counts.get(w, 0) + 1` بيعمل نفس الشغل.

ملاحظة على السطر سطر: `for line in handle` مش بيحمّل الملف كله، بيقرا بلوك بلوك. ده اللي بيخلي البرنامج يشتغل على ملف أكبر من الرام لو الملف سطوره قصيرة.
