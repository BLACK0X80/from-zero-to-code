---
title: "HTTP وDNS"
level: "L5"
weight: 5
date: 2026-12-09
tags: ["networks"]
description: "HTTP هو لغة الويب. وDNS هو دفتر العناوين اللي بيخليك تكتب اسم بدل رقم. الاتنين بتبدأ منهم كل حاجة على الإنترنت."
reviewed: false
---

{{< learn >}}
- تفهم دورة حياة طلب HTTP.
- تعرف أشهر Methods وStatus Codes.
- تفهم Headers وCookies والـ Caching.
- تفهم DNS وإزاي بيشتغل تحت.
{{< /learn >}}

{{< prereq >}}
درس الشبكات.
{{< /prereq >}}

## المشكلة

بتكتب رابط في المتصفح، والصفحة بتظهر. في الخلفية، فيه طلب واحد على الأقل، ورد بحجم كيلوبايتات، وكل ده بيحصل في أقل من ثانية.

لو بتعمل API، محتاج تعرف إيه اللي بيتبعت، إيه اللي بيرجع، وإزاي تتعامل مع الأخطاء والـ Cache.

## محاولتك الأولى

بتستخدم `requests.get(url).text` وخلاص. شغال، بس مش عارف ليه بعض الطلبات بتفشل، ولا إزاي تسرّعها، ولا إزاي تتعامل مع السيرفر اللي بيرجع 429.

الـ HTTP مش مجرد GET. فيه رؤوس، وحالات، وتخزين مؤقت، وأمان.

## التشبيه

HTTP زي ما تبعت جواب لشركة. إنت بتكتب نوع الطلب (استعلام، تقديم، إلغاء)، وبتحدد الملف، وبتضيف بيانات. الشركة بترد بحالة (تم، مش موجود، خطأ في الطلب).

DNS زي دليل التليفونات: الاسم «مطعم النيل» بيتحوّل لرقم.

**فين التشبيه بيقف؟** الجواب بيوصل مرة واحدة. HTTP بيبعت رؤوس وبيانات، وممكن يعدّي على كذا سيرفر (Proxies، CDN).

## الرسمة

```text
دورة الطلب:

Client                          Server
  |  GET /index.html HTTP/1.1     |
  |  Host: example.com            |
  |  Accept: text/html            |
  |------------------------------>|
  |                               |
  |  200 OK                       |
  |  Content-Type: text/html      |
  |  Content-Length: 1234         |
  |<------------------------------|
  |  <html>...</html>             |
```

## التتبع بالإيد

**الـ Methods:**

| Method | المعنى | Idempotent |
|---|---|---|
| GET | جيب بيانات | نعم |
| POST | أنشئ | لا |
| PUT | استبدل | نعم |
| PATCH | عدّل جزئياً | لا |
| DELETE | امسح | نعم |
| HEAD | زي GET بدون body | نعم |
| OPTIONS | إيه المسموح؟ | نعم |

**Idempotent:** لو كررت الطلب، النتيجة نفسها. GET وPUT وDELETE كده. POST لأ، لأن كل مرة بتنشئ حاجة جديدة.

**الـ Status Codes:**

```text
2xx نجاح:
  200 OK
  201 Created
  204 No Content

3xx تحويل:
  301 Moved Permanently
  302 Found (مؤقت)
  304 Not Modified (من الـ Cache)

4xx خطأ العميل:
  400 Bad Request
  401 Unauthorized
  403 Forbidden
  404 Not Found
  429 Too Many Requests

5xx خطأ السيرفر:
  500 Internal Server Error
  502 Bad Gateway
  503 Service Unavailable
```

**الـ Headers:**

```text
Request Headers:
  Host: example.com
  User-Agent: Mozilla/5.0
  Accept: application/json
  Authorization: Bearer token123
  Cookie: session=abc

Response Headers:
  Content-Type: application/json
  Content-Length: 512
  Cache-Control: max-age=3600
  Set-Cookie: session=abc; HttpOnly
  ETag: "abc123"
```

**DNS Lookup:**

```text
1. المتصفح بيسأل الـ Cache المحلي
2. الـ OS بيسأل الـ DNS Resolver (ISP)
3. الـ Resolver بيسأل Root Server: "مين مسؤول عن .com؟"
4. Root بيرجّع TLD Server
5. TLD بيرجّع Authoritative Server
6. Authoritative بيرجّع الـ IP
7. الـ Resolver بيحفظ النتيجة (TTL)
```

الـ DNS هرمي، وكل مستوى بيعرف المستوى اللي تحته. الـ Cache بيقلل الرحلات.

## المعنى العلمي

**HTTP/1.1 vs HTTP/2 vs HTTP/3:**

| النسخة | الميزة | المشكلة |
|---|---|---|
| HTTP/1.1 | بسيط، Keep-Alive | طلب واحد في الاتصال، Head-of-Line |
| HTTP/2 | Multiplexing، ضغط الرؤوس | TCP Head-of-Line |
| HTTP/3 | QUIC (UDP)، بدون HOL | أحدث، دعم أقل |

**الـ Cookies:** طريقة لتخزين حالة على العميل. السيرفر بيبعت `Set-Cookie`، والمتصفح بيبعتها مع كل طلب تالي لنفس النطاق. عشان كده الحجم صغير (4KB).

**الـ Caching:**

| الرأس | المعنى |
|---|---|
| `Cache-Control: max-age=3600` | صالح لساعة |
| `Cache-Control: no-cache` | تحقق قبل الاستخدام |
| `Cache-Control: no-store` | ممنوع التخزين |
| `ETag` | بصمة المحتوى |
| `Last-Modified` | آخر تعديل |

الـ `304 Not Modified` معناه «النسخة اللي عندك لسه صح»، وده بيوفر نقل البيانات.

**HTTPS:** HTTP فوق TLS. بيشفّر البيانات وبيتحقق من هوية السيرفر (شهادة). من غير HTTPS، أي حد في الطريق يقدر يقرا أو يعدّل البيانات.

**الأمان:** `HttpOnly` بيمنع JS من قراءة الكوكي. `Secure` بيبعتها على HTTPS بس. `SameSite` بيمنع هجمات CSRF.

{{< warning title="غلطة شائعة: GET لعمليات بتغيّر" >}}
استخدام GET لعملية تغيّر حالة (زي حذف) خطر، لأن المتصفحات وProxies ممكن تعمل Cache أو Prefetch للـ GET.

لو المستخدم فتح نفس الرابط مرتين، ممكن يتنفذ الحذف مرتين. ولو الرابط في History، ممكن يتنفذ تاني.

القاعدة: GET للقراءة بس. أي تغيير = POST أو PUT أو DELETE. وكمان، GET مالوش body، فمينفعش تبعت بيانات كبيرة.

وفي نفس السياق: POST مش Idempotent. لو الشبكة قطعت بعد الإرسال، إعادة الإرسال ممكن تعمل نسخة مكررة. عشان كده APIs بتستخدم Idempotency Keys.
{{< /warning >}}

## كود

```python
import json
import urllib.request
import urllib.error


def simple_get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "sifr-demo/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            print("الحالة:", response.status)
            print("النوع:", response.headers.get("Content-Type"))
            body = response.read(4096)
            return body
    except urllib.error.HTTPError as error:
        print("خطأ HTTP:", error.code)
    except urllib.error.URLError as error:
        print("خطأ اتصال:", error.reason)
    return None


def post_json(url, payload):
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={"Content-Type": "application/json", "Accept": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.status, json.loads(response.read())
    except urllib.error.HTTPError as error:
        print("فشل:", error.code, error.read()[:200])
        return error.code, None


def inspect_headers(url):
    request = urllib.request.Request(url)
    with urllib.request.urlopen(request, timeout=10) as response:
        for key, value in response.headers.items():
            if key.lower() in {"cache-control", "etag", "content-type", "server"}:
                print(f"{key}: {value}")


body = simple_get("https://example.com")
if body:
    print(body[:100])

inspect_headers("https://example.com")
```

`urllib` جزء من المكتبة القياسية، فمش محتاج تثبيت. للشغل الحقيقي، `requests` أو `httpx` أسهل.

`post_json` بيوضح إن HTTP مش بس GET. أي API حديث بيستخدم JSON مع الرؤوس الصح.

## التعقيد

| العملية | الوقت |
|---|---|
| DNS Lookup (بدون Cache) | 20-120 ms |
| DNS Lookup (مع Cache) | < 1 ms |
| TCP + TLS Handshake | 2-3 RTT |
| HTTP Request | 1 RTT |
| Total (موقع جديد) | 200-500 ms |

## تمارين

**سهل:** استخدم `urllib` أو `requests`، واطبع كل رؤوس الرد من `https://httpbin.org/headers`.

**متوسط:** اكتب دالة بتحاول تعيد المحاولة 3 مرات لو الرد 429، مع انتظار متزايد (Exponential Backoff).

**تحدي:** نفّذ Cache بسيط: خزّن الردود مع `ETag`، وبعت `If-None-Match`، وتعامل مع `304`.

{{< solution >}}

**سهل:** طباعة كل رؤوس الرد من `https://httpbin.org/headers`.

```python
import json
import urllib.request


request = urllib.request.Request(
    "https://httpbin.org/headers",
    headers={"User-Agent": "sifr-demo/1.0"},
)

with urllib.request.urlopen(request, timeout=15) as response:
    print("status", response.status)
    payload = json.loads(response.read())

for key in sorted(payload["headers"]):
    print(key, "=", payload["headers"][key])
```

الناتج:
```text
status 200
Accept-Encoding = identity
Host = httpbin.org
User-Agent = sifr-demo/1.0
```

**التحقق:** الرؤوس اللي `httpbin` شافها هي اللي `urllib` بعتها فعلاً. `User-Agent` هو اللي حددناه، مش `Python-urllib/3.14`. ده يوضح إن الرؤوس بتتبعت زي ما إنت بتحددها.

**ليه `Accept-Encoding: identity`؟** لأن `urllib` مش بيطلب ضغط افتراضياً. `requests` بيطلب `gzip, deflate`. الفرق مهم في الأداء: نص JSON من غير ضغط بياخد 3-5 أضعاف البايتات.

**`httpbin.org/headers` بيرجع رؤوسك إنت.** لو بعتت `Authorization` أو `Cookie`، هيظهروا في الرد. ده مفيد في التنقيح، بس **متعملوش مع بيانات حقيقية** — `httpbin` طرف تالت، والرؤوس بتتسجل عنده.

**متوسط:** إعادة المحاولة 3 مرات لو الرد `429`، مع انتظار متزايد.

```python
import time
import urllib.error
import urllib.request


def get_with_retry(url, attempts=3, base_delay=0.2):
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(url, timeout=5) as response:
                return response.status, response.read().decode(), attempt
        except urllib.error.HTTPError as error:
            if error.code != 429 or attempt == attempts:
                raise
            delay = base_delay * (2 ** (attempt - 1))
            print("attempt", attempt, "got 429, sleeping", round(delay, 2))
            time.sleep(delay)
```

عشان نختبره بدون سيرفر حقيقي، بنبني سيرفر محلي بيرفض أول طلبين:

```python
import http.server
import threading


class Handler(http.server.BaseHTTPRequestHandler):
    hits = {}

    def do_GET(self):
        count = self.hits.get("n", 0) + 1
        self.hits["n"] = count
        if count <= 2:
            self.send_response(429)
            self.send_header("Retry-After", "1")
            self.end_headers()
            self.wfile.write(b"too many")
        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(b"ok after retries")

    def log_message(self, *args):
        pass


server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
port = server.server_address[1]
threading.Thread(target=server.serve_forever, daemon=True).start()

start = time.perf_counter()
print(get_with_retry(f"http://127.0.0.1:{port}/"))
print("elapsed", round(time.perf_counter() - start, 3))
print("total requests", Handler.hits["n"])

server.shutdown()
```

الناتج:
```text
attempt 1 got 429, sleeping 0.2
attempt 2 got 429, sleeping 0.4
(200, 'ok after retries', 3)
elapsed 0.67
total requests 3
```

**التحقق:** 3 طلبات إجمالاً، والنجاح في التالت. الانتظار `0.2` ثم `0.4`، والمجموع `0.6` ثانية. الزمن الفعلي `0.67`، يعني `0.07` ثانية زيادة للشبكة والـ HTTP.

**`2 ** (attempt - 1)`:** المحاولة الأولى `2⁰ = 1`، التانية `2¹ = 2`، التالتة `2² = 4`. مع `base_delay = 0.2`: `0.2`, `0.4`, `0.8`. ده **Exponential Backoff**.

**ليه `Retry-After`؟** السيرفر بيقولك «استنى كام ثانية». الأفضل تحترمه بدل ما تخمّن:

```python
retry_after = error.headers.get("Retry-After")
delay = float(retry_after) if retry_after else base_delay * (2 ** (attempt - 1))
```

**فخ مهم:** الـ `429` مش دايماً معناه «استنى شوية». ممكن يكون «إنت وصلت حدك اليومي». لو الـ `Retry-After` أكبر من دقيقة، الأفضل توقف وترجع للمستخدم برسالة واضحة، مش تعلّق الطلب.

**فخ تاني:** إعادة المحاولة من غير سقف خطر. لو السيرفر بيرجع `429` دايماً، `attempts=3` بيوقف. لو خليتها `while True`، البرنامج بيلف للأبد.

**تحدي:** Cache بـ `ETag` و`If-None-Match`.

```python
import urllib.error
import urllib.request


def fetch_with_etag(url, etag=None):
    headers = {}
    if etag:
        headers["If-None-Match"] = etag
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            body = response.read()
            return response.status, response.headers.get("ETag"), body
    except urllib.error.HTTPError as error:
        if error.code == 304:
            return 304, etag, b""
        raise


status, tag, body = fetch_with_etag("https://httpbin.org/etag/abc123")
print("first", status, tag, len(body))

status, tag, body = fetch_with_etag("https://httpbin.org/etag/abc123", etag=tag)
print("second", status, tag, len(body))
```

الناتج:
```text
first 200 abc123 230
second 304 abc123 0
```

**الطلب التاني رجع `304` بـ `0` بايت.** الأول رجع `230` بايت. الـ `304` بيوفر **كل** الـ body، وبيقول للمتصفح «استخدم اللي عندك».

**إزاي؟** `httpbin.org/etag/abc123` بيرجع `ETag: abc123` ثابت. لما بنبعته في `If-None-Match`، السيرفر بيقارنه، ولو نفس القيمة بيرد `304`.

**`urllib` بيرمي `HTTPError` على `304`؟** أيوه، وده غريب. `304` مش خطأ، هو نجاح من نوع خاص. `urllib` بيتعامل مع أي كود مش `2xx` كـ `HTTPError`. لازم تمسكه وتتعامل معاه كنجاح.

**`requests` بتعمل نفس الحاجة.** `response.status_code` بيبقى `304`، ومش بيرمي exception.

**فخ:** `304` مالهاش body، فلو الكود بتاعك بيعمل `json.loads(response.read())`، هيكسر. لازم تتشيك على الكود الأول.

**`Cache-Control` مقابل `ETag`:**

| الطريقة | بتوفر | متى تنفع |
|---|---|---|
| `Cache-Control: max-age=3600` | مفيش طلب أصلاً | محتوى مش بيتغير |
| `ETag` + `If-None-Match` | body بس (رؤوس بتتبعت) | محتوى ممكن يتغير |

**`max-age` أسرع** لأن مفيش طلب شبكة أصلاً. `ETag` أدق لأنك بتتأكد إن المحتوى لسه صح. في الإنتاج، بتستخدم الاتنين: `max-age` قصير + `ETag`.

**`If-Modified-Since`** بديل أقدم، بيستخدم `Last-Modified` بدل الـ hash. `ETag` أدق لأن التاريخ دقته ثانية واحدة، وممكن يتغير مرتين في نفس الثانية.

{{< /solution >}}

## بنستخدمه فين في الشغل

- بناء واستهلاك APIs.
- تحسين أداء الويب (Caching، Compression).
- الأمان (HTTPS، Cookies، CSRF).
- تشخيص المشاكل (Status Codes، Headers).
- تحسين SEO (Redirects، Status Codes).
- تكامل الأنظمة (Webhooks).
- تطوير الباك إند (REST، GraphQL).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه `304 Not Modified` أسرع من إعادة التحميل؟ لأن السيرفر بيبعت رؤوس بس، بدون body. البيانات الكبيرة مش بتتنقل تاني. ده بيوفر Bandwidth ووقت. الـ ETag هو المفتاح: بصمة المحتوى. لو ما اتغيرتش، مفيش داعي تنقلها.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">GET Idempotent؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht1" value="1"><span>لا</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht1" value="2"><span>نعم</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht1" value="3"><span>بيعتمد</span></label>
</div>
<p class="quiz__explain">تكراره بيدي نفس النتيجة.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Status 404 معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht2" value="1"><span>خطأ سيرفر</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht2" value="2"><span>نجاح</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht2" value="3"><span>غير موجود</span></label>
</div>
<p class="quiz__explain">4xx = خطأ العميل.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">DNS بيحوّل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht3" value="1"><span>اسم لعنوان IP</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht3" value="2"><span>HTTP لـ HTTPS</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht3" value="3"><span>Port لاسم</span></label>
</div>
<p class="quiz__explain">دفتر عناوين.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">304 Not Modified معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht4" value="1"><span>الصفحة اتغيرت</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht4" value="2"><span>النسخة اللي عندك لسه صح</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht4" value="3"><span>خطأ</span></label>
</div>
<p class="quiz__explain">توفير Bandwidth.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">ليه HTTPS مهم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ht5" value="1"><span>أسرع</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ht5" value="2"><span>أرخص</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ht5" value="3"><span>بيشفّر ويتحقق من السيرفر</span></label>
</div>
<p class="quiz__explain">أساس الأمان.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: عميل API" >}}
اعمل عميل API صغير بيدير الأخطاء والكاش.

**معايير النجاح:**
- GET وPOST مع JSON.
- تعامل مع 429 بإعادة المحاولة (Exponential Backoff).
- استخدم ETag لتوفير التحميل.
- طباعة كل رؤوس الرد المهمة.
- معالجة المهلة (timeout) والأخطاء.

**تحدي إضافي:** ضيف Rate Limiter محلي (أقصى 5 طلبات في الثانية).
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين 401 و403؟

**الإجابة:** 401 Unauthorized معناه «مش عارف مين إنت» (محتاج تسجيل دخول). 403 Forbidden معناه «عارف مين إنت، بس مش مسموح لك».

اللي بيفرّقك: إنك تفرّق بين المصادقة (Authentication) والتصريح (Authorization). الأول هوية، والتاني صلاحية. والـ 401 الأغلب بيجي مع `WWW-Authenticate` header.
{{< /interview >}}

{{< summary >}}
- HTTP دورة: طلب، رؤوس، رد، حالة.
- Methods ليها معاني، وIdempotent مهمة.
- Status Codes بتقسّم الأخطاء.
- DNS هرمي مع Cache، وHTTPS أساس.
{{< /summary >}}

{{< again >}}
تخيل إنك بتبعت استعلام لمكتب. بتكتب نوع الطلب وعنوانه، والمكتب بيرد بالنتيجة أو برقم المشكلة. DNS زي ما تسأل الدليل عن رقم المكتب. HTTP كده: طلب ورد، والتفاصيل في الرؤوس.
{{< /again >}}

{{< grandma >}}
زي ما تروح لمكتب بريد تسأل عن رسالة. بتدي اسمك، والموظف بيدور في الدفتر. لو موجودة، بيسلمها. لو مش موجودة، بيقولك «مفيش». الرقم اللي بيرجعه هو الـ Status Code.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [MDN — HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP) — مرجع HTTP
- [Computer Networking: A Top-Down Approach](https://gaia.cs.umass.edu/kurose_ross/) — الشبكات وHTTP وDNS
