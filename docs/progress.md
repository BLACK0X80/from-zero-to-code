# تقدم التنفيذ

آخر تحديث: 2026-12-27. المرجع الحاكم: `C:\Users\hacke\Downloads\master-execution-prompt.md` (مش في الريبو).

أول حاجة في أي جلسة: اقرا الملف ده و`git log`، وكمّل من آخر صف مش «خلص».

## الجدول

| البند | الحالة | آخر commit | ملاحظات |
|---|---|---|---|
| المرحلة 0: 0.1 حل تمرين Terry | خلص | `3fa111f` ثم commit المرحلة 0 | `content/lessons/l5/terry-davis-templeos.md` |
| المرحلة 0: 0.2 مصادر Terry | خلص | commit المرحلة 0 | `data/terry_davis.yaml`، الفتح 2026-12-21 |
| المرحلة 0: 0.3 قياس حي + معالجة + ميزانية | خلص | `dbbd760` | القياس الحي بعد النشر اتسجل في `docs/perf.md` |
| المرحلة 0: 0.4 فحوصات ومراجعة | خلص | `dbbd760` | `--fast` و`--stage built` عدّوا؛ `docs/review-needed.md` اتحدث |
| الميزة 1: شاشة تنفيذ الكود (trace) | لسه | — | `tools/trace.py` + shortcode + 12 مثال |
| الميزة 3: Parsons problems | لسه | — | 30 تمرين على L1 وL4 |
| الميزة 6: المراجعة المتباعدة | لسه | — | `/review/` + Leitner 5 صناديق |
| الميزة 10: مترجم رسائل الخطأ | لسه | — | `/errors/` + 30 خطأ + بحث Traceback |
| الميزة 7: مثال محلول ثم ناقص ثم فاضي | لسه | — | shortcode `fade` + 10 دروس |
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
