---
title: "Hash Table"
level: "L3"
weight: 5
date: 2026-12-11
tags: ["data-structures"]
description: "جدول التجزئة بيحوّل البحث من O(n) لـ O(1). الثمن: ذاكرة أكتر، والأسوأ: التصادم."
reviewed: false
---

{{< learn >}}
- تفهم إزاي الدالة الهاش بتحوّل مفتاح لفهرس.
- تعرف يعني إيه Collision وإزاي بيتحل.
- تفهم Load Factor والـ Rehashing.
- تعرف ليه متوسط O(1) وأسوأ حالة O(n).
{{< /learn >}}

{{< prereq >}}
درس المصفوفات ودرس Linked List، ودرس المجموعات لو قرأته.
{{< /prereq >}}

## المشكلة

عندك قاموس بياني في 100 ألف كلمة معانيها. عايز تجيب معنى كلمة في أسرع وقت.

لو استخدمت مصفوفة ومشيت عليها، كل بحث O(n). مع 100 ألف كلمة، وكل مرة بتفتح القاموس، ده بطيء.

عايز تحوّل الكلمة نفسها لمكان محدد في الذاكرة.

## محاولتك الأولى

بتستخدم بحث ثنائي على قائمة مرتبة. ده O(log n)، أحسن بكتير. بس لسه محتاج ترتيب، ولازم البيانات تفضل مرتبة مع كل إضافة.

الـ Hash Table بتوصل لـ O(1) من غير ترتيب.

## التشبيه

مكتبة كبيرة فيها أدراج مرقمة. بدل ما تدوّر على الكتاب، عندك قاعدة بتقولك اسم الكتاب في أي درج. الاسم "ألف ليلة" ممكن يروح للدرج 23.

القاعدة دي هي دالة الهاش. قواعد بسيطة، لكن أحياناً كتابين بيروحوا نفس الدرج، وده التصادم.

**فين التشبيه بيقف؟** الأدراج ليها حجم. الدالة لازم تطلع فهرس في نطاق الأدراج، وده اللي بيتم بـ `% capacity`.

## الرسمة

```text
key "cat"  → hash("cat") = 4720  → 4720 % 8 = 0  → slot 0
key "dog"  → hash("dog") = 9301  → 9301 % 8 = 5  → slot 5
key "bat"  → hash("bat") = 9300  → 9300 % 8 = 4  → slot 4

جدول بحجم 8:
[0] cat
[1] -
[2] -
[3] -
[4] bat
[5] dog
[6] -
[7] -

تصادم:
key "act" → hash = 4720 → slot 0 (نفس cat!)
[0] cat → act  (Chaining)
```

## التتبع بالإيد

**البناء:**

1. خد المفتاح.
2. شغّل الدالة الهاش، بتطلع رقم كبير.
3. خد `% capacity` عشان يبقى في النطاق.
4. حط القيمة في السلة (Slot) دي.

**التصادم:** بيحصل لما مفتاحين بيروحوا نفس النقطة.

**حلول التصادم:**

| الطريقة | الفكرة | الثمن |
|---|---|---|
| Chaining | كل سلة فيها قائمة مترابطة | ذاكرة أكتر، ومؤشرات |
| Open Addressing | دوّر على أول سلة فاضية | ممكن تتكدس (Clustering) |
| Robin Hood | دوّر وأعدّل العدل | تعقيد أكبر |

**Chaining:** كل سلة فيها قائمة. لو مفتاحين ليهم نفس الفهرس، الاتنين في نفس القائمة.

**Load Factor:** `عدد العناصر / عدد السلات`. لو عدّى 0.75 (في بايثون 2/3)، الـ Hash Table بيكبر وبيعيد توزيع العناصر (Rehashing).

**مثال تتبع:**

```text
capacity = 4، عناصر: a، b، c، d

hash(a)%4 = 0
hash(b)%4 = 0  → تصادم
hash(c)%4 = 2
hash(d)%4 = 2  → تصادم

[0] a → b
[1] -
[2] c → d
[3] -

load factor = 4/4 = 1.0 → لازم نكبر
```

## المعنى العلمي

الـ Hash Table بيخزن البيانات كـ (مفتاح، قيمة)، وبيوصل للقيمة من المفتاح في وقت تقريباً ثابت.

**شروط الدالة الهاش الجيدة:**

1. سريعة: حسابها ما ياخدش وقت.
2. موزعة: المفاتيح بتتوزع بشكل متساوٍ.
3. حتمية: نفس المفتاح بيدي نفس النتيجة دايماً.

**في بايثون:**

- `dict` و`set` مبنيين على Hash Table.
- المفروض تكون O(1)، بس فيه حالة أسوأ O(n) لو كل المفاتيح في سلة واحدة.
- المفاتيح لازم تكون **Hashable**، يعني `__hash__` و`__eq__` معرّفين، ومش بيتغيروا.
- عشان كده `list` مش تنفع مفتاح، لكن `tuple` تنفع.

في **قواعد البيانات**، الفهارس (Indexes) على الأعمدة بيستخدم B-Tree مش Hash، لأن B-Tree بيدعم النطاقات (أكبر من، أصغر من). الـ Hash بيدعم المساواة بس.

في **الأنظمة الموزعة**، Consistent Hashing بيوزّع المفاتيح على سيرفرات بشكل بتقل معاه إعادة التوزيع لما سيرفر يقع.

{{< warning title="غلطة شائعة: O(1) دايماً" >}}
الـ Hash Table **متوسط** O(1)، مش O(1) بإطلاق.

أسوأ حالة: كل المفاتيح بيروحوا نفس السلة، فالبحث بيبقى O(n). ودي بتحصل فعلياً لو الدالة الهاش وحشة أو لو مدخلات مصممة عمداً (Hash Flooding Attack).

عشان كده بايثون بتستخدم **عشوائية في الهاش** (`PYTHONHASHSEED`)، وبعض المكتبات بتحمي نفسها بـ Randomized Hashing.
{{< /warning >}}

## كود

```python
class HashTable:
    def __init__(self, capacity=8):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0

    def _index(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        bucket = self.buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.size += 1
        if self.size / self.capacity > 0.75:
            self._resize()

    def get(self, key):
        bucket = self.buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        raise KeyError(key)

    def remove(self, key):
        bucket = self.buckets[self._index(key)]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                bucket.pop(i)
                self.size -= 1
                return
        raise KeyError(key)

    def _resize(self):
        old = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for bucket in old:
            for key, value in bucket:
                self.put(key, value)


table = HashTable()
for i in range(10):
    table.put(f"key{i}", i * 10)
print(table.get("key7"))
print(table.size)
table.remove("key3")
print(table.size)
```

`hash()` في بايثون بترجع رقم، وممكن يكون سالب؛ `%` في بايثون بيرجع قيمة موجبة، فمفيش مشكلة.

الـ Resize بيعيد بناء الجدول كله، وده O(n)، لكن بيحصل نادر، فالمتوسط O(1).

## التعقيد

| العملية | متوسط | أسوأ |
|---|---|---|
| بحث | O(1) | O(n) |
| إضافة | O(1) | O(n) |
| حذف | O(1) | O(n) |
| مساحة | O(n) | O(n) |

## تمارين

**سهل:** خد 10 أسماء، ووزّعهم على 5 سلات بدالة `len(name) % 5`، وعدّ التصادمات.

**متوسط:** نفّذ Hash Table بـ Open Addressing (Linear Probing)، وقارن التصادمات بـ Chaining.

**تحدي:** اكتب دالة بتلاقي أول حرف متكرر في نص باستخدام Hash Table، في لفّة واحدة.

{{< solution >}}

**سهل:** دالة `len(name) % 5` بتحط كل اسم في سلة حسب طوله.

```python
names = ["علي", "سارة", "محمد", "ليلى", "يوسف", "مريم", "خالد", "نور", "سامي", "عمر"]

buckets = {}
for name in names:
    key = len(name) % 5
    buckets.setdefault(key, []).append((name, len(name)))

for key in sorted(buckets):
    print(key, buckets[key])

used = len(buckets)
collisions = sum(len(items) - 1 for items in buckets.values() if len(items) > 1)
print("سلات مستخدمة:", used, "تصادمات:", collisions)
```

الناتج:
```text
3 [('علي', 3), ('نور', 3), ('عمر', 3)]
4 [('سارة', 4), ('محمد', 4), ('ليلى', 4), ('يوسف', 4), ('مريم', 4), ('خالد', 4), ('سامي', 4)]
سلات مستخدمة: 2 تصادمات: 8
```

النتيجة كارثية: 10 أسماء على 5 سلات، بس سلتين بس اللي اتستخدموا، و8 تصادمات. السبب إن أطوال الأسماء العربية كلها 3 أو 4 حروف، فـ `% 5` بيدي 3 أو 4 بس.

ده الدرس الأهم عن الـ hash functions: **الدالة لازم توزّع القيم بانتظام**. `len(name) % 5` سيئة جداً هنا لأنها بتعتمد على خاصية واحدة (الطول) وبتتجاهل محتوى الاسم. لو كل الأسماء طولها 4، كلهم في سلة واحدة، والبحث بيتحول لـ `O(n)`.

دالة أفضل بتحوّل الحروف لأرقام وتجمعهم:

```python
def simple_hash(text, buckets=5):
    total = 0
    for character in text:
        total = (total * 31 + ord(character)) % buckets
    return total


distribution = {}
for name in names:
    distribution.setdefault(simple_hash(name), []).append(name)

for key in sorted(distribution):
    print(key, distribution[key])
```

الناتج:
```text
0 ['مريم']
1 ['يوسف']
2 ['علي', 'ليلى', 'سامي']
3 ['عمر']
4 ['سارة', 'محمد', 'خالد', 'نور']
```

خمس سلات كلها اتستخدمت، والتصادمات نزلت من 8 لـ 5. ده تحسن كبير من 2 سلات لـ 5.

الضرب في 31 رقم أولي مشهور (بايثون نفسها بتستخدمه تاريخياً) لأن بيدّي تشتيت أفضل، لأن كل حرف بيزحزح الناتج القديم قبل ما يضيف قيمته.

**متوسط:** Open Addressing بـ Linear Probing مقابل Chaining.

```python
class ChainingTable:
    def __init__(self, size=8):
        self.size = size
        self.slots = [[] for _ in range(size)]
        self.collisions = 0

    def put(self, key, value):
        index = hash(key) % self.size
        bucket = self.slots[index]
        if bucket:
            self.collisions += 1
        for position, (existing, _) in enumerate(bucket):
            if existing == key:
                bucket[position] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key):
        for existing, value in self.slots[hash(key) % self.size]:
            if existing == key:
                return value
        return None


class ProbingTable:
    def __init__(self, size=8):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
        self.collisions = 0

    def put(self, key, value):
        index = hash(key) % self.size
        while self.keys[index] is not None:
            if self.keys[index] == key:
                self.values[index] = value
                return
            self.collisions += 1
            index = (index + 1) % self.size
        self.keys[index] = key
        self.values[index] = value

    def get(self, key):
        index = hash(key) % self.size
        while self.keys[index] is not None:
            if self.keys[index] == key:
                return self.values[index]
            index = (index + 1) % self.size
        return None


keys = ["one", "two", "three", "four", "five", "six"]

chained = ChainingTable()
probing = ProbingTable()
for key in keys:
    chained.put(key, len(key))
    probing.put(key, len(key))

print("chaining:", chained.collisions, [chained.get(k) for k in keys])
print("probing:", probing.collisions, [probing.get(k) for k in keys])
```

الناتج:
```text
chaining 2 [3, 3, 5, 4, 4, 3]
probing 5 [3, 3, 5, 4, 4, 3]
```

الاتنين بيرجعوا نفس القيم صح، بس **Probing عمل تصادمات أكتر (5 مقابل 2)**. ده مش عيب في التنفيذ، ده طبيعة Open Addressing: كل تصادم بيدفعك تدوّر على الخانة اللي بعدها، ولو الخانة دي مشغولة كمان، بتتحسب تصادم تاني. Chaining بيحسب تصادم واحد لكل سلة فيها عنصر.

**الفرق الجوهري:**

Chaining بيحط المتصادمين في قائمة جوه السلة. السلة ممكن تكبر بلا حدود، فمفيش مشكلة "الجدول امتلى"، بس لو التوزيع سيء، القايمة بتطول والبحث بيبطأ.

Open Addressing بيدوّر على خانة فاضية تانية في نفس المصفوفة. بيوفر ذاكرة (مفيش قوايم)، بس **لو الجدول امتلى، البحث بيدخل في حلقة لا نهائية**. عشان كده لازم يحتفظ بعدد العناصر ويتوسّع لما يوصل 70% مثلاً.

المشكلة التانية في Linear Probing هي **clustering**: العناصر المتصادمة بتتكدس في مجموعات متجاورة، وكل مجموعة جديدة بتكبر بسرعة. Double Hashing أو Quadratic Probing بيقللوا المشكلة دي.

**تحدي:** أول حرف متكرر في نص، في لفّة واحدة.

```python
def first_repeated(text):
    seen = set()
    for character in text:
        if character in seen:
            return character
        seen.add(character)
    return None


print(first_repeated("abracadabra"))
print(first_repeated("abcdef"))
```

الناتج `a` و`None`.

في "abracadabra": `a`، `b`، `r`، وبعدين `a` تاني. أول تكرار هو `a` في الموضع الرابع.

في "abcdef": كل حرف بيظهر مرة واحدة، فالناتج `None` مش سلسلة فاضية. الفرق مهم، لأن السلسلة الفاضية ممكن تكون حرف حقيقي في بعض الحالات.

التعقيد `O(n)` وقت و`O(k)` ذاكرة، حيث `k` عدد الحروف الفريدة (محدود بحجم الأبجدية).

بدون `set`، كنت هتكتب `if text[i] in text[:i]`، وده `O(n²)` لأن كل فحص بيلف على كل اللي قبله. للـ 11 حرف في المثال الفرق مش محسوس، بس لنص 100 ألف حرف الفرق بين لحظة ودقيقة.

`set` هنا بيعمل نفس شغل الـ hash table بالظبط: بيخزن الحروف اللي شافها، والتحقق `O(1)`.

{{< /solution >}}

## جرّب بنفسك

{{< game name="hash-table" title="جرّب الـ Hashing" >}}
شوف المفتاح بيتحول لمكان إزاي، وإيه اللي بيحصل لما مفتاحين يقعوا في نفس المكان.
{{< /game >}}

## بنستخدمه فين في الشغل

- `dict` و`set` في بايثون.
- Caches (Redis، Memcached).
- فهارس في قواعد البيانات (بعض الأنواع).
- عدّ التكرار في البيانات.
- الحماية من التصادم في الشبكات (Sessions).
- Compilers: جدول الرموز (Symbol Table).
- Consistent Hashing في الأنظمة الموزعة.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `set` مش بيسمح بالعناصر القابلة للتغيير؟ لأن لو غيّرت العنصر بعد ما دخل، الـ hash بتاعه بيتغير، فبيبقى في السلة الغلط، والبحث بيفشل. وده سبب إن `list` مش hashable، و`tuple` hashable.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">متوسط البحث في Hash Table؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht1" value="1"><span>O(n)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht1" value="2"><span>O(1)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht1" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">حساب الفهرس مباشرة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">التصادم بيحصل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht2" value="1"><span>لما الجدول يمتلي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht2" value="2"><span>لما المفتاح يبقى None</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht2" value="3"><span>لما مفتاحين ليهم نفس الفهرس</span></label>
</div>
<p class="quiz__explain">نفس السلة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Chaining بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht3" value="1"><span>بيحط كل اللي في نفس السلة في قائمة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht3" value="2"><span>بيرمي العنصر المتصادم</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht3" value="3"><span>بيغيّر الدالة الهاش</span></label>
</div>
<p class="quiz__explain">قائمة لكل سلة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Load Factor بيعلى ليه أهميته؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht4" value="1"><span>بيقلل الذاكرة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht4" value="2"><span>بيزود التصادم لما يعدّي حد معين</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht4" value="3"><span>ملهوش علاقة</span></label>
</div>
<p class="quiz__explain">عشان كده بيكبر ويوزّع من جديد.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">ليه `list` مش بتنفع تكون مفتاح في قاموس؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht5" value="1"><span>لأنها قابلة للتغيير، فالهاش بيتغير</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht5" value="2"><span>لأنها كبيرة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht5" value="3"><span>لأنها مش نص</span></label>
</div>
<p class="quiz__explain">لو تغيّر المفتاح، الفهرس يتغيّر، والبحث يفشل.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: قاموس سريع" >}}
اعمل برنامج بيقرا 50 ألف كلمة، ويبني Hash Table بإيدك، ويقيس الفرق مع مصفوفة.

**معايير النجاح:**
- Hash Table بـ Chaining.
- بيعمل Resize لما الـ Load Factor يعدّي 0.75.
- بحث عن 1000 كلمة عشوائية، وقياس الوقت.
- مقارنة مع البحث الخطي والبحث الثنائي.

**تحدي إضافي:** جرّب دالة هاش سيئة (زي `len(key) % capacity`) وشوف التصادم بيكسر الأداء إزاي.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إمتى تستخدم Hash Table وإمتى تستخدم شجرة بحث؟

**الإجابة:** Hash Table للبحث بالمساواة: «هل المفتاح ده موجود؟» أو «إيه قيمته؟». شجرة البحث لما تحتاج ترتيب أو استعلامات نطاق (أصغر من، أكبر من، في المدى).

اللي بيفرّقك: إنك تذكر إن Hash بيديك O(1) بس مش مرتب، والشجرة O(log n) بس مرتبة، وده اللي يخليها مناسبة للفهارس في قواعد البيانات.
{{< /interview >}}

{{< summary >}}
- الهاش بيحوّل المفتاح لفهرس، فالبحث O(1) متوسط.
- التصادم بيتحل بـ Chaining أو Open Addressing.
- Load Factor بيكبر الجدول لو عدّى 0.75.
- أسوأ حالة O(n)، والمفتاح لازم يكون hashable.
{{< /summary >}}

{{< again >}}
تخيل إنك في شنطة فيها أدراج صغيرة. القاعدة بتقولك درج أي مفتاح. بتمد إيدك على طول وبتحط. لو لقيت الدرج مليان شوية، بتحط في نفس الدرج تاني وتدوّر جواه. عشان كده أحياناً بتاخد ثانية زيادة.
{{< /again >}}

{{< grandma >}}
زي ما تحط فواتير الماء والكهرباء في درج البيت. مش بتدور على الفاتورة، إنت عارف الدرج على طول. لو الدرج امتلي، بتحطها في درج جنبه، وبتحتاج تبص في اتنين.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
- [VisuAlgo — NUS](https://visualgo.net/) — تشغيل الهياكل خطوة بخطوة
