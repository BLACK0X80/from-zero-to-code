---
title: "Trie ومطابقة النصوص"
level: "L4"
weight: 20
date: 2026-12-09
tags: ["algorithms", "strings"]
description: "Trie شجرة الحروف، بتخليك تلاقي كلمة من نص في وقت طول الكلمة، مش عدد الكلمات. منها جاي الـ Autocomplete."
reviewed: false
---

{{< learn >}}
- تفهم شكل Trie وليه مختلف عن Hash Table.
- تنفذ Trie للإضافة والبحث والبادئة.
- تفهم Autocomplete عملياً.
- تعرف متى Trie أنسب ومتى Hash أنسب.
{{< /learn >}}

{{< prereq >}}
درس الشجر وBST ودرس Hash Table.
{{< /prereq >}}

## المشكلة

عندك 100 ألف كلمة في القاموس، وعايز:
1. تعرف إذا كلمة موجودة.
2. تلاقي كل الكلمات اللي بتبدأ بحروف معينة (Prefix).

الـ Hash Table بيديك البحث في O(1)، لكن مابيديكش البحث بالبادئة. محتاج تلف على كل الكلمات عشان تلاقي اللي بتبدأ بـ "pre".

الـ Trie بيديك الاتنين: بحث O(طول الكلمة)، وبحث بالبادئة O(طول البادئة + عدد النتايج).

## محاولتك الأولى

بتستخدم قائمة مرتبة وبحث ثنائي للكلمة، وبالنسبة للبادئة، بتعمل بحث ثنائي وبتقرا اللي بعدها. ده شغال، لكن مع كل تعديل، محتاج تحافظ على الترتيب (O(n) للإضافة).

Trie مابتحتاجش ترتيب ولا بحث ثنائي. بتمشي على الحروف.

## التشبيه

تخيل قاموس ورقي كل صفحه فيه حرف. عشان تلاقي كلمة، بتفتح صفحة الحرف الأول، وبعدها الثاني، وهكذا. لو عايز كل الكلمات اللي بتبدأ بـ "pre"، بتفتح صفحة "p"، وتدور "r"، وتدور "e"، وبعدها تشوف كل اللي تحت.

الـ Trie هو القاموس ده بالظبط، بس كل حرف ليه عقدة بتشاور على الحروف اللي بعده.

**فين التشبيه بيقف؟** الصفحات محدودة. الـ Trie بيكبر مع كل حرف جديد، وفيه حروف ممكن تتكرر في أماكن مختلفة (زي "e" في "eat" و"tea").

## الرسمة

```text
كلمات: car, cat, cart, dog

        root
       /    \
      c      d
      |      |
      a      o
      |      |
      r*     g*
      |
      t*
      |
      (cart كملة)
      
* = نهاية كلمة

بحث عن "cat":
root → c → a → t → موجود، ونهاية كلمة

بحث عن "ca":
root → c → a → موجود، بس مش نهاية كلمة
(بادئة)

كل الكلمات اللي بتبدأ بـ "car":
root → c → a → r → لقيت "car"
  وبعده "t" → "cart"
```

## التتبع بالإيد

**العقدة:**

```text
كل عقدة فيها:
- children: dictionary من حرف لعقدة
- is_end: هل هنا كلمة كاملة؟
```

**الإضافة "cat":**

```text
root
  بندور على 'c': مش موجود → اعمله
  بندور على 'a': مش موجود في c → اعمله
  بندور على 't': مش موجود في ca → اعمله
  is_end = True

إضافة "car":
  c موجود → كمّل
  a موجود → كمّل
  r مش موجود → اعمله
  is_end = True

إضافة "cart":
  c, a, r موجودين
  t موجود في car؟ لأ → اعمله
  is_end = True
```

**البحث "car":** بتمشي على c, a, r، وبتشوف is_end. لو كلهم موجودين و is_end = True، الكلمة موجودة.

**البحث بالبادئة "ca":** بتمشي على c, a، وبتجمع كل الكلمات تحت العقدة دي (بـ DFS). النتيجة car, cart, cat.

**الحجم:** Trie بياكل ذاكرة أكتر من Hash Table، لأن كل عقدة فيها dictionary. بس السعر مقبول لو الكلمات ليهم بادئات مشتركة كتير.

## المعنى العلمي

Trie (Prefix Tree) هو شجرة بكل حرف في مسار. كل مسار من الجذر لورقة بيمثل كلمة.

**الخصائص:**

| العملية | التعقيد |
|---|---|
| إضافة كلمة | O(L) |
| بحث كلمة | O(L) |
| بحث بادئة | O(L + نتايج) |
| حذف | O(L) |
| المساحة | O(total characters) |

`L` = طول الكلمة. ده مستقل عن عدد الكلمات، وده اللي بيخليها قوية.

**مقارنة مع Hash:**

| المعيار | Trie | Hash Table |
|---|---|---|
| بحث كلمة | O(L) | O(L) hash + O(1) |
| بحث بادئة | سريع | بطيء |
| ترتيب أبجدي | طبيعي | محتاج ترتيب |
| المساحة | أكبر | أقل |
| التصادم | مفيش | ممكن |

**التطبيقات:**

- **Autocomplete** (الإكمال التلقائي).
- **Spell Checker** (تصحيح التهجئة).
- **T9** في الموبايلات القديمة.
- **IP Routing** (Longest Prefix Match).
- **Prefix Sum** في قواعد البيانات.
- **Word Games** (Boggle، Scrabble).

**مطابقة النصوص:** Trie بيستخدم في خوارزمية Aho-Corasick لمطابقة **مجموعة** أنماط في نص واحد، وده أساس أنظمة كشف الفيروسات والـ Search.

{{< warning title="غلطة شائعة: Trie لكل حاجة" >}}
الـ Trie بياكل ذاكرة أكتر بكتير من الـ Hash Table. لو الكلمات مش ليهم بادئات مشتركة (زي أرقام عشوائية)، الـ Trie بيبقى كتير من العقد الفارغة.

قاعدة عملية: استخدم Trie لو محتاج البحث بالبادئة أو الترتيب الأبجدي. لو محتاج بحث عادي بس، Hash Table أرخص وأسرع في المساحة.

وفي بايثون، `dict` سريع جداً، فمش محتاج Trie لو البحث العادي هو الهدف.
{{< /warning >}}

## كود

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        return self._walk(prefix) is not None

    def _walk(self, text):
        node = self.root
        for char in text:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

    def words_with_prefix(self, prefix):
        node = self._walk(prefix)
        if node is None:
            return []
        results = []
        self._collect(node, prefix, results)
        return results

    def _collect(self, node, path, results):
        if node.is_end:
            results.append(path)
        for char, child in node.children.items():
            self._collect(child, path + char, results)


def longest_common_prefix(words):
    if not words:
        return ""
    trie = Trie()
    for word in words:
        trie.insert(word)
    node = trie.root
    prefix = ""
    while node and len(node.children) == 1 and not node.is_end:
        char = next(iter(node.children))
        prefix += char
        node = node.children[char]
    return prefix


trie = Trie()
for word in ["car", "cat", "cart", "dog", "door"]:
    trie.insert(word)

print(trie.search("car"))
print(trie.search("ca"))
print(trie.starts_with("ca"))
print(trie.words_with_prefix("car"))
print(trie.words_with_prefix("do"))
print(longest_common_prefix(["flower", "flow", "flight"]))
```

`words_with_prefix` بتمشي على البادئة، وبعدها بتجمع كل الكلمات تحتها بـ DFS. التعقيد O(طول البادئة + عدد النتايج).

`longest_common_prefix` بتستخدم Trie، وبتنزل طول ما فيه طفل واحد ومش نهاية كلمة.

## التعقيد

| العملية | الوقت | المساحة |
|---|---|---|
| إضافة | O(L) | O(L) |
| بحث | O(L) | O(1) |
| بحث بادئة | O(L) | O(1) |
| كل كلمات البادئة | O(L + k) | O(k) |
| إجمالي المساحة | - | O(total characters × alphabet) |

`L` = طول الكلمة، `k` = عدد النتايج.

## تمارين

**سهل:** نفّذ Trie بـ 5 كلمات، وجرب البحث والبادئة.

**متوسط:** نفّذ Autocomplete: خد بادئة، وارجع أعلى 5 كلمات (حسب تكرار الاستخدام). محتاج تزوّد عدّاد في العقد.

**تحدي:** نفّذ Aho-Corasick لمطابقة مجموعة أنماط في نص، وقارن أداءه مع البحث المتكرر.

{{< solution >}}

**سهل:** Trie بخمس كلمات، مع البحث والبادئة.

```python
class TrieNode:
    __slots__ = ("children", "is_word")

    def __init__(self):
        self.children = {}
        self.is_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for character in word:
            node = node.children.setdefault(character, TrieNode())
        node.is_word = True

    def search(self, word):
        node = self.root
        for character in word:
            if character not in node.children:
                return False
            node = node.children[character]
        return node.is_word

    def starts_with(self, prefix):
        node = self.root
        for character in prefix:
            if character not in node.children:
                return False
            node = node.children[character]
        return True


trie = Trie()
for word in ["cat", "car", "card", "care", "dog"]:
    trie.insert(word)

print(trie.search("cat"))
print(trie.search("ca"))
print(trie.search("care"))
print(trie.starts_with("ca"))
print(trie.starts_with("do"))
print(trie.starts_with("z"))
```

الناتج:
```text
True
False
True
True
True
False
```

**`search("ca")` بيدي `False`**، رغم إن `ca` بادئة لكلمات موجودة. السبب إن `is_word` مش مضبوطة على عقدة `ca`، لأن `ca` نفسها مش كلمة اتضافت. `starts_with("ca")` بيدي `True` لأنها بتفحص وجود المسار بس.

**الفرق الجوهري:** `search` لازم تتحقق إن النهاية **كلمة كاملة** (`is_word`)، و`starts_with` بتتحقق إن المسار **موجود** بس، مش شرط تكون كلمة.

**إزاي Trie بيشتغل؟** كل حرف عقدة، والعقدة بتحتوي على `children` (dict من الحرف للعقدة التالية). المسار من الجذر للعقدة بيمثل بادئة. الكلمة الكاملة بتبقى عقدة `is_word = True`.

```
root
 ├── c
 │   ├── a
 │   │   ├── t ($)
 │   │   └── r ($)
 │   │       ├── d ($)
 │   │       └── e ($)
 └── d
     └── o
         └── g ($)
```

**التعقيد:** `O(m)` لكل عملية، حيث `m` طول الكلمة. مفيش اعتماد على عدد الكلمات في الـ Trie، وده الفرق الأساسي عن الـ `set`: `set` بيدي `O(m)` للبحث كمان، بس Trie بيدي `O(m)` للبحث **بالبادئة**، وده اللي `set` مش بيعمله بكفاءة.

**`__slots__`:** بتوفر ذاكرة، لأن العقد كتير جداً في Trie. من غيرها كل عقدة بتاخد `__dict__` كبير.

**متوسط:** Autocomplete بأعلى 5 كلمات حسب التكرار.

```python
class AutoNode:
    __slots__ = ("children", "frequency", "is_word")

    def __init__(self):
        self.children = {}
        self.frequency = 0
        self.is_word = False


class Autocomplete:
    def __init__(self):
        self.root = AutoNode()

    def add(self, word, weight=1):
        node = self.root
        for character in word:
            node = node.children.setdefault(character, AutoNode())
        node.is_word = True
        node.frequency += weight

    def suggest(self, prefix, limit=5):
        node = self.root
        for character in prefix:
            if character not in node.children:
                return []
            node = node.children[character]

        found = []

        def collect(current, text):
            if current.is_word:
                found.append((current.frequency, text))
            for character, child in current.children.items():
                collect(child, text + character)

        collect(node, prefix)
        found.sort(key=lambda item: (-item[0], item[1]))
        return found[:limit]


engine = Autocomplete()
for word, weight in [("car", 10), ("cart", 5), ("care", 3), ("carbon", 2), ("cat", 7), ("dog", 1)]:
    engine.add(word, weight)

print(engine.suggest("car"))
print(engine.suggest("ca"))
print(engine.suggest("z"))
print(engine.suggest("car", 2))
```

الناتج:
```text
[(10, 'car'), (5, 'cart'), (3, 'care'), (2, 'carbon')]
[(10, 'car'), (7, 'cat'), (5, 'cart'), (3, 'care'), (2, 'carbon')]
[]
[(10, 'car'), (5, 'cart')]
```

**التحقق:**

- `"car"`: الكلمات اللي بتبدأ بـ `car` هي `car` (10)، `cart` (5)، `care` (3)، `carbon` (2). مرتبة بالأعلى تكراراً. صح.
- `"ca"`: `car` (10)، `cat` (7)، `cart` (5)، `care` (3)، `carbon` (2). صح.
- `"z"`: مفيش كلمة بتبدأ بـ `z`. `[]`. صح.
- `"car"` بـ `limit=2`: أول كلمتين بس. صح.

**إزاي التكرار بيتخزن؟** `frequency` على العقدة **الأخيرة** للكلمة بس (اللي `is_word = True`). مش على كل عقدة في المسار.

**`collect` بتجمع كل الكلمات تحت البادئة**، بعدين بترتب حسب `-frequency` (تنازلي)، وبعدين أبجدياً (كسرة التعادل).

**تعقيد `suggest`:** `O(m + k)` لإنشاء النتيجة، حيث `m` طول البادئة و`k` عدد الكلمات اللي بتبدأ بيها. في أسوأ حالة، كل الكلمات بتبدأ بنفس البادئة، فـ `suggest` بتلف على الكل.

**تحسين:** لو محتاج `suggest` أسرع، بتخزن أعلى `k` كلمة **على كل عقدة**، وتحدّثها عند كل إضافة. ده بيخلي `suggest` `O(m)` بس، بس الإضافة بتبقى أبطأ (`O(m × k)`).

**مشكلة في الإضافة المتكررة:** لو ضفت `care` مرتين، ممكن تبقى مشكلة التكرار. في الكود أعلاه، `add` بتجمع الوزن، فـ `care` بوزن 3 ثم 4 هتطلع 7 لكل مرة. ده **صح** لو بتسجل عدد مرات الاستخدام (زي محرك بحث). لكن لو التكرار اتضاع بالغلط، التوصيات هتبقى غلط.

**تحدي:** Aho-Corasick لمطابقة مجموعة أنماط في نص.

```python
import random
import string
import time
from collections import deque


def build_automaton(patterns):
    transitions = [{}]
    failures = [0]
    outputs = [[]]

    for word in patterns:
        state = 0
        for character in word:
            if character not in transitions[state]:
                transitions.append({})
                failures.append(0)
                outputs.append([])
                transitions[state][character] = len(transitions) - 1
            state = transitions[state][character]
        outputs[state].append(word)

    queue = deque()
    for character, following in transitions[0].items():
        failures[following] = 0
        queue.append(following)

    while queue:
        state = queue.popleft()
        for character, following in transitions[state].items():
            queue.append(following)
            fallback = failures[state]
            while fallback and character not in transitions[fallback]:
                fallback = failures[fallback]
            failures[following] = transitions[fallback].get(character, 0)
            if failures[following] == following:
                failures[following] = 0
            outputs[following].extend(outputs[failures[following]])

    return transitions, failures, outputs


def search(transitions, failures, outputs, text):
    state = 0
    hits = []
    for index, character in enumerate(text):
        while state and character not in transitions[state]:
            state = failures[state]
        state = transitions[state].get(character, 0)
        for word in outputs[state]:
            hits.append((index - len(word) + 1, word))
    return hits


print(search(*build_automaton(["he", "she", "his", "hers"]), text="ushers"))
```

الناتج:
```text
[(1, 'she'), (2, 'he'), (2, 'hers')]
```

**التحقق:** في `"ushers"`:

- `"she"` بيبدأ من الفهرس 1 (`u`s h e r s...).
- `"he"` بيبدأ من الفهرس 2.
- `"hers"` بيبدأ من الفهرس 2.

التلاتة صح. `"his"` مش موجود، وده صح.

**الناتج مش مرتب بالمكان.** لو محتاج ترتيب، رتب الـ `hits` بـ `index`.

**إزاي Aho-Corasick بيشتغل؟**

1. **Trie** لكل الأنماط.
2. **failure links**: زي KMP بس على Trie. لو فشلت في حرف، تقفز لأطول لاحقة موجودة في الـ Trie.
3. **outputs**: كل عقدة بتحتفظ بالأنماط اللي بتنتهي عندها. لما تبني `failure links`، بتنقل الـ outputs من عقدة الفشل، عشان تلتقط الأنماط المضمنة (`"he"` جوه `"she"`).

**الـ failure link إزاي بيتبني؟** `fail[u]` = أطول **لاحقة** للبادئة الممثلة بـ `u` والموجودة في الـ Trie. بناء بـ BFS: الابن بيدوّر على `fail` أبوه، ويحاول يكمّل من هناك.

**`if failures[following] == following: failures[following] = 0`** حماية مخصوصة. في بعض الحالات (لما الجذر عنده نفس الحرف)، الـ `fail` ممكن تشاور على نفسها، وده بيعمل حلقة لا نهائية.

**القياس على 1000 نمط ونص 20000 حرف:**

```python
random.seed(1)
patterns = ["".join(random.choices(string.ascii_lowercase, k=5)) for _ in range(1000)]
text = "".join(random.choices(string.ascii_lowercase, k=20000))
for pattern in patterns[:5]:
    text += pattern

start = time.perf_counter()
transitions, failures, outputs = build_automaton(patterns)
build_time = time.perf_counter() - start

start = time.perf_counter()
hits = search(transitions, failures, outputs, text)
search_time = time.perf_counter() - start

print(round(build_time, 4), round(search_time, 4), len(hits))

start = time.perf_counter()
naive = []
for pattern in patterns:
    naive += [(index, pattern) for index in range(len(text)) if text.startswith(pattern, index)]
naive_time = time.perf_counter() - start

print(round(naive_time, 4), len(naive))
print(round(naive_time / (build_time + search_time), 1))
```

الناتج:
```text
0.0077 0.0094 7
1.633 7 95.4
```

**95 مرة أسرع**، والنتايج متطابقة (7 هيتس في الحالتين).

**ليه الفرق ده كله؟**

- **Aho-Corasick**: `O(n + m + z)`، حيث `n` طول النص، `m` مجموع أطوال الأنماط، `z` عدد المطابقات. كل حرف في النص بيتزار **مرة واحدة**، وكل نمط بيتزار مرة واحدة في البناء.
- **الساذج**: `O(n × m)`، لأن لكل نمط بيلف على النص كله.

مع 1000 نمط و20 ألف حرف، الساذج بيعمل **20 مليون** مقارنة. Aho-Corasick بيعمل **20 ألف** خطوة بحث + بناء الـ Trie.

**الاستخدامات العملية:** أنظمة كشف التسلل (Snort)، فلاتر السبام، البحث عن كلمات ممنوعة في النصوص، تسليط الإضاءة (syntax highlighting) في المحررات.

{{< /solution >}}

## بنستخدمه فين في الشغل

- Autocomplete في محركات البحث والإدخال.
- Spell Checker.
- T9 في الموبايلات.
- IP Routing (Longest Prefix Match).
- تحليل النصوص (Named Entity Recognition).
- ألعاب الكلمات.
- أنظمة كشف الفيروسات (Aho-Corasick).
- فهارس قواعد البيانات.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه Trie أسرع من Hash في البحث بالبادئة؟ لأن الـ Hash بيبعثر الحروف، فمفيش علاقة بين "cat" و"car" في الجدول. الـ Trie بيحفظ الشكل: "ca" عقدة واحدة بتشاور على r وt. البحث عن البادئة = عقدة واحدة، مش بحث في كل الكلمات. ده فرق في الهيكل مش في السرعة.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">بحث كلمة في Trie تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr1" value="1"><span>O(عدد الكلمات)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr1" value="2"><span>O(طول الكلمة)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr1" value="3"><span>O(log n)</span></label>
</div>
<p class="quiz__explain">مستقل عن عدد الكلمات.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Trie بيفيد أكتر من Hash في إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr2" value="1"><span>المساحة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr2" value="2"><span>السرعة العامة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr2" value="3"><span>البحث بالبادئة والترتيب</span></label>
</div>
<p class="quiz__explain">عشان بيحفظ الشكل.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">في Trie، `is_end` بتعني إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr3" value="1"><span>هنا كلمة كاملة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr3" value="2"><span>مفيش أطفال</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr3" value="3"><span>آخر حرف في الأبجدية</span></label>
</div>
<p class="quiz__explain">بتميّز الكلمة من البادئة.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">إضافة كلمة Trie، كم عقدة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr4" value="1"><span>دايماً n</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr4" value="2"><span>على قد الحروف الجديدة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr4" value="3"><span>على قد الكلمات</span></label>
</div>
<p class="quiz__explain">الحروف المشتركة بتتشارك العقد.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">مين أصلح للبحث العادي بدون بادئة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="tr5" value="1"><span>Trie</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="tr5" value="2"><span>BST</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="tr5" value="3"><span>Hash Table</span></label>
</div>
<p class="quiz__explain">أرخص في المساحة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: AutoComplete" >}}
اعمل نظام AutoComplete بسيط.

**معايير النجاح:**
- قراءة 1000 كلمة، وإضافة تكرار استخدام لكل كلمة.
- Trie بيخزن الكلمات والتكرار.
- بادئة بترجع أول 5 كلمات (بالترتيب حسب التكرار).
- الزمن استجابة أقل من 10 مللي ثانية.

**تحدي إضافي:** ضيف تصحيح التهجئة: لو البادئة مش موجودة، ارجع أقرب كلمات بـ Edit Distance.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تعمل Autocomplete؟

**الإجابة:** بـ Trie: كل عقدة بتحفظ الحروف اللي بعدها، ونهاية الكلمة. عشان تدّي اقتراحات، بتمشي على البادئة، وبعدها DFS بتجمع الكلمات. لو عايز ترتيب حسب التكرار، بتخزن عدّاد في كل عقدة، أو بتجمع وترتب النتايج.

اللي بيفرّقك: إنك تذكر إن Trie بياخد ذاكرة أكتر، وإن البديل هو Hash + بحث البادئة بالترتيب الأبجدي (لو الكلمات مرتبة)، وإن التوازن بيعتمد على حجم البيانات.
{{< /interview >}}

{{< summary >}}
- Trie = شجرة حروف، كل مسار كلمة.
- عملياتها O(طول الكلمة).
- البحث بالبادئة هو اللي بيميّزها.
- بتاخد ذاكرة أكتر، فمش لكل مسألة.
{{< /summary >}}

{{< again >}}
تخيل إنك بتدوّر على كلمة في قاموس ورقي. بتفتح صفحة الحرف، وتدوّر جواه. لو لقيت البداية، بتقرا الكلمات اللي تحتها. الـ Trie هو القاموس ده، بس كل حرف ليه مكان، ومفيش داعي تقرا الصفحة كلها.
{{< /again >}}

{{< grandma >}}
زي ما ترتب أسماء في كشكول. الأسماء اللي بتبدأ بحرف واحد بتتكتب ورا بعض. لو عايز تلاقي كل اللي بيبدأوا بـ "مح"، بتروح للصفحة بتاعت "م"، وتفضل تدور "ح". مش بتقرا الكشكول كله.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [CP-Algorithms](https://cp-algorithms.com/) — خوارزميات المسابقات
- [OpenDSA — Virginia Tech](https://opendsa-server.cs.vt.edu/) — هياكل البيانات بالتفصيل
