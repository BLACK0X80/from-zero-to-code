# من الصفر للكود

مدونة تعليمية عربية لطلبة علوم CS بتاخدك من أول سطر كود لحد ما تدخل انترفيو وإنت فاهم إيه اللي بيحصل تحت.

- ٧ مستويات، ٩٩ درس.
- كل درس بنفس البنية: مشكلة، تشبيه، رسمة، تتبع بالإيد، كود، تعقيد، تمارين، كويز، مشروع، انترفيو.
- ١٢ لعبة تفاعلية للهياكل والخوارزميات.
- كل حاجة شغالة من ٣٦٠px، بكيبورد كامل، وتباين WCAG AA.

## المتطلبات

| الأداة | النسخة | ملاحظة |
|---|---|---|
| Hugo Extended | 0.146+ | لازم Extended عشان SCSS/Pipes |
| Git | أي نسخة حديثة | القالب submodule |
| Python | 3.10+ | لأدوات التحقق بس |

تسطيب Hugo على ويندوز:

```powershell
winget install Hugo.Hugo.Extended
```

## التشغيل المحلي

```powershell
# 1. استنساخ مع القالب
git clone --recurse-submodules https://github.com/black0x80/from-zero-to-code.git
cd from-zero-to-code

# 2. لو نسيت --recurse-submodules
git submodule update --init --recursive

# 3. تشغيل السيرفر
hugo server --baseURL http://localhost:1313/from-zero-to-code/ --disableFastRender
```

الموقع على `http://localhost:1313/from-zero-to-code/`. لازم المسار الفرعي في كل رابط، لأن `baseURL` مش على الجذر.

بناء الإنتاج:

```powershell
hugo --minify
```

المخرجات في `public/`.

## هيكل المشروع

```text
content/
  lessons/
    l0/ ... l6/        دروس المستويات (99 ملف + _index.md لكل مستوى)
  about/               صفحة عن السلسلة
  dashboard/           لوحة التقدم
  games/               صفحة الألعاب
  map/                 خريطة التعلم
  glossary/            القاموس
  student-projects/    مشاريع الطلبة
  ecpc/                طريق ECPC
  level-test/          اختبار المستوى
data/
  levels.yaml          مصدر الحقيقة للمستويات والدروس
  glossary.yaml        44 مصطلح
  projects.yaml        30 مشروع
  ecpc.yaml            6 مراحل
  level-test.yaml      10 أسئلة
layouts/
  _partials/           مكونات مشتركة (bit، logo، game-block، إلخ)
  _shortcodes/         بلوكات الدروس (learn، quiz، warning، إلخ)
  lessons/             صفحات الدروس
assets/
  css/site.css         نظام التصميم الكامل
  js/main.js           ثيم الصفحة والمنيو وأزرار النسخ والرجوع لفوق
  js/site.js           سكربتات الواجهة (كويز، تمارين، playground، إلخ)
  js/progress.js       تقدم الطالب (localStorage)
  js/games.js          سجل الألعاب
  js/game-kit.js       أدوات مشتركة للألعاب
  js/games/*.js        12 لعبة، كل واحدة ملف مستقل
  images/logo.svg      لوجو السلسلة
static/
  fonts/               5 خطوط woff2 + رخص OFL
  favicon.svg
i18n/ar.yaml           ~330 مفتاح واجهة
docs/
  perf.md              كل قياسات الأداء بالأمر والجهاز والتاريخ
  progress.md          جدول تقدم التنفيذ وتقارير الميزات
  decisions.md         قرارات التنفيذ وأسبابها
  review-needed.md     قايمة المراجعة البشرية
tools/
  check_lessons.py        تحقق من بنية الدروس
  check_manifest.py       تطابق levels.yaml مع ملفات المحتوى
  check_code_comments.py  منع أي تعليق جوه بلوكات الكود التعليمي
  check_chars.py          منع الإيموجي والحروف الفارسية
  check_links.py          كشف أي رابط داخلي مكسور بعد البناء
  audit.py                الفحص الشامل (نصي + مبني + ميزانية الأداء)
  audit_exceptions.json   استثناءات الفحص بسبب مكتوب
  serve_public.py         سيرفر محلي لـ public/ تحت /from-zero-to-code/
  measure_assets.py       قياس gzip لكل صفحة مقابل ميزانية الأداء
  loaf_probe.py           قياس long-animation-frame في Chromium
  make_og_image.py        توليد صورة المشاركة 1200x630
  fetch_font_licenses.py  تنزيل رخص الخطوط
```

ملفات `layouts/_partials/` المحلية بتغلب نسختها في `themes/pixel-blog-hugo/`، فالتعديل بيحصل في `layouts/` و`assets/` من غير لمس `themes/`. مثلًا `layouts/_partials/scripts.html` و`assets/js/main.js` بيحلوا محل سكربت القالب.

## إضافة درس جديد

١. ضيف الدرس في `data/levels.yaml` تحت المستوى المناسب:

```yaml
- slug: "my-lesson"
  title: "عنوان الدرس"
  minutes: 35
  tags: ["algorithms"]
```

٢. اعمل الملف `content/lessons/lX/my-lesson.md` بنفس البنية:

````markdown
---
title: "عنوان الدرس"
level: "L4"
weight: 24
date: 2026-06-01
tags: ["algorithms"]
description: "سطر واحد يقول الدرس بيعلم إيه."
reviewed: false
---

{{< learn >}}
- نقطة أولى.
- نقطة تانية.
{{< /learn >}}

{{< prereq >}}
اسم الدرس السابق.
{{< /prereq >}}

## المشكلة
## محاولتك الأولى
## التشبيه
## الرسمة
## التتبع بالإيد
## المعنى العلمي

{{< warning title="غلطة شائعة: ..." >}}
النص.
{{< /warning >}}

## كود
## التعقيد
## تمارين
## بنستخدمه فين في الشغل

{{< bit state="thinking" >}}
سؤال يفرّقك.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
... 5 أسئلة، كل سؤال 3 خيارات، اسم راديو مختلف لكل سؤال ...
{{< /quiz >}}

{{< project title="مشروع صغير: ..." >}}
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
{{< /interview >}}

{{< summary >}}
{{< /summary >}}

{{< again >}}
{{< /again >}}

{{< grandma >}}
{{< /grandma >}}
````

٣. شغّل التحقق:

```powershell
$env:PYTHONIOENCODING="utf-8"
python tools\check_lessons.py
python tools\check_manifest.py
python tools\check_code_comments.py
python tools\check_chars.py
python tools\check_links.py
```

`check_links.py` بيتشغّل بعد `hugo`، لأنه بيقرا `public/`.

## قواعد المحتوى

- كل النصوص بالعامية المصرية. المصطلح بالإنجليزي مع شرحه أول مرة.
- ممنوع أي إيموجي في الكود أو الواجهة أو الدروس.
- ممنوع أي تعليقات في HTML/CSS/JS/الإعدادات/الكود التعليمي.
- الكود التعليمي في بلوكات، والشرح برة البلوك.
- ممنوع اسم شخصي للمؤلف.
- ملفات البوس (`boss-*.md`) مستثناة من فحص البنية الموحدة، لأنها بتستخدم `{{< boss >}}`.

## المراجعة الأكاديمية

كل درس فيه `reviewed: false` في الـ front matter، وبيتعرض عليه شارة «لم تتم مراجعته أكاديميا بعد» في أول الصفحة. الشارة دي مقصودة: مفيش درس اتراجع من حد متخصص لسه.

خطوات المراجعة لمعيد:

١. اختار درس، واقرا الـ front matter الأول:

```yaml
reviewed: false      # غيّرها لـ true بعد ما تخلص
level: "L4"
tags: ["algorithms"]
```

٢. اقرا الدرس كامل، وراجع كل رقم مكتوب فيه. الأرقام في الدروس مش تقديرية، لازم تكون طالعة من تشغيل حقيقي. أي رقم مش متأكد منه، شغّله بنفسك.

٣. شغّل كل بلوك كود بايثون. بلوكات `playground` بتشتغل في المتصفح، والباقي تشغّله محلياً:

```powershell
python -c "print(2 ** 10)"
```

٤. راجع قسم «تمارين» وحلوله. الحل مخفي تحت زرار «شوف الحل»، وفيه الناتج المتوقع. شغّل الحل وشوف الناتج مطابق ولا لأ.

٥. راجع قسم «للاستزادة». الروابط دي عامة مش مصادر نقل، بس لو لقيت رابط مش مناسب للموضوع، شيله أو استبدله برابط من `sources.md`.

٦. صلّح اللي محتاج تصحيح. لو صلّحت رقم أو كود، سجّل الناتج الجديد في رسالة الـ commit.

٧. غيّر `reviewed: false` لـ `reviewed: true`، وشغّل التحقق:

```powershell
$env:PYTHONIOENCODING="utf-8"
python tools\check_lessons.py
python tools\check_manifest.py
python tools\check_code_comments.py
python tools\check_chars.py
```

٨. اعمل commit منفصل للدرس اللي راجعته. الشارة هتختفي لوحدها من الصفحة.

اللي مش داخل في المراجعة: الأسلوب العاممي المصري وتقسيم الدرس. دي قرارات تحرير مش أكاديمية.

## إضافة لعبة جديدة

١. اعمل ملف `assets/js/games/اسم-اللعبة.js`:

```js
window.SifrGames.register("my-game", function init(root) {
  var stage = root.querySelector(".game-shell__stage");
  // ارسم، اسمع للأزرار، حدّث الحالة
});
```

٢. ضيف `{{< game name="my-game" title="..." >}}` في `layouts/games/list.html` أو في الدرس.

الملف بيتحمّل تلقائياً عبر `resources.Match "js/games/*.js"`، مش محتاج تسجيل يدوي.

كل لعبة لازم تدعم: **ابدأ / خطوة / من الأول**، وسطر يشرح اللي حصل.

## الـ playground: بايثون حقيقي في المتصفح

الدروس فيها بلوك `playground` بيشغّل **بايثون حقيقي** جوه الصفحة، مش محاكاة:

```markdown
{{< playground title="جرّب بنفسك" >}}
for i in range(3):
    print(i)
{{< /playground >}}
```

المحرك هو **CPython 3.12.7** متحوّل لـ WebAssembly عن طريق Pyodide، ومستضاف محلياً في `static/pyodide/` — مفيش أي CDN.

### إزاي بيشتغل

```
الصفحة  →  assets/js/py-runner.js  →  Worker  →  static/pyodide/py-worker.js  →  CPython
```

- **التحميل كسول:** `py-runner.js` بيتحمّل بس في الصفحات اللي فيها playground (٨ دروس دلوقتي).
- **Worker منفصل:** الكود بيشتغل بره الـ main thread. لو الطالب كتب لفة ما بتقفش، الصفحة باقية شغالة، والمهلة ١٢ ثانية بتقتل الـ Worker وبعدها بيتولّد واحد جديد.
- **`input()` مدعوم:** قسم «لو الكود بياخد مدخلات» في الـ playground بيقرا سطر لكل `input()`.
- **`sqlite3` مدعوم:** الـ wheel موجود محلياً.

### إضافة playground لدرس

حط البلوك في أي مكان في الدرس بعد قسم «كود». الـ shortcode بيولّد المحرر والأزرار والنتيجة لوحده. لو الكود بياخد مدخلات، الطالب بيكتبهم في القسم اللي تحت.

### الملفات

| الملف | الوظيفة |
| --- | --- |
| `layouts/_shortcodes/playground.html` | الواجهة |
| `assets/js/py-runner.js` | يدير الـ Worker والمهلة |
| `static/pyodide/py-worker.js` | يشغّل الكود ويلمّ الـ stdout/stderr |
| `static/pyodide/` | ملفات Pyodide (شوف `README.md` جواه) |

## الفحص الشامل: `tools/audit.py`

`tools/audit.py` بيجمع كل الفحوصات في أداة واحدة، وبيزيد عليها حاجات
مكانتش بتتفحص خالص. بيرجع `1` لو فيه أي مشكلة، فبيوقف الـ CI.

```powershell
python -X utf8 tools/audit.py --stage static
python -X utf8 tools/audit.py --stage built
python -X utf8 tools/audit.py --fast
python -X utf8 tools/audit.py --full
```

- `--fast`: الفحوصات النصية بس، من غير تنفيذ أي بلوك بايثون ومن غير فتح الصفحات. بيخلص في ثانية تقريباً.
- `--full`: نفس التشغيل الكامل، بس بيشغّل بلوكات القياس البطيئة كمان (اللي ليها `timeout` خاص في `audit_exceptions.json`). التشغيل العادي بيعدّي عليها ويسيبها للـ `--full`.
- كل بلوك بايثون ليه `timeout` (20 ثانية افتراضياً)، و`CLI` بيطبع زمن كل مرحلة في الآخر.
- البلوك اللي محتاج وقت أطول (قياسات في دروس) ليه `timeout` خاص في الاستثناء.
- تقرير الاستثناءات بيطبع العدد الكلي والعدد اللي من غير سبب مكتوب.

### إيه اللي بيتفحص

| الفحص | بيدوّر على إيه |
| --- | --- |
| `further-reading` | كل درس فيه قسم «للاستزادة» |
| `solution` | كل درس فيه تمارين عنده بلوك حل |
| `python` | كل بلوك بايثون بيتنفذ فعلاً، واحد ورا التاني في نفس الدرس |
| `comment` | صفر تعليقات في الكود التعليمي |
| `emoji` | صفر إيموجي في المحتوى والكود |
| `dates` | تاريخ كل درس بين أول commit والنهارده |
| `sources` | `sources.md` مفيهوش ادعاء «اتقرأ» أو «اتفتح» |
| `links` | صفر رابط مكسور في `public/` |
| `overflow` | صفر عنصر بيخرج عن الشاشة على 360px |
| `h1` | صفحة واحدة بس `h1` في كل صفحة |
| `button-name` | كل زرار/رابط عنده اسم مقروء |
| `budget` | ميزانية الأداء: CSS ≤ 20KB، JS ≤ 12KB للصفحة العادية و25KB لصفحة لعبة/playground، HTML ≤ 25KB (gzip) |

فحص الميزانية بيشتغل في `--stage built` مع فحص الروابط والصفحات المبنية. الحدود والأرقام المقاسة قبل/بعد موجودة في `docs/perf.md`، والأدوات اللي بتعيد القياس `tools/measure_assets.py` و`tools/loaf_probe.py`. أي تغيير في السكربتات لازم يتقاس ويحدث `docs/perf.md` لو اتغير رقم.

الفحوصات اللي بتشتغل على `public/` (الروابط والزحف) بتشتغل على سيرفر
محلي بيقدّم الموقع تحت `/from-zero-to-code/`، مش على `file://`. ده مهم
لأن المسارات المطلقة (`/from-zero-to-code/css/...`) مش بتتحمّل خالص على
`file://`، فأي فحص بصري على `file://` بيقيس صفحة من غير ستايل وشبه فاضي.

### البلوكات اللي مسموح لها تفشل

مش كل بلوك بايثون في الدروس المفروض يشتغل لوحده. فيه:

- بلوكات بتقرا من `input()`.
- بلوكات جزئية بتعتمد على متغيرات متعرّفة في النص قبلها.
- بلوكات بتوريك خطأ عمداً (الدرس بيشرح الـ traceback).
- بلوكات محتاجة ملف بيانات المستخدم بيعمله بنفسه.
- بلوكات بطيئة عمداً أو بلا نهاية (بتوريك لفة ما بتقفش).

دي كلها مسجّلة في `tools/audit_exceptions.json` بمفتاح
`file::أول سطر::sha1`، وسبب مكتوب لكل واحدة. الأداة مش بتفترض إن
البلوك يفشل ولا إنه ينجح: ممكن ينجح على نظام ويفشل على التاني (زي
بلوكات git و`os.fork`)، فالأداة بتفشل بس لو المفتاح ما بقاش يطابق أي
بلوك حقيقي، يعني الدرس اتغيّر والاستثناء بقى قديم.

بلوكات المكتبات الخارجية (`numpy` و`flask` و`psutil` و`matplotlib`
و`hypothesis`) وبلوك الشبكة متعلّمة `skip`، يعني الأداة مش بتشغّلها
خالص. السبب إن نتيجة الفحص متبقاش معتمدة على إيه اللي متثبّت على
جهازك. `tools/requirements.txt` فيه نفس النسخ اللي الـ CI بيستخدمها.

بعض البلوكات ليها `timeout` خاص في نفس الملف (زي بلوكات القياس اللي
بتلف على مليون رقم وبتطبع الزمن اللي الدرس بيقتبسه). التشغيل العادي
بيعدّي على البلوكات دي ويسيبها لـ `--full`، عشان وقت الفحص اليومي يبقى
معقول من غير ما نلغيه.

## النشر على GitHub Pages

### مرة واحدة: إعداد المستودع

١. اعمل مستودع باسم `from-zero-to-code` على GitHub.

٢. عدّل `baseURL` في `hugo.toml` لو اسم المستخدم مختلف:

```toml
baseURL = "https://<username>.github.io/from-zero-to-code/"
```

٣. في GitHub: `Settings → Pages → Build and deployment → Source` اختار **GitHub Actions**.

### ملف الأتمتة

`.github/workflows/hugo.yml` موجود بالفعل:

```yaml
name: Deploy to GitHub Pages

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          submodules: recursive
          fetch-depth: 0
      - uses: actions/configure-pages@v5
      - name: Setup Hugo
        uses: peaceiris/actions-hugo@v3
        with:
          hugo-version: "0.171.2"
          extended: true
      - name: Install audit tools
        run: |
          python3 -m pip install -r tools/requirements.txt
          python3 -m playwright install --with-deps chromium
      - name: Check lessons
        run: |
          python3 tools/check_lessons.py
          python3 tools/check_manifest.py
          python3 tools/check_code_comments.py
          python3 tools/check_chars.py
          python3 tools/audit.py --stage static
      - name: Build
        run: hugo --minify --gc
      - name: Check links
        run: python3 tools/check_links.py
      - name: Audit rendered pages
        run: python3 tools/audit.py --stage built
      - uses: actions/upload-pages-artifact@v3
        with:
          path: ./public

  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

### خطوات النشر

```powershell
git remote add origin https://github.com/<username>/from-zero-to-code.git
git push -u origin main
```

الفرع لازم يكون اسمه `main`، لأن الـ workflow بيسمع عليه بس.

البناء بيشتغل تلقائياً، والموقع بيبقى على:

```text
https://<username>.github.io/from-zero-to-code/
```

### لو الموقع فاضي أو الروابط مكسورة

| المشكلة | السبب | الحل |
|---|---|---|
| صفحة 404 | `baseURL` غلط | لازم تكون `<user>.github.io/<repo>/` |
| القالب مش موجود | submodule مش مسحوب | `submodules: recursive` في الـ workflow |
| CSS مش بيتحمّل | Hugo مش Extended | `extended: true` |
| الصفحات ناقصة | `mainSections` غلط | لازم `["lessons"]` |

## الخطوط والرخص

الخطوط في `static/fonts/`:

| الخط | الاستخدام | الرخصة |
|---|---|---|
| Handjet | العناوين | OFL 1.1 |
| Cairo | الشرح | OFL 1.1 |
| JetBrains Mono | الكود | OFL 1.1 |

نسخ الرخصة في `static/fonts/licenses/`.

## المساهمة

- اقرا `sources.md` قبل ما تضيف محتوى جديد.
- شغّل `check_lessons.py` و`check_manifest.py` و`check_code_comments.py` قبل أي commit.
- لا تعدّل ملفات `themes/`، التطوير في `layouts/` و`assets/` بس.
- كل أصل بصري (SVG) لازم يكون أصلي، بـ `viewBox` و`shape-rendering="crispEdges"`.

## رخصة المحتوى

المحتوى والأكواد التعليمية مكتوبة من الصفر لهذه السلسلة، ونص الرخصة الكامل في `LICENSE` في جذر المستودع. القالب `pixel-blog-hugo` تحت رخصته الأصلية في `themes/pixel-blog-hugo/LICENSE`.
