---
title: "Queue"
level: "L3"
weight: 4
date: 2026-04-03
tags: ["data-structures"]
description: "Queue هو أول واحد يدخل أول واحد يخرج. منه جاي كل نظام بيوزّع شغل بالعدل، ومنه جاي الـ BFS والـ Buffers."
---

{{< learn >}}
- تفهم قاعدة FIFO وتطبيقاتها.
- تنفذ Queue بمصفوفة دائرية وبقائمة مترابطة.
- تفهم ليه `list.pop(0)` فكرة سيئة.
- تعرف Priority Queue والفرق بينها وبين Queue عادية.
{{< /learn >}}

{{< prereq >}}
درس Stack.
{{< /prereq >}}

## المشكلة

عندك طابعة، و10 أشخاص بيبعتولها أوراق. المفروض تطبع بترتيب اللي بعت الأول. لو خزنت المهام في Stack، هتطبع آخر ورقة الأول، وده مش عدل.

عايز هيكل بيحترم الترتيب: أول داخل أول خارج.

## محاولتك الأولى

```python
queue = []
queue.append(x)
queue.pop(0)
```

ده شغال، لكن `pop(0)` بيزحزح كل العناصر. مع 100 ألف عنصر، كل عملية بتاخد O(n). لازم طريقة تسمح بالحذف من الأول في O(1).

## التشبيه

Queue زي صف عيش. اللي واقف الأول بيتخدم الأول. اللي بييجي، بيقف في الآخر، ومبيدخلش قدام.

**فين التشبيه بيقف؟** الصف ممكن يكون فيه أولويات (طبيب طوارئ). Queue العادية مالهاش أولويات، ولو عايز أولويات، ده **Priority Queue**، وهو هيكل تاني.

## الرسمة

```text
rear                              front
 ↓                                  ↓
[10] → [20] → [30] → [40] → [50]

enqueue(60) → يضاف عند rear
dequeue()   → يخرج من front

مصفوفة دائرية (Circular Buffer):
[10][20][30][ ][ ][ ]
 front    rear
```

## التتبع بالإيد

**Queue بمصفوفة دائرية:**

```text
السعة = 5
front = 0، rear = 0، size = 0

enqueue(10): items[0]=10, rear=1, size=1
enqueue(20): items[1]=20, rear=2, size=2
dequeue():  قيمة 10, front=1, size=1
enqueue(30): items[2]=30, rear=3, size=2
```

المفتاح: `rear = (rear + 1) % capacity`. لما rear يوصل للسعة، بيرجع لصفر. ده بيمنع التزحزح.

**العمليات:**

| العملية | المعنى | التعقيد |
|---|---|---|
| enqueue(x) | أضف في الآخر | O(1) |
| dequeue() | اطلع من الأول | O(1) |
| peek() | بص على الأول | O(1) |
| isEmpty() | فاضي؟ | O(1) |

**Queue بقائمتين (Two Stacks):**

فيه سؤال مشهور: اعمل Queue باستخدام Stack. الحل: Stack للدخل، وStack للخرج.

```text
enqueue(x): push على in_stack
dequeue():
  لو out_stack فاضي:
    انقل كل اللي في in_stack لـ out_stack
  pop من out_stack
```

كل عنصر بينقل مرة واحدة، فالمتوسط O(1) amortized.

## المعنى العلمي

Queue هو هيكل FIFO (First In First Out). أساس:

1. **BFS**: المرور على Graph مستوى بمستوى.
2. **Task Scheduling**: نظام التشغيل بيوزّع وقت المعالج على العمليات.
3. **Buffers**: في الشبكات والملفات، البيانات بتقرا بالترتيب.
4. **Message Queues**: RabbitMQ وKafka بيعتمدوا على نفس الفكرة.
5. **Print Spooler**: نفس مثال الطابعة.

في بايثون، `collections.deque` هو الاختيار الصح: `append` للـ enqueue، و`popleft` للـ dequeue، والاتنين O(1).

`queue.Queue` موجودة كمان، بس هي **thread-safe**، وده بيخليها أبطأ لو مش محتاج الـ threads.

{{< warning title="غلطة شائعة: list.pop(0)" >}}
`list.pop(0)` **O(n)** لأن كل العناصر بتتزحزح. لو بتعمل Queue بـ list، الكود بيبقى O(n) لكل عملية، وده بيموت مع البيانات الكبيرة.

الأفضل: `collections.deque`، أو مصفوفة دائرية بإيدك.

كمان `list.insert(0, x)` نفس المشكلة.
{{< /warning >}}

## كود

```python
from collections import deque


def circular_queue(capacity):
    buffer = [None] * capacity
    front = 0
    size = 0

    def enqueue(value):
        nonlocal size
        if size == capacity:
            raise OverflowError("Queue مليان")
        buffer[(front + size) % capacity] = value
        size += 1

    def dequeue():
        nonlocal front, size
        if size == 0:
            raise IndexError("Queue فاضي")
        value = buffer[front]
        front = (front + 1) % capacity
        size -= 1
        return value

    return enqueue, dequeue


enq, deq = circular_queue(3)
for value in [1, 2, 3]:
    enq(value)
print(deq(), deq())
enq(4)
print(deq(), deq())


class QueueTwoStacks:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def enqueue(self, value):
        self.in_stack.append(value)

    def dequeue(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        if not self.out_stack:
            raise IndexError("Queue فاضي")
        return self.out_stack.pop()


q = QueueTwoStacks()
for value in [1, 2, 3]:
    q.enqueue(value)
print(q.dequeue(), q.dequeue())
q.enqueue(4)
print(q.dequeue(), q.dequeue())


dq = deque()
dq.append("أول")
dq.append("تاني")
dq.popleft()
dq.appendleft("قبل الأول")
print(list(dq))
```

`deque` بتدعم الإضافة والحذف من الطرفين في O(1). اسمها Double-Ended Queue.

## التعقيد

| العملية | list | deque | Circular Array |
|---|---|---|---|
| enqueue في الآخر | O(1) | O(1) | O(1) |
| dequeue من الأول | O(n) | O(1) | O(1) |
| peek | O(1) | O(1) | O(1) |

## تمارين

**سهل:** نفّذ Queue بمصفوفة دائرية بإيدك، وبتحقق من الحالة لما يمتلي.

**متوسط:** نفّذ Queue بقائمتين، وتأكد إن كل عنصر بينقل مرة واحدة.

**تحدي:** نفّذ Deque (إضافة وحذف من الطرفين) في O(1) من غير مكتبات.

## جرّب بنفسك

{{< game name="stack-queue" title="جرّب الـ Queue" >}}
اعمل push و pop وشوف العناصر بتطلع بنفس ترتيب دخولها. عكس الـ Stack بالظبط.
{{< /game >}}

## بنستخدمه فين في الشغل

- BFS في الـ Graph.
- نظام التشغيل: جدولة العمليات.
- Buffers في الشبكات.
- Message Queues في الأنظمة الموزعة.
- Rate Limiting (عداد الطلبات في آخر دقيقة).
- أي نظام بيحترم ترتيب الوصول.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `deque` أسرع من `list` في الحذف من الأول؟ لأن `deque` في بايثون مبنية من بلوكات منفصلة من الذاكرة، والحذف من الأول بيتم في بلوك واحد بس. المصفوفة بتتزحزح كل حاجة، لأن عناصرها متصلة في الذاكرة.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="1">
<p class="quiz__question">Queue شغال بأي قاعدة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="qu1" value="1"><span>أول واحد يدخل أول واحد يخرج</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="qu1" value="2"><span>آخر واحد يدخل أول واحد يخرج</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="qu1" value="3"><span>الأصغر أول</span></label>
</div>
<p class="quiz__explain">FIFO.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`list.pop(0)` تعقيده؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="qu2" value="1"><span>O(1)</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="qu2" value="2"><span>O(log n)</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="qu2" value="3"><span>O(n)</span></label>
</div>
<p class="quiz__explain">كل العناصر بتتزحزح.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">أنهي خوارزمية بتستخدم Queue بشكل أساسي؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="qu3" value="1"><span>DFS</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="qu3" value="2"><span>BFS</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="qu3" value="3"><span>Binary Search</span></label>
</div>
<p class="quiz__explain">BFS بيمشي مستوى بمستوى.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Queue بمصفوفة دائرية بتحل مشكلة إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="qu4" value="1"><span>التزحزح عند الحذف من الأول</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="qu4" value="2"><span>البحث البطيء</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="qu4" value="3"><span>الترتيب</span></label>
</div>
<p class="quiz__explain">المؤشرات بيلفوا على المصفوفة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">الفرق بين Queue وPriority Queue؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="qu5" value="1"><span>مفيش فرق</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="qu5" value="2"><span>Priority Queue أسرع دايماً</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="qu5" value="3"><span>Priority Queue بتطلع الأعلى أولوية، مش الأقدم</span></label>
</div>
<p class="quiz__explain">زي طوارئ المستشفى.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: مطعم" >}}
اكتب محاكاة لمطعم بيستقبل طلبات وبيخدمها بالترتيب.

**معايير النجاح:**
- Queue للطلبات، كل طلب فيه رقم ولون (نوع الطلب).
- كل ثانية، طلب جديد بيوصل، وطلب بيخلص.
- بيطبع حالة الطابور كل ثانية.
- بيعرض متوسط زمن الانتظار.
- مفيش طلب بيتخدم قبل اللي قبله.

**تحدي إضافي:** ضيف طابور ثاني للأولويات، وقارن متوسط الانتظار في العادي والأولوية.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إزاي تعمل Queue باستخدام Stack؟

**الإجابة:** بـ Stackين: واحد للدخل والتاني للخرج. لما تطلب dequeue، لو الخرج فاضي بتقلب كل اللي في الدخل. كل عنصر بيتنقل مرة واحدة، فالمتوسط O(1).

اللي بيفرّقك: إنك تذكر إن الوقت الكلي لـ n عملية هو O(n)، مش O(n²)، لأن كل عنصر بيتنقل مرة واحدة بس في حياته.
{{< /interview >}}

{{< summary >}}
- Queue = FIFO، كل العمليات O(1) بالطريقة الصح.
- `list.pop(0)` O(n)، استخدم `deque`.
- BFS وجدولة المهام بيعتمدوا عليه.
- Priority Queue هيكل مختلف.
{{< /summary >}}

{{< again >}}
تخيل صف عيش أو طابور بنك. اللي واقف الأول هو اللي بيتخدم الأول. لو دخل واحد جديد، بيقف في الآخر. لو حد خرج من الأول، كل الناس بتتحرك خطوة قدام. الـ Queue بتحفظ نفس القاعدة.
{{< /again >}}

{{< grandma >}}
زي ما تقف في طابور المخبز. مش مهم إنت مستعجل قد إيه، اللي قبلك بياخد الأول. الترتيب هو العدل.
{{< /grandma >}}
