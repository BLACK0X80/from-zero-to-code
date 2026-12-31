# تقدم التنفيذ

آخر تحديث: 2026-12-31. المرجع الحاكم: `C:\Users\hacke\Downloads\master-execution-prompt.md` (مش في الريبو).

أول حاجة في أي جلسة: اقرا الملف ده و`git log`، وكمّل من آخر صف مش «خلص».

## الجدول

| البند | الحالة | آخر commit | ملاحظات |
|---|---|---|---|
| المرحلة 0: 0.1 حل تمرين Terry | خلص | `3fa111f` ثم commit المرحلة 0 | `content/lessons/l5/terry-davis-templeos.md` |
| المرحلة 0: 0.2 مصادر Terry | خلص | commit المرحلة 0 | `data/terry_davis.yaml`، الفتح 2026-12-21 |
| المرحلة 0: 0.3 قياس حي + معالجة + ميزانية | خلص | `dbbd760` | القياس الحي بعد النشر اتسجل في `docs/perf.md` |
| المرحلة 0: 0.4 فحوصات ومراجعة | خلص | `dbbd760` | `--fast` و`--stage built` عدّوا؛ `docs/review-needed.md` اتحدث |
| الميزة 1: شاشة تنفيذ الكود (trace) | خلص | `6355384` | `tools/trace.py` + shortcode + 13 مثال؛ CI نجح |
| الميزة 3: Parsons problems | خلص | `b36e190` | 30 تمرين (15 L1 + 15 L4) في 24 درس؛ CI نجح |
| الميزة 6: المراجعة المتباعدة | خلص | `879ae9f` | `/review/` + 503 بطاقة + Leitner 5 صناديق؛ CI نجح |
| الميزة 10: مترجم رسائل الخطأ | خلص | `ded2c53` | `/errors/` + 38 خطأ (16 نوع استثناء) + بحث Traceback؛ CI نجح |
| الميزة 7: مثال محلول ثم ناقص ثم فاضي | خلص | `a3ccc60` | shortcode `fade` + 10 أمثلة (30 مرحلة) في 10 دروس؛ CI نجح |
| الميزة 8: شرح بالتفاعل | لسه | — | 6 محاكيات JS مستقلة |
| الميزة 9: إيه اللي تحت الكود | لسه | — | `tools/disasm.py` + ذاكرة مبسطة |
| الميزة 5: الكمبيوتر جوه الصندوق | لسه | — | على دفعات؛ بوابات، جامع، ALU، ذاكرة، كمبيوتر صغير |
| الميزة 4: مراجعة وتغذية راجعة | لسه | — | Issue template + checklist + صفحة مراجعة |
| الميزة 12: مسار شخصي | لسه | — | `/my-path/` + خطة 30 يوم |
| الميزة 11: العمل بدون إنترنت (PWA) | لسه | — | Service Worker + `/offline/` |
| الميزة 2: Pyodide | لسه (متوقفة على `docs/pyodide-report.md`) | — | `static/pyodide/` موجود من `5ed7fa3`؛ التقرير لسه |

## تقرير المرحلة 0

### 0.1 حل تمرين Terry Davis

- الملف: `content/lessons/l5/terry-davis-templeos.md` (سطر ~501).
- اللي اتغير: جملة «يعني ~20 أسبوع... لأ الحساب ده مش دقيق» والجملة اللي بتحكم «233 سطر في الساعة رقم غير واقعي» اتشالوا. مكانهم فقرة مباشرة: 10 ساعات أسبوعياً = 520 ساعة في السنة، و80 ساعة = 4160 ساعة (أكتر من 11 ساعة كل يوم طول الأسبوع)، وبعدها «عدد الأسطر لوحده مايقولش الوقت».
- التحقق: `python -X utf8 -c "print(10*52, 80*52, round(4160/365, 1), round(121176/520, 1))"` = `520 4160 11.4 233.0`. الحسابات في النص مطابقة.

### 0.2 مصادر Terry

- الملف: `data/terry_davis.yaml`.
- `says` بقت الجمل الفعلية بالإنجليزي من الصفحات اللي اتفتحت فعلًا في الجلسة:
  - VICE: `today, TempleOS is 121,176 lines of code`
  - Wikipedia (Terry A. Davis): `it ultimately had over 120,000 lines of code`
  - Wikipedia (TempleOS): `Davis ultimately wrote over 100,000 lines of code for the OS`
- `checked` = `2026-12-21` (تاريخ الفتح الفعلي)، واتضاف `says_more` لجملة التشخيص في VICE وويكيبيديا Terry.

### 0.3 قياس الموقع الحي ومعالجة الأسباب

- القياس الحي «قبل» (Lighthouse 12.8.2، 2026-12-21 13:10 UTC، commit `3fa111f`): الرئيسية 96، درس 95، خريطة 93، ألعاب 96؛ التفاصيل في `docs/perf.md`.
- التحليل: أكبر سبب محلي هو `main.js` بتاع القالب: كان بيضيف زرار نسخ لكل بلوك كود وبعدين بيقرا `innerText` في نفس اللحظة، فبيعمل forced style/layout متكرر (حوالي 1325 ms على الرئيسية في قياس `long-animation-frame`). وكمان كل الصفحات كانت بتحمّل 17 سكربت ألعاب.
- اللي اتعمل:
  - التصميم/الخطوط: `font-display: optional` للخط العريض اتجرب واتشال، و`layouts/_partials/head/fonts.html` رجع زي ما هو (`swap`).
  - `layouts/_partials/scripts.html` + `assets/js/main.js`: نسخة محلية من سكربت القالب (ثيم، منيو، نسخ، رجوع لفوق). النسخ بيتضاف بعد `requestIdleCallback` والنص بيتقرا من `textContent`.
  - `layouts/_partials/site-scripts.html`: تحميل `game-kit`/`games`/ملف اللعبة بس في الصفحات اللي فيها `data-game`، وصفحة `/games/` بتحمل الـ 12.
  - `tools/measure_assets.py`: قياس gzip لكل صفحة وكتابة `.lighthouse/assets.json`.
  - `tools/loaf_probe.py`: قياس `long-animation-frame` في Chromium.
  - `tools/audit.py`: `check_asset_budget()` + stage `budget` في `--stage built`؛ الحدود: CSS 20KB، JS 12KB للصفحة العادية و25KB لصفحة فيها لعبة/playground، HTML 25KB.
  - `docs/perf.md`: اتكتب من جديد بالقياس الحي والتحليل وقبل/بعد المحلي والتجارب الملغاة والميزانية.
- الأوامر والنتايج:
  - `hugo --minify --gc`: 205 صفحة، 31 alias، 0 errors.
  - `python -X utf8 tools/audit.py --stage built`: `asset budget checked on 184 pages, limits: css 20 KB, js 12/25 KB, html 25 KB` ثم `total problems: 0` (budget 0.4s، links 0.2s، rendered 18.2s).
  - `python -X utf8 tools/measure_assets.py`: `pages: 184`, `css gzip max: 11.9 KB`, `js gzip max: 18.4 KB`, `html gzip max: 18.2 KB`.
  - `python -X utf8 tools/loaf_probe.py`: الرئيسية `scriptJSTime=0 forcedLayout=0`؛ درس `site` أحيانًا 1430–1453 ms forced (نفس تكلفة layout الصفحة اللي بتظهر حتى من غير السكربت)؛ خريطة `site` 1320–1573 ms forced؛ ألعاب `site` 598–884 ms + games 23–28 ms.
  - Lighthouse محلي بعد الإصلاح (متوسط قياسين، قبل ← بعد): الرئيسية 80 ← 98، درس 70 ← 74–78، خريطة 83 ← 83، ألعاب 83 ← 92–93.
  - Playwright smoke: أزرار النسخ بتنسخ نص الكود (اتأكد من الحافظة: آخر النص `O(n²) ... 1000000`)، الثيم `theme-light -> theme-dark`، المنيو `is-open` وبعد Escape اتقفل، `errors []`، 0 console errors.
- اللي ماتجربش: شبكة/موبايل حقيقي، صفحات الألعاب الفردية، متصفحات غير Chromium.
- **بعد الدفع (`dbbd760`)**: الـ CI خلص بنجاح (run `52061540699`)، والموقع الحي اتقاس 2026-12-27. الوسيط: الرئيسية 97 (97–99)، درس `big-o` 95.5 (84–99 من 6 قياسات)، خريطة 100 (94–100)، ألعاب 96 (96–97)؛ الوصولية وأفضل الممارسات وSEO 100 في الكل. حجم التحميل: الرئيسية 138 كيلوبايت (كان 156)، الدرس 148 (كان 163)، الخريطة 139 (كان 156)، الألعاب 154 (كان 154). التفاصيل والقياسات الشاذة في `docs/perf.md`.

### 0.4 الفحوصات

- `python -X utf8 tools/check_lessons.py`: `OK: 99 lessons clean`
- `python -X utf8 tools/check_manifest.py`: `total yaml 99` ومفيش missing/extra
- `python -X utf8 tools/check_code_comments.py`: `comment findings: 0`
- `python -X utf8 tools/check_chars.py`: `unexpected symbol hits: 0`، `persian hits: 0`
- `python -X utf8 tools/audit.py --fast`: `total problems: 0` (1.0s، 51 استثناء كلهم بسبب مكتوب)
- `docs/review-needed.md`: اتحدث بالمرحلة 0.

## تقارير الميزات

(تتحدث مع كل ميزة بالأمر والناتج الفعلي ورقم الـ commit ونتيجة audit والـ CI واللي ماتجربش.)

### الميزة 1: شاشة «شوف الكود وهو بيتنفذ»

- **اتعمل إيه:** توليد تتبع حقيقي خطوة بخطوة من 13 مثال بايثون بشغل كل مثال في عملية منفصلة (`python -I -X utf8`، timeout 15 ثانية، temp dir، بدون شبكة/ملفات/imports — AST validation + banned calls/names + audit hook)، تسجيل snapshots عند كل `line` و`return` بـ `sys.settrace` مع المتغيرات والـ call stack والكائنات والمراجع بينها. الواجهة: shortcode `{{< trace name="..." />}}` بينشر الـ JSON عبر `resources.FromString` + fingerprint، fallback بدون JS فيه الكود + جدول كل الخطوات، ولو الـ JS شغال بيبنى SVG أصلي (كود بسطر مظلل + إطارات دوال + كائنات بأسهم) مع أزرار خطوة/رجوع/من الأول/تشغيل تلقائي ووضع «اتوقع الأول». دلالة كل خطوة = الحالة بعد تنفيذها.
- **الملفات:** `tools/trace.py` (مولّد/مدقق)، `tools/trace_worker.py` (العملية المنفصلة)، `tools/trace_notes.json` (عناوين/مقدمات/ملاحظات يدوية)، `tools/examples/` (13 مثال)، `data/traces/` (13 JSON)، `layouts/_shortcodes/trace.html`، `assets/js/trace.js`، `assets/css/site.css` (بلوك `.trace*` و`.tr-*`)، `layouts/_partials/site-scripts.html` (تحميل trace.js لو `data-trace`)، `i18n/ar.yaml` (مفاتيح trace)، `tools/audit.py` (فحص `traces` في static و`traces-ui` في built)، و11 درس اتضاف فيها الـ shortcode مع تحديث `date:`.
- **الدروس:** `variables-and-types` (variables)، `loops`، `functions`، `recursion` (factorial + fib)، `lists-and-strings` (lists)، `scope-and-mutability` (mutability + aliasing)، `linked-list`، `stack`، `elementary-sorts` (bubble-sort)، `linear-and-binary-search` (binary-search)، `dicts-and-sets` (dictionary). الـ 6 دروس L0 اللي فيها الشكل القديم `.trace-table` فضلت زي ما هي.
- **الأمر والناتج الفعلي:**
  - `python -X utf8 tools\trace.py`: كتب 13 ملف في `data/traces/`، أكبرهم `linked-list.json` بـ 30599 بايت (38 خطوة)، وأقصى عدد خطوات 38 (الحد 200).
  - `python -X utf8 tools\trace.py --check`: `checked 13 traces, manual notes 141, max steps 38, largest json 30599 bytes (linked-list), used in 13 places` وexit 0 — إعادة التوليد بايت-ببايت مطابقة على Python 3.14.7، وعلى إصدار مختلف بيقارن المحتوى مع تجاهل حقل `python`.
  - `hugo --minify --gc`: 205 صفحة، 0 أخطاء.
  - `python -X utf8 tools\audit.py --fast`: `total problems: 0` (مرحلة traces جديدة 0.7s).
  - `python -X utf8 tools\audit.py --stage built`: `asset budget checked on 184 pages` + `trace pages checked: 11 pages, 13 traces, keyboard at 360px, fallback without javascript` و`total problems: 0` (budget 0.4s، links 0.2s، rendered 14.0s، traces-ui 23.2s).
  - `python -X utf8 tools\check_lessons.py` / `check_manifest.py` / `check_code_comments.py` / `check_chars.py`: كلهم exit 0 (99 lessons clean، total yaml 99، 0 findings، 0 hits).
  - Playwright ad-hoc على 360 و1280: خطوة/رجوع/من الأول/تشغيل تلقائي/اتوقع الأول بالكيبورد، صفر console errors، صفر overflow، والـ fallback ظاهر بدون JS — `problems: 0`.
- **نتيجة audit:** 0 مشاكل في `--fast` و`--stage built`. صفحات الـ trace مش محتاجة تصنيف interactive: أكبر صفحة trace من غير لعبة/playground فيها 9.9 كيلوبايت JS gzip (تحت حد الـ 12KB)؛ `trace.js` نفسه 4.66 كيلوبايت gzip. الـ HTML لأكبر درس (elementary-sorts) 18.5 كيلوبايت gzip (تحت الـ 25KB).
- **الـ commit والـ CI:** `6355384` (49 ملف، 2976 سطر). الـ CI run `52093820997` خلص بنجاح: مرحلة static على ubuntu أعدت توليد الـ 13 تتبع على Python 3.14.4 وكلهم «same content» (اتسجلوا على 3.14.7)، ومرحلة built فيها `trace pages checked: 11 pages, 13 traces` و`total problems: 0`. الموقع الحي بعد النشر اتفتح واتأكد منه: درس linked-list فيه الشاشة كاملة بجدول الـ 38 خطوة والأزرار ووضع «اتوقع الأول».
- **اللي ماتجربش:** قارئ شاشة حقيقي (NVDA/JAWS — الـ aria بنيت ومتجربة كبنية بس)، متصفحات غير Chromium، موبايل حقيقي على شبكة بطيئة (زمن fetch الـ JSON محلي بس)، جودة المشتتات في «اتوقع الأول» متولدة تلقائي لكل خطوة ومش مراجعة يدويًا واحدة واحدة.

### الميزة 3: تمارين ترتيب الكود (Parsons)

- **اتعمل إيه:** 30 تمرين Parsons (15 L1 + 15 L4) في 24 درس عن طريق shortcode `{{< parsons name="..." />}}` self-closing. كل تمرين JSON في `data/parsons/` فيه الحل + المشتتات الاختيارية (`code` و`for` و`why`) + التلميحات + `scramble` + `expect`/`tests`. الواجهة: سحب بالماوس drag/drop مع مؤشر إدراج، وكيبورد (Space/Enter بينقل القطعة بين القطع والحل، فوق/تحت بيرتب، يمين/شمال بيزود/ينقص المسافات البادئة 4 مسافات لكل خطوة)؛ زرار تحقق بيعلّم السطر الغلط بس (مكانه غلط / مسافاته غلط / مش من الحل مع سبب `why`) من غير كشف الحل؛ تلميحات متدرجة بتظهر واحدة واحدة؛ النتيجة `{solved, attempts}` في `localStorage` تحت `sifr.v1.parsons`؛ منطقة `aria-live` بتقرا الترتيب الحالي كامل مع المسافات البادئة؛ وبديل بدون JS فيه القطع بترتيب البعثرة والتلميحات في `<details>` بدون الحل.
- **الملفات:** `tools/parsons.py` (فحص التمارين + تشغيل الحل والاختبارات في subprocess مؤقت `python -I -X utf8` بـ timeout 10 ثواني وaudit hook + `--scramble`)، `data/parsons/*.json` (30)، `layouts/_shortcodes/parsons.html`، `assets/js/parsons.js`، `assets/css/site.css` (بلوك `.parsons*` + keyframes `parsons-pop` + responsive 720px + قاعدة هيدر بدون JS لـ 360px)، `layouts/_partials/site-scripts.html` (تحميل `parsons.js` لو `data-parsons`)، `i18n/ar.yaml` (مفاتيح parsons)، `tools/audit.py` (فحص `parsons` في static و`parsons-ui` في built + تصنيف `data-parsons` interactive في الميزانية)، `tools/audit_exceptions.json` (استثناءين timeout 90 ثانية لبلوكات القياس في `big-o` و`memory`)، و24 درس في `content/lessons/l1` و`l4` اتضاف فيهم الـ shortcode قبل `## تمارين` مع تحديث `date:`.
- **التوزيع:** L1 (9 دروس، 15 تمرين): `operators-and-input` (2)، `conditions` (2)، `loops` (2)، `functions` (2)، `lists-and-strings` (3)، `dicts-and-sets`، `recursion`، `errors-and-exceptions`، `oop`. L4 (15 درس، 15 تمرين): `big-o`، `two-pointers`، `sliding-window`، `prefix-sums`، `linear-and-binary-search`، `elementary-sorts`، `merge-and-quick-sort`، `divide-and-conquer`، `greedy`، `backtracking`، `dp-1d`، `dp-2d`، `bfs-and-dfs`، `union-find`، `topological-sort`. 26 تمرين فيهم مشتتات (67 مشتت)، و23 فيهم `tests` والباقي `expect`.
- **الأمر والناتج الفعلي:**
  - `python -X utf8 tools\parsons.py`: `checked 30 parsons exercises (L1 15, L4 15), solutions ran 30, with tests 23, with distractors 26 (67 distractors), hints 90, used in 24 lessons` و`parsons problems: 0` (الحلول اشتغلت على Python 3.14.7).
  - `python -X utf8 tools\parsons.py --scramble`: `scrambles updated: 0` (الترتيب الحتمي مطابق).
  - `hugo --minify --gc`: 205 صفحة، 31 alias، 0 أخطاء.
  - `python -X utf8 tools\audit.py --fast`: `total problems: 0` (مرحلة `parsons` 2.8s).
  - `python -X utf8 tools\audit.py --stage built`: `asset budget checked on 184 pages`، `parsons pages checked: 24 pages, 30 exercises, keyboard at 360px and 1280px, localStorage result, fallback without javascript`، `total problems: 0` (budget 1.0s، links 0.4s، rendered 36.5s، traces-ui 24.6s، parsons-ui 68.2s، الإجمالي 130.8s).
  - `python -X utf8 tools\audit.py --full`: `total problems: 0` (56 استثناء كلهم بسبب مكتوب؛ python stage 315.0s وtotal 424.1s).
  - `python -X utf8 tools\check_lessons.py`: `OK: 99 lessons clean`؛ `check_manifest.py`: `total yaml 99`؛ `check_code_comments.py`: `comment findings: 0`؛ `check_chars.py`: `unexpected symbol hits: 0` و`persian hits: 0`.
  - Playwright ad-hoc: تحقق فاضي بيقول انقل سطور للحل؛ drag على الحل بينقل قطعة؛ الضغط على قطعة في الحل بيرجعها؛ الحل بالكيبورد مع مسافة بادئة نجح وظهرت رسالة `تمام! الحل مظبوط.` والناتج المتوقع؛ تلميحين ظهروا في القايمة؛ `localStorage` بقى `{"l1-loops-sum":{"solved":true,"attempts":1}}`؛ بعد reload شارة الحل ظهرت؛ `data-parsons-order` فيه الترتيب الحالي؛ reset رجّع القطع وخبّى التلميحات؛ بدون JS الـ fallback ظهر والـ app اتخبى؛ 360px و1280px من غير overflow ولا console errors.
- **نتيجة audit:** 0 مشاكل في `--fast` (4.2s) و`--stage built` و`--full`. الميزانية: `parsons.js` 3023 بايت gzip (حوالي 3.0 كيلوبايت)؛ أكبر صفحة Parsons فيها JS 14.83 كيلوبايت gzip (`elementary-sorts`، فيها game + trace + parsons) تحت حد الـ 25KB للـ interactive؛ أكبر HTML 20.08 كيلوبايت gzip تحت الـ 25KB؛ الـ 24 صفحة اتصنفوا interactive عشان `data-parsons`. الـ CSS الكلي والـ JS على الـ 184 صفحة كلهم تحت الحدود. إصلاح إضافي: بلوكات القياس/الـ solution في `content/lessons/l4/big-o.md` (328 و363) و`content/lessons/l4/backtracking.md` (322 و416) و`content/lessons/l5/memory.md:290` كانت بتقرب أو تعدي timeout الـ 20 ثانية الافتراضي في `--full`، فاتضافلهم `timeout: 90` في `tools/audit_exceptions.json` بسبب مكتوب (وبيتخطوا في الفحص العادي وبيتشغلوا في `--full`).
- **الـ commit والـ CI:** `b36e190` (65 ملف، 3368 إضافة، 28 حذف). الـ CI run `52866625888` خلص بنجاح (build في 4د 37ث + deploy في 9ث): مراحل `check_lessons` و`check_manifest` و`check_code_comments` و`check_chars` و`audit --stage static` عدّوا على Python 3.14.4 في ubuntu، والـ build طلع 205 صفحة، و`audit --stage built` طبع `parsons pages checked: 24 pages, 30 exercises` و`total problems: 0`. الموقع الحي اتأكد منه بعد النشر: `/lessons/l1/loops/` و`/lessons/l4/topological-sort/` و`/lessons/l1/operators-and-input/` بيرجعوا 200 وفيهم `data-parsons-id` و`parsons.c83a8de...js` (8550 بايت خام).
- **اللي ماتجربش:** قارئ شاشة حقيقي (NVDA/JAWS) — الـ aria-live والترتيب متجربين كنص وبنية بس؛ متصفحات غير Chromium (Firefox/Safari، منهم دعم `scripting: none` في قاعدة الهيدر بدون JS)؛ موبايل حقيقي أو drag باللمس (drag/drop بالماوس في Chromium بس)؛ مراجعة بشرية لجودة 30 تمرين وتلميحاتهم ومشتتاتهم.

### الميزة 6: المراجعة المتباعدة

- **اتعمل إيه:** صفحة `/review/` فيها 503 بطاقة مراجعة مولّدة من المحتوى: 43 مصطلح من `data/glossary.yaml` (السؤال «إيه معنى «المصطلح»؟» والإجابة التعريف + الاسم بالإنجليزي) و460 سؤال كويز من 92 درس (الإجابة هي الاختيار الصح + شرح الكويز). كل بطاقة بتمشي بترتيب: السؤال ← «فكّر» ← «إظهار الإجابة» ← «عرفتها» أو «لسه». نظام Leitner بـ 5 صناديق في `localStorage` تحت `sifr.v1.review`: الجديدة صندوق 1 ومستحقة النهارده؛ «عرفتها» تطلعها صندوق واحد لفوق (بحد أقصى 5) وتأجلها لفاصل من `[1,2,4,8,16]` يوم؛ «لسه» ترجعها صندوق 1 وتستحق النهارده وتعيد إدخالها الطابور بعد بطاقتين في نفس الجلسة. فيه «تحدي اليوم» بيختار 5 بطاقات كويز من الدروس اللي عليها `done` في `sifr.v1.progress` بترتيب حتمي من تاريخ اليوم المحلي + hash؛ ولو مفيش دروس خلصت بيقول كده بصراحة ويدّي لينكات للدروس ولوحة التقدم. التصدير بينزل ملف JSON فيه الحالة (`sifr-review-YYYY-MM-DD.json`) والاستيراد بيرفع ملف بعد تحقق صريح ويستبدل التقدم؛ لو `localStorage` مقفول بيشتغل in-memory مع تحذير. الإحصائيات: إجمالي البطاقات، اللي اتراجع، المستحق النهارده، وعداد لكل صندوق (غير المراجَع محسوب في الصندوق 1) — من غير أي وعود حفظ.
- **الملفات:** `tools/review.py` (مولّد البطاقات + `--check`)، `assets/review/cards.json` (503 بطاقة)، `content/review/_index.md`، `layouts/review/list.html` (header + intro + `<noscript>` بالعدادات واللينكات + الـ app + الإحصائيات + التصدير/الاستيراد)، `assets/js/review.js` (fetch للـ JSON، Leitner، التحدي اليومي، التصدير/الاستيراد، fallback للتخزين، إدارة focus وaria-live)، `assets/css/site.css` (بلوك `.review*` + `review-fallback` + keyframe `review-pop` بـ steps + قواعد responsive ودمج مع media 1024/720)، `layouts/_partials/site-scripts.html` (تحميل `review.js` لو `.Layout` = `review`)، `layouts/_partials/menu-icon.html` (أيقونة `review` أصلية)، `i18n/ar.yaml` (مفاتيح `review*` و`reviewJs*`)، `hugo.toml` (عنصر nav تاسع «المراجعة» → `/review/`)، `tools/audit.py` (`check_review()` في static، `check_review_pages()` في built، وتصنيف `data-review-app` interactive في `check_asset_budget`).
- **الأمر والناتج الفعلي:**
  - `python -X utf8 tools\review.py`: `wrote 503 review cards to assets/review/cards.json (glossary 43, quiz 460 from 92 lessons)`؛ الملف الخام 180063 بايت (~29.0 كيلوبايت gzip).
  - `python -X utf8 tools\review.py --check`: `checked 503 review cards (glossary 43, quiz 460 from 92 lessons), ids unique, data matches source` و`review problems: 0`.
  - `hugo --minify --gc`: 207 صفحة، 31 alias، 0 أخطاء (آخر بناء 1.9 ثانية).
  - `python -X utf8 tools\audit.py --fast`: `total problems: 0` (مرحلة `review` 0.0s).
  - `python -X utf8 tools\audit.py --stage built`: `asset budget checked on 185 pages, limits: css 20 KB, js 12/25 KB, html 25 KB`، `trace pages checked: 11 pages, 13 traces`، `parsons pages checked: 24 pages, 30 exercises`، `review page checked: 503 cards, keyboard at 360px and 1280px, Leitner boxes, daily challenge, export/import, no-javascript fallback, blocked localStorage`، `total problems: 0` (budget 0.4s، links 0.2s، rendered 11.4s، traces-ui 24.6s، parsons-ui 64.1s، review-ui 4.5s، الإجمالي 105.2s).
  - `python -X utf8 tools\audit.py --full`: `total problems: 0` (56 استثناء كلهم بسبب مكتوب؛ python stage 350.0s، total 465.6s).
  - `python -X utf8 tools\check_lessons.py`: `OK: 99 lessons clean`؛ `check_manifest.py`: `total yaml 99`؛ `check_code_comments.py`: `comment findings: 0`؛ `check_chars.py`: `unexpected symbol hits: 0` و`persian hits: 0`؛ `check_links.py`: `html pages: 186` و`total unique broken: 0` و`total unique missing base: 0`.
- **نتيجة audit:** 0 مشاكل في `--fast` و`--stage built` و`--full`. الميزانية: HTML صفحة `/review/` 6.8 كيلوبايت gzip، إجمالي JS الصفحة 8.3 كيلوبايت gzip (main + progress + review + site) تحت حد 25 كيلوبايت للصفحات التفاعلية، CSS كله 14.2 كيلوبايت gzip تحت حد 20، وملف `cards.min.*.json` المنشور 142797 بايت خام / 28061 بايت gzip. الرئيسية فضلت 5.1 كيلوبايت JS gzip و8.0 HTML gzip.
- **الـ commit والـ CI:** `879ae9f` (14 ملف، 6810 إضافة، 3 حذف). الـ CI run `52871277876` خلص بنجاح (build في 5د 2ث + deploy في 10ث): مراحل `check_lessons` و`check_manifest` و`check_code_comments` و`check_chars` و`audit --stage static` عدّوا، والـ build طلع 207 صفحة، و`audit --stage built` طبع `review page checked: 503 cards, keyboard at 360px and 1280px` و`total problems: 0`. الموقع الحي بعد النشر اتأكد منه: `https://black0x80.github.io/from-zero-to-code/review/` بيرجع 200 وفيه `data-review-app` و`<noscript>` وسكربت `review`، وملف البطاقات المنشور فيه `total 503, glossary 43, quiz 460, lessons 92`.
- **اللي ماتجربش:** قارئ شاشة حقيقي (NVDA/JAWS) لتجربة المراجعة والـ focus وaria-live؛ متصفحات غير Chromium؛ موبايل حقيقي أو لمس؛ مراجعة بشرية لصياغة الـ 503 بطاقة (نص الإجابات والشرح جاي من المحتوى الموجود) ولجدوى فواصل Leitner `[1,2,4,8,16]`؛ اختبار تغيّر اليوم (منتصف الليل) والصفحة مفتوحة؛ امتلاء حصة `localStorage` (المقفول اتجرب بمحاكاة)؛ مزامنة بين أجهزة/حسابات (مش موجودة بالتصميم).

### الميزة 10: مترجم رسائل الخطأ

- **اتعمل إيه:** صفحة `/errors/` فيها 38 خطأ شائع في بايثون متوزعين على 16 نوع استثناء (NameError، SyntaxError، IndentationError، TypeError، IndexError، KeyError، ValueError، ZeroDivisionError، AttributeError، FileNotFoundError، ModuleNotFoundError، ImportError، RuntimeError، RecursionError، StopIteration، UnboundLocalError). كل كارت فيه: رقم وترتيب، نوع الاستثناء، عنوان بالعامية، الرسالة بالإنجليزي زي ما بتظهر بالظبط، شرح بالعامية، كود بيعمل الخطأ، كود بيصلحه، وسؤال «إيه الخطأ؟» بـ 3 اختيارات وتغذية راجعة فورية (صح/غلط جرّب تاني) وإجابة في `<details>`. كل كارت ليه `id="err-<slug>"` ولينك مباشر؛ والصفحة فيها بحث: الطالب يلصق الـ Traceback أو آخر سطر بس، والـ JS بيرتب الـ 38 خطأ بمطابقة نصية بسيطة (توكنز + IDF + وزن أعلى لنوع الاستثناء + بونص للرسالة الحرفية + أعلى 5 نتائج) وبيعرض رسالة صريحة لو مفيش نتيجة، والضغط على نتيجة بينقل focus للكارت ويحدّث الـ hash. الأكواد `bad` و`good` اتشغلت فعلاً في عملية منفصلة معزولة (`python -I -X utf8`، temp dir، بيئة محدودة، timeout 10 ثواني)، والرسايل اتنسخت من آخر سطر استثناء في stderr الحقيقي، وإصدار بايثون (3.14.7) ظاهر في الصفحة.
- **الملفات:** `data/error_examples/*.json` (38)، `tools/errors.py` (توليد + `--check`)، `assets/errors/errors.json` (المولّد: الرسايل + إصدار بايثون + 38 سجل)، `content/errors/_index.md`، `layouts/errors/list.html`، `assets/js/errors.js`، `assets/css/site.css` (بلوك `.errors*` + responsive 720 + طباعة)، `layouts/_partials/site-scripts.html` (تحميل `errors.js` لو `.Layout` = `errors`)، `layouts/_partials/footer.html` (لينك «مترجم الأخطاء»)، `i18n/ar.yaml` (مفاتيح `errors*` + `footerErrors`)، `content/lessons/l0/read-error-messages.md` (لينك في «للاستزادة»)، `tools/audit.py` (`check_errors()` في static، `check_errors_pages()` في built، stages `errors`/`errors-ui`، و`data-errors-app` في تصنيف interactive).
- **الأمر والناتج الفعلي:**
  - `python -X utf8 tools\errors.py`: `wrote 38 error examples to assets/errors/errors.json (python 3.14.7, 33773 bytes), messages copied from real output`.
  - `python -X utf8 tools\errors.py --check`: `checked 38 errors, messages match real output on python 3.14.7, fixes ran 38, quiz options 114` و`errors problems: 0`.
  - `hugo --minify --gc`: 209 صفحة، 31 alias، 0 أخطاء (آخر بناء 2.0 ثانية).
  - `python -X utf8 tools\audit.py --fast`: `total problems: 0` (مرحلة `errors` 4.7s، الإجمالي 9.3s).
  - `python -X utf8 tools\audit.py --stage built`: `asset budget checked on 186 pages, limits: css 20 KB, js 12/25 KB, html 25 KB`، `errors page checked: 38 errors, keyboard traceback search, quiz feedback, no-javascript fallback`، `total problems: 0` (errors-ui 3.1s، الإجمالي 106.2s).
  - `python -X utf8 tools\audit.py --full`: `total problems: 0` (56 استثناء كلهم بسبب مكتوب؛ python stage 305.9s، errors 4.6s، errors-ui 4.9s، الإجمالي 434.4s).
  - `python -X utf8 tools\check_lessons.py`: `OK: 99 lessons clean`؛ `check_manifest.py`: `total yaml 99`؛ `check_code_comments.py`: `comment findings: 0`؛ `check_chars.py`: `unexpected symbol hits: 0` و`persian hits: 0`؛ `check_links.py`: `html pages: 187` و`total unique broken: 0` و`total unique missing base: 0`.
  - Playwright ad-hoc بـ سكرين شوت 360 و1280 للصفحة والبحث والكارت بعد الكويز: الصفحة والبحث بيطلعوا صح، واتصلح خطأ `printf` في عدد الأخطاء (`%!d(float64=38)` ← `38` بـ `int $data.count`).
- **نتيجة audit:** 0 مشاكل في `--fast` و`--stage built` و`--full`. الميزانية: HTML صفحة `/errors/` 15.79 كيلوبايت gzip، إجمالي JS للصفحة 6.88 كيلوبايت gzip (main + progress + errors + site) تحت حد 25 كيلوبايت للصفحات التفاعلية، CSS كله 14.86 كيلوبايت gzip تحت حد 20؛ درس `read-error-messages` HTML 11.91 كيلوبايت gzip وJS 5.07 كيلوبايت.
- **الـ commit والـ CI:** `ded2c53` (52 ملف، 2472 إضافة، 3 حذف). الـ CI run `52876544603` خلص بنجاح (build في 4د 48ث + deploy في 9ث، الإجمالي 5د 44ث): مراحل `check_lessons` و`check_manifest` و`check_code_comments` و`check_chars` و`audit --stage static` عدّوا على Python 3.14.4، و`errors.py --check` طبع `ok errors: same content (recorded on python 3.14.7, checked on 3.14.4)` و`checked 38 errors, messages match real output on python 3.14.4, fixes ran 38, quiz options 114`، والـ build طلع 209 صفحة، و`audit --stage built` طبع `errors page checked: 38 errors, keyboard traceback search, quiz feedback, no-javascript fallback` و`total problems: 0`. الموقع الحي بعد النشر اتأكد منه: `https://black0x80.github.io/from-zero-to-code/errors/` رجع 200 وفيه `data-errors-app` و`<noscript>` و38 كارت وسكربت `errors` وإصدار Python مكتوب.
- **اللي ماتجربش:** قارئ شاشة حقيقي (NVDA/JAWS) للبحث والكروز والكويز؛ متصفحات غير Chromium؛ موبايل حقيقي؛ مراجعة بشرية لصياغة الـ 38 شرح والاختيارات وترتيب الصعوبة؛ تجربة البحث على Tracebacks حقيقية متنوعة من طلبة (المطابقة اتجربت على Tracebacks مصنوعة في الفحص)؛ اختبار تغيّر رسالة خطأ بين إصدارات بايثون غير 3.14.4/3.14.7.

### الميزة 7: مثال محلول ثم ناقص ثم فاضي

- **اتعمل إيه:** shortcode `{{< fade name="..." />}}` بيعرض 3 مراحل لنفس الفكرة بأرقام مختلفة من `data/fade/<name>.json`: «محلول» بكل خطواته ظاهرة، «ناقص» بخطوتين مخفيتين وزر «اكشف خطوة»، و«فاضي» بكل الخطوات مخفية وزر «اكشف خطوة». كل مرحلة فيها شارة نوع (محلول/ناقص/فاضي) ورقم مرحلة ومشكلة وخطوات مرقمة؛ الزر بيكشف خطوة واحدة كل ضغطة (Enter أو Space أو Click)، وبعد آخر خطوة بيختفي ويتعطل والـ focus بيروح لآخر خطوة، وكل خطوة ظهرت بتتعلن في `role="status"` `aria-live="polite"`. الزر مخفي في HTML وبيظهره الـ JS بعد ما يخبي الخطوات، فبدون JS كل الخطوات ظاهرة والزر مش موجود مع `<noscript>` بيوضح ده. 10 أمثلة في 10 دروس مطلوبة: Induction (`induction-sum`)، Combinatorics (`combinatorics-perm`)، Probability (`probability-bag`)، Recursion (`recursion-factorial`)، DP (`dp-fib`)، Binary Search (`binary-search-trace`)، Big O (`big-o-growth`)، Modular Arithmetic (`modular-exponentiation`)، Graphs (`graphs-bfs`)، Matrices (`matrices-multiply`). وكل مثال فيه `verify` بايثون بيتنفذ فعلاً ويتأكد من كل الأرقام (30 مرحلة، 127 خطوة، 20 مرحلة فيها كشف، 77 قيمة مفتاحية متأكد إنها موجودة حرفيًا في نص المرحلة).
- **الملفات:** `data/fade/*.json` (10)، `tools/fade.py` (تحقق + تشغيل verify)، `layouts/_shortcodes/fade.html`، `assets/js/fade.js`، `layouts/_partials/site-scripts.html` (تحميل `fade.js` لو `.Content` فيه `data-fade`)، `assets/css/site.css` (بلوك `.fade*` + responsive 720 + طباعة)، `i18n/ar.yaml` (7 مفاتيح `fade*`)، 10 ملفات دروس (`content/lessons/{l2/induction,l2/combinatorics,l2/probability,l1/recursion,l4/dp-1d,l4/linear-and-binary-search,l4/big-o,l2/number-theory-modular,l2/graph-theory,l2/matrices}.md`)، `tools/audit.py` (`check_fade()` في static، `check_fade_pages()` في built، stages `fade`/`fade-ui`، و`data-fade` في تصنيف الصفحات الثقيلة للميزانية).
- **الأمر والناتج الفعلي:**
  - `python -X utf8 tools\fade.py`: `checked 10 fade examples, 30 stages, 127 steps, 20 reveal stages, 77 checked values, verify scripts ran 10, used in 10 lessons` و`fade problems: 0`.
  - `hugo --minify --gc`: 209 صفحات، 31 alias، Total in 4244 ms.
  - `python -X utf8 tools\audit.py --fast`: `total problems: 0` (مرحلة `fade` 0.6s، الإجمالي 17.2s).
  - `python -X utf8 tools\audit.py --stage built`: `asset budget checked on 186 pages, limits: css 20 KB, js 12/25 KB, html 25 KB`، `fade pages checked: 10 pages, 10 examples, keyboard reveal at 360px and 1280px, fallback without javascript`، `total problems: 0` (fade-ui 13.1s، الإجمالي 142.7s).
  - `python -X utf8 tools\audit.py --full`: `total problems: 0` (56 استثناء كلهم بسبب مكتوب؛ python 319.2s، fade 0.5s، fade-ui 13.5s، الإجمالي 455.4s).
  - `python -X utf8 tools\check_lessons.py`: `OK: 99 lessons clean`؛ `check_manifest.py`: `total yaml 99`؛ `check_code_comments.py`: `comment findings: 0`؛ `check_chars.py`: `unexpected symbol hits: 0` و`persian hits: 0`؛ `check_links.py`: `html pages: 187` و`total unique broken: 0` و`total unique missing base: 0`.
  - Playwright ad-hoc بـ سكرين شوت 360 و1280 للمثال قبل/بعد الكشف وبدون JS: الشكل والشارة والزر والخطوات ظهرت صح.
- **نتيجة audit:** 0 مشاكل في `--fast` و`--stage built` و`--full`. الميزانية: كل الدروس العشرة HTML بين 12.50 و19.50 كيلوبايت gzip (تحت 25)، CSS 15.12 كيلوبايت gzip (تحت 20)، JS بين 5.62 و14.79 كيلوبايت gzip (تحت حد 25 للصفحات الثقيلة)؛ `fade.js` لوحده 0.55 كيلوبايت gzip.
- **الـ commit والـ CI:** `a3ccc60` (30 ملف، 1542 إضافة، 2 حذف). الـ CI run `52879872527` خلص بنجاح (build في 4د 57ث + deploy في 11ث، الإجمالي 5د 25ث): مراحل `check_lessons` و`check_manifest` و`check_code_comments` و`check_chars` عدّوا (`OK: 99 lessons clean`، `total yaml 99`، `comment findings: 0`، `unexpected symbol hits: 0`، `persian hits: 0`)، و`audit --stage static` طبع `checked 10 fade examples, 30 stages, 127 steps, 20 reveal stages, 77 checked values, verify scripts ran 10, used in 10 lessons` و`total problems: 0`، و`check_links` طبع `html pages: 187` و`total unique broken: 0` و`total unique missing base: 0`، و`audit --stage built` طبع `fade pages checked: 10 pages, 10 examples, keyboard reveal at 360px and 1280px, fallback without javascript` و`total problems: 0`. الموقع الحي بعد النشر اتأكد منه: الدروس العشرة كلها رجعت 200 وفيها `data-fade-id` الصح وسكربت `fade` و`<noscript>` وزر الكشف المخفي.
- **اللي ماتجربش:** قارئ شاشة حقيقي (NVDA/JAWS) للكشف والإعلان؛ متصفحات غير Chromium؛ موبايل حقيقي؛ مراجعة بشرية لصياغة خطوات الـ 10 أمثلة وترتيب الصعوبة؛ تجربة الطباعة بالـ JS (الخطوات المخفية هتفضل مخفية والزر مخفي)؛ تجربة زر الكشف باللمس على موبايل حقيقي.
