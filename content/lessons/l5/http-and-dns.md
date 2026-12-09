---
title: "HTTP وDNS"
level: "L5"
weight: 5
date: 2026-06-12
tags: ["networks"]
description: "HTTP هو لغة الويب. وDNS هو دفتر العناوين اللي بيخليك تكتب اسم بدل رقم. الاتنين بتبدأ منهم كل حاجة على الإنترنت."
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
