---
title: "الشبكات"
level: "L5"
weight: 4
date: 2026-12-09
tags: ["networks"]
description: "الشبكات طبقات فوق بعض. كل طبقة ليها شغل محدد، وكل حاجة بتتحول من فكرة لبتات على السلك. الفكرة دي هي أساس Internet."
reviewed: false
---

{{< learn >}}
- تفهم نموذج الطبقات (OSI وTCP/IP).
- تعرف دور IP وTCP وUDP.
- تفهم عناوين IP والـ Ports.
- تفرّق بين TCP وUDP وإمتى تستخدم كل واحد.
{{< /learn >}}

{{< prereq >}}
درس نظام التشغيل.
{{< /prereq >}}

## المشكلة

بتفتح صفحة ويب على جهازك في مصر، والسيرفر في أمريكا. البيانات بتوصل في أقل من ثانية، سليمة، ومن غير ما تعرف أي حاجة عن الكابلات والأقمار الصناعية في النص.

إزاي ده بيحصل؟ ومين بيضمن إن البيانات توصل كاملة وبالترتيب؟

## محاولتك الأولى

بتفتكر إن الجهازين بيتكلموا مباشرة. لكن في الحقيقة، بينهم 15+ جهاز (راوترات، سويتشات، سيرفرات)، وكل واحد بياخد البيانات ويمررها.

ولا واحد منهم بيفهم البيانات كلها. كل واحد بيفهم طبقة معينة بس.

## التشبيه

تخيل إنك بتبعت خطاب. إنت بتبدأ بالرسالة (التطبيق). بعدها بتحطها في ظرف (TCP). بعدها بتكتب العنوان (IP). بعدها البريد بياخدها ويوزّعها.

كل مرحلة ليها شكل مختلف. والخطاب ممكن يعدّي على مكاتب بريد كتير، وكل مكتب بيقرا العنوان بس (مش الرسالة).

**فين التشبيه بيقف؟** البريد بطيء وواحد. الشبكة بتقسّم البيانات لباكتات صغيرة، وكل باكت ممكن ياخد طريق مختلف.

## الرسمة

```text
نموذج TCP/IP:

+-----------------------------------+
|  Application (HTTP، DNS، SMTP)    |  ← إنت بتكتب هنا
+-----------------------------------+
|  Transport (TCP، UDP)             |  ← المنافذ والتوصيل
+-----------------------------------+
|  Internet (IP)                    |  ← العناوين والتوجيه
+-----------------------------------+
|  Link (Ethernet، WiFi)            |  ← السلك والهواء
+-----------------------------------+

إرسال:
"GET /" → TCP يضيف رأس → IP يضيف عنوان → Ethernet يضيف MAC → بتات

الراوتر بيتعامل مع IP بس.
السويتش بيتعامل مع Ethernet بس.
```

## التتبع بالإيد

**إيه اللي بيحصل لما تفتح موقع؟**

```text
1. تكتب اسم الموقع في المتصفح.
2. DNS بيحوّل الاسم لعنوان IP.
3. المتصفح بيفتح TCP connection مع السيرفر (3-way handshake).
4. المتصفح بيبعت HTTP request.
5. السيرفر بيرد بـ HTTP response.
6. المتصفح بيرسم الصفحة.
7. الـ TCP connection بيتقفل.
```

**TCP Three-way Handshake:**

```text
Client → Server: SYN
Server → Client: SYN-ACK
Client → Server: ACK

دلوقتي الاتصال جاهز.
كل باكت ليه رقم تسلسلي (Sequence Number)، وكل رد فيه تأكيد (ACK).
لو باكت ضاع، بيتبعت تاني.
```

**TCP vs UDP:**

| الخاصية | TCP | UDP |
|---|---|---|
| الاتصال | بيفتح اتصال | بدون اتصال |
| الترتيب | مضمون | مش مضمون |
| التوصيل | مضمون (retransmit) | مش مضمون |
| السرعة | أبطأ (rendezvous) | أسرع |
| الاستخدام | HTTP، Email، FTP | DNS، Streaming، Games |

**عناوين IP:**

```text
IPv4: 192.168.1.1  (32 بت، 4.3 مليار عنوان)
IPv6: 2001:db8::1  (128 بت، عدد فلكي)

Port: رقم من 0 لـ 65535
  80 = HTTP
  443 = HTTPS
  22 = SSH
  53 = DNS

العنوان + المنفذ = اتصال فريد
192.168.1.1:443
```

**الـ NAT:** معظم الأجهزة في الشبكة المحلية بتشترك في IP واحد خارجي. الـ NAT بيحوّل الاتصالات، فكل جهاز ليه عنوان داخلي، والخارجي واحد.

## المعنى العلمي

**نموذج الطبقات** بيفصل المشاكل. كل طبقة بتقدم خدمة لللي فوقها، وبتستخدم اللي تحتها. الطبقات دي مستقلة: تقدر تغيّر WiFi بدون ما تغيّر HTTP.

**الطبقات الفعلية (TCP/IP):**

| الطبقة | المسؤولية | أمثلة |
|---|---|---|
| Application | معنى البيانات | HTTP، DNS، SMTP |
| Transport | التوصيل والمنافذ | TCP، UDP، QUIC |
| Internet | العناوين والتوجيه | IP، ICMP |
| Link | النقل الفيزيائي | Ethernet، WiFi |

**الـ Routing:** الراوترات بتبني جداول بتقول «العنوان ده يروح فين». الـ BGP هو البروتوكول اللي بيربط الشبكات الكبيرة (Autonomous Systems).

**الـ DNS:** دفتر عناوين الإنترنت. بيحوّل الأسماء لعناوين IP. هرمي: Root → TLD → Authoritative. لو DNS وقع، الإنترنت كله بيقف.

**الـ Latency:** مش بس عن السرعة، عن الوقت اللي الباكت بياخده ذهاب وعودة (RTT). عبر القارات، 100-300 مللي ثانية. عشان كده عدد الـ Round Trips هو اللي بيهم في تصميم البروتوكولات.

{{< warning title="غلطة شائعة: TCP دايماً أأمن وأفضل" >}}
TCP مضمون، لكن ده مش معناه إنه أفضل دايماً.

في البث المباشر (Video Streaming)، UDP أسرع لأن الباكت الضايع مش مشكلة (تقدر تكمل بالصورة اللي بعدها). لو استخدمت TCP، البث هيقف يستنى إعادة الإرسال، والتجربة هتبقى سيئة.

وفي الألعاب، UDP أنسب لأن اللاعب بيفضّل يلعب بسرعة مع شوية أخطاء، عن إنه يستنى.

في HTTP/3 (على QUIC)، البروتوكول بيستخدم UDP فوق TCP، وبيكسر مشاكل الـ Head-of-Line Blocking.
{{< /warning >}}

## كود

```python
import socket


def resolve_host():
    try:
        host = "example.com"
        addresses = socket.getaddrinfo(host, None)
        print("عناوين", host)
        for family, _, _, _, address in addresses[:4]:
            print(" ", family.name, address[0])
    except socket.gaierror as error:
        print("خطأ في DNS:", error)


def connect_http():
    with socket.create_connection(("example.com", 80), timeout=5) as connection:
        request = "GET / HTTP/1.1\r\nHost: example.com\r\nConnection: close\r\n\r\n"
        connection.sendall(request.encode("ascii"))
        chunks = []
        while True:
            chunk = connection.recv(4096)
            if not chunk:
                break
            chunks.append(chunk)
        response = b"".join(chunks)
        print("عدد البايتات:", len(response))
        print(response.decode("utf-8", errors="replace").split("\r\n")[0])


def local_ports():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1", 0))
        print("المنفذ المختار:", server.getsockname()[1])


resolve_host()
connect_http()
local_ports()
```

`getaddrinfo` هي نفسها اللي المتصفح بيستخدمها عشان يحوّل الاسم لعنوان. المخرجات ممكن تكون IPv4 أو IPv6 أو الاتنين.

`connect_http` بيعمل TCP connection يدوي، وببيبعت HTTP request بسيط. ده يوضح إن HTTP مش سحر، هو نص فوق TCP.

## التعقيد

| العملية | الوقت التقريبي |
|---|---|
| DNS Lookup | 10-100 ms (لو مش في Cache) |
| TCP Handshake | 1 RTT |
| TLS Handshake | 2 RTT (TLS 1.2)، 1 RTT (TLS 1.3) |
| HTTP Request | 1+ RTT |
| Ping محلي | < 1 ms |
| Ping عبر القارات | 100-300 ms |

## تمارين

**سهل:** استخدم `ping` على `8.8.8.8`، وقارن الوقت على جهازك.

**متوسط:** اكتب server وclient بسيط بـ Socket، وخلّيهم يتبادلوا رسالة.

**تحدي:** قيس الفرق في الوقت بين 10 طلبات HTTP متتالية، و10 بالتوازي. اشرح الفرق.

{{< solution >}}

**سهل:** قياس زمن الوصول (Latency) لـ `8.8.8.8` من غير `ping`.

```python
import socket
import statistics
import time


def ping_once(host, port, timeout=5):
    start = time.perf_counter()
    with socket.create_connection((host, port), timeout=timeout):
        pass
    return (time.perf_counter() - start) * 1000


for host, port in [("8.8.8.8", 53), ("1.1.1.1", 53)]:
    values = [ping_once(host, port) for _ in range(5)]
    print(host, [round(value, 1) for value in values])
    print("  min", round(min(values), 1), "median", round(statistics.median(values), 1))
```

الناتج:
```text
8.8.8.8 [76.4, 184.1, 126.1, 141.1, 146.7]
  min 76.4 median 141.1
1.1.1.1 [137.7, 164.9, 137.9, 139.3, 126.4]
  min 126.4 median 137.9
```

**أول رقم على `8.8.8.8` كان `76.4`، وباقي الأرقام بين `126` و`184`.** الفرق مش عشوائي: الاتصال الأول لسه بيعمل `DNS` و`TCP handshake` كامل، وبعدها المسار بقى دافئ في الـ OS والراوتر.

**ليه `min` و`median` مش المتوسط؟** المتوسط بيتأثر برقم واحد شاذ (زي `184.1`). `min` أقرب للحقيقة الفيزيائية، و`median` بيوصف الحالة الغالبة. لما حد يقولك «الـ ping عندي 20ms»، اسأله: `min` ولا متوسط؟

**`socket.create_connection` بيقيس الـ TCP handshake مش الـ ICMP.** `ping` بيستخدم ICMP، و`create_connection` بيفتح اتصال TCP فعلي على البورت. ده أقرب للي تطبيقك بيعمله، لأن التطبيق مش بيبعت ICMP، بيبعت TCP.

**`port 53`** على `8.8.8.8` هو DNS. لو الـ firewall قافل البورت، الاتصال بيفشل حتى لو الـ ICMP شغال. ده يشرح ليه `ping` ممكن يشتغل والتطبيق لأ.

**متوسط:** Server و Client بـ Socket.

```python
import socket
import threading
import time


def server(port_holder):
    listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listener.bind(("127.0.0.1", 0))
    listener.listen(1)
    port_holder.append(listener.getsockname()[1])

    connection, address = listener.accept()
    data = connection.recv(1024)
    connection.sendall("رد: ".encode("utf-8") + data)
    connection.close()
    listener.close()


holder = []
thread = threading.Thread(target=server, args=(holder,))
thread.start()

time.sleep(0.2)
client = socket.create_connection(("127.0.0.1", holder[0]))
client.sendall("مرحبا من العميل".encode("utf-8"))
print(client.recv(1024).decode("utf-8"))
client.close()
thread.join()
print("port", holder[0])
```

الناتج:
```text
رد: مرحبا من العميل
port 50629
```

**`bind(("127.0.0.1", 0))`:** البورت `0` معناه «اختار بورت فاضي». `getsockname()[1]` بيرجّع البورت الحقيقي اللي اتختار. كده الكود بيشتغل حتى لو البورت مشغول، ومفيش تعارض لو شغّلت نسختين.

**`listen(1)`:** عدد الاتصالات اللي ممكن تستنى في الطابور. هنا `1` كفاية لأن فيه عميل واحد. في سيرفر حقيقي، `listen(128)` أو أكتر.

**`recv(1024)` مش بترجع الرسالة كلها بالضرورة.** بترجع **ما هو متاح** لحد 1024 بايت. لو الرسالة أكبر، محتاج تلف:

```python
def receive_all(connection, expected):
    chunks = []
    received = 0
    while received < expected:
        chunk = connection.recv(expected - received)
        if not chunk:
            break
        chunks.append(chunk)
        received += len(chunk)
    return b"".join(chunks)
```

**في المثال ده الرسالة صغيرة** (أقل من 1024 بايت، وأقل من `MTU`)، فوصلت مرة واحدة. لو كانت 5 كيلو، `recv` كانت رجّعت أول جزء بس، والباقي كان هيتقري في نداء تاني.

**`sendall` مقابل `send`:** `send` بترجع عدد البايتات اللي اتبعتت فعلاً، وممكن تكون أقل من المطلوب. `sendall` بتلف لحد ما تبعت الكل. في الكود العملي، استخدم `sendall` دايماً.

**`SO_REUSEADDR`:** بتسمح بإعادة استخدام البورت فوراً بعد إغلاق السيرفر. من غيرها، لو أعدت تشغيل السيرفر بسرعة، بتاخد `Address already in use` لمدة دقيقة أو دقيقتين (حالة `TIME_WAIT`).

**نص عربي في Socket:** `encode("utf-8")` بتحوّل النص لبايتات، و`decode("utf-8")` بترجّعه. من غير التحديد ده، بايثون بيستخدم ترميز النظام، وساعات بيطلع رموز غلط. `UTF-8` هي الترميز القياسي للشبكة.

**تحدي:** 10 طلبات متتالية مقابل 10 بالتوازي.

```python
import threading
import time
import urllib.request


def fetch(url):
    with urllib.request.urlopen(url, timeout=20) as response:
        return response.status, len(response.read())


def sequential(urls):
    start = time.perf_counter()
    results = [fetch(url) for url in urls]
    return time.perf_counter() - start, results


def parallel(urls):
    results = [None] * len(urls)

    def worker(index, url):
        results[index] = fetch(url)

    threads = [threading.Thread(target=worker, args=(index, url)) for index, url in enumerate(urls)]
    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return time.perf_counter() - start, results


urls = ["https://example.com"] * 10
for round_index in range(3):
    sequential_time, sequential_results = sequential(urls)
    parallel_time, parallel_results = parallel(urls)
    print(
        "round",
        round_index + 1,
        "seq",
        round(sequential_time, 2),
        "par",
        round(parallel_time, 2),
        "x",
        round(sequential_time / parallel_time, 2),
        sequential_results == parallel_results,
    )
```

الناتج:
```text
round 1 seq 5.25 par 1.61 x 3.26 True
round 2 seq 4.63 par 1.7 x 2.73 True
round 3 seq 5.84 par 1.59 x 3.68 True
```

**التسريع بين `2.73×` و`3.68×`، مش `10×`.** ده أهم جزء في التمرين.

**ليه مش 10×؟** لسببين:

1. **`example.com` صغير جداً.** كل طلب بيرجع صفحة HTML صغيرة، فالوقت الغالب هو الشبكة (`RTT`)، مش المعالجة.
2. **`DNS` والـ `TLS` والـ `TCP` بتتعمل لكل طلب.** 10 اتصالات جديدة = 10 مرات `handshake`. الـ 10 طلبات المتوازية بتعمل 10 `handshakes` في نفس الوقت، بس كل واحد فيهم لسه محتاج 2-3 `RTT`.

**لو حطينا `Connection: keep-alive`** وطلبنا من نفس الاتصال، الرقم هيبقى أحسن بكتير، لأن الـ `handshake` بيتعمل مرة واحدة. ده بالظبط اللي `HTTP/2` بيعمله: اتصال واحد، طلبات متعددة، متوازية.

**ليه `1.61` ثانية لـ 10 طلبات متوازية؟** لو كل طلب `0.5` ثانية، و10 بالتوازي، المفروض `0.5`. الرقم `1.61` معناه إن مش كلهم اشتغلوا في نفس اللحظة. الأسباب:

- `threading` في بايثون محدود بالـ `GIL`، بس ده مش المشكلة هنا لأن `urllib` بيسيب الـ `GIL` وقت الشبكة.
- الـ `TCP` نفسه بيعمل `congestion control`، ومش بيبعت كله مرة واحدة.
- الـ `DNS` لكل `thread` ممكن يتزاحم على نفس الـ resolver.

**التحقق:** `sequential_results == parallel_results` بترجع `True` في التلاتة. نفس النتايج بالظبط، الفرق في الوقت بس.

**الدرس العملي:** التوازي في الشبكة بيساعد، بس الحد الحقيقي هو عدد `RTT` اللي محتاجها. لو كل طلب محتاج 3 رحلات، 10 طلبات متوازية محتاجة 3 رحلات، مش 30. ده اللي بيخلي `HTTP/2` و`HTTP/3` أسرع من `HTTP/1.1` بفارق كبير في الصفحات اللي فيها موارد كتير.

**ملاحظة:** `example.com` طرف تالت. لو بتقيس بشكل متكرر، استخدم سيرفرك. القياس المتكرر على طرف تالت ممكن يتفسر كـ `abuse`.

{{< /solution >}}

## بنستخدمه فين في الشغل

- تشخيص بطء التطبيقات (Network Latency).
- تصميم APIs (مواقع، أحجام).
- اختيار بروتوكولات (WebSocket، gRPC).
- تحسين التحميل (CDN، Compression).
- إعداد السيرفرات (Ports، Firewalls).
- مراقبة النظام (الـ metrics).
- الألعاب والبث.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه HTTPS بقى أسرع من HTTP رغم إنه ليه حاجة زيادة؟ لأن HTTP/2 وHTTP/3 بيجمعوا طلبات كتير في اتصال واحد، وبيضغطوا الرؤوس. الـ Encryption كلفة، لكن التحسينات غطّتها. الدرس: أداء الشبكة مش بس عن البروتوكول الفردي، عن عدد الرحلات (RTTs).
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">TCP بيضمن إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nw1" value="1"><span>السرعة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nw1" value="2"><span>التوصيل والترتيب</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nw1" value="3"><span>التشفير</span></label>
</div>
<p class="quiz__explain">بيرسل تاني الضايع.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">DNS بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nw2" value="1"><span>بيحوّل الاسم لعنوان IP</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nw2" value="2"><span>بيشفّر البيانات</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nw2" value="3"><span>بيرتّب الباكتات</span></label>
</div>
<p class="quiz__explain">دفتر عناوين الإنترنت.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">UDP أنسب إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nw3" value="1"><span>تحميل ملفات</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nw3" value="2"><span>البريد الإلكتروني</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nw3" value="3"><span>البث والألعاب</span></label>
</div>
<p class="quiz__explain">السرعة أهم من الكمال.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Port 443 بيستخدم لإيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nw4" value="1"><span>HTTP عادي</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nw4" value="2"><span>HTTPS</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nw4" value="3"><span>SSH</span></label>
</div>
<p class="quiz__explain">HTTP المشفر.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">الراوتر بيتعامل مع أنهي طبقة؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="nw5" value="1"><span>IP</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="nw5" value="2"><span>HTTP</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="nw5" value="3"><span>Ethernet</span></label>
</div>
<p class="quiz__explain">العناوين والتوجيه.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: أدوات الشبكة" >}}
اعمل برنامج بيشتغل كأداة شبكة صغيرة.

**معايير النجاح:**
- يحوّل اسم لعنوان IP.
- يفتح TCP connection، ويبعت طلب HTTP، ويطبع الرد.
- يقيس RTT لـ 5 مواقع، ويطبع المتوسط.
- يشرح كل خطوة في الـ Output.

**تحدي إضافي:** اعمل HTTP server بسيط بـ socket، واختبره من المتصفح.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين TCP وUDP؟

**الإجابة:** TCP بيضمن التوصيل والترتيب، بيفتح اتصال، وبيعيد إرسال الضايع، لكنه أبطأ. UDP بيبعت من غير اتصال، أسرع، لكن ممكن يضيع باكتات أو توصل بترتيب غلط.

اللي بيفرّقك: إنك تختار حسب الحالة: HTTP وEmail محتاجين TCP، والبث والألعاب والـ DNS محتاجين UDP. والـ HTTP/3 بيستخدم UDP فوق QUIC عشان يحل مشاكل TCP في الشبكات الضعيفة.
{{< /interview >}}

{{< summary >}}
- الشبكة طبقات: Application، Transport، Internet، Link.
- TCP مضمون ومرتّب، UDP سريع.
- DNS بيحوّل الأسماء لعناوين.
- Latency بيحدد الأداء، مش الـ Bandwidth بس.
{{< /summary >}}

{{< again >}}
تخيل إنك بتبعت رسالة لصاحبك. لو كتبت العنوان، البريد بيوصلها لحد الباب. في الطريق، مكاتب البريد بتقرا العنوان بس، مش الرسالة. الشبكة كده: كل جهاز بيفهم بس الطبقة بتاعته، والرسالة بتوصل في الآخر.
{{< /again >}}

{{< grandma >}}
زي ما تبعت طرد. إنت بتحط الحاجة في كرتونة، والبريد بيحطها في عربية، والعربية بتسافر. كل واحد ليه شغل. لو الكرتونة اتقطعت في الطريق، البريد بيجبها تاني. UDP زي ما ترسل فلوس مع حد، مش مضمون يوصل، بس أسرع.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Computer Networking: A Top-Down Approach](https://gaia.cs.umass.edu/kurose_ross/) — الشبكات وHTTP وDNS
- [MDN — HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) — مرجع HTTP
