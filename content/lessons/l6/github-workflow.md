---
title: "GitHub وشغل الفريق"
level: "L6"
weight: 2
date: 2026-07-03
tags: ["tools"]
description: "GitHub مش بس مكان تحفظ فيه كودك. هو المكان اللي بيفريق بيشتغل فيه: فروع، مراجعة، اختبارات آلية، وتوثيق."
---

{{< learn >}}
- تفهم Pull Request كعملية مش بس زر.
- تعرف إزاي تكتب وصف PR بيتقرا.
- تفهم دور الـ CI والمراجعة.
- تعرف تتعامل مع تعليقات المراجعة من غير ما تزعل.
{{< /learn >}}

{{< prereq >}}
درس Git من غير خوف.
{{< /prereq >}}

## المشكلة

إنت وزميلك شغالين على نفس المشروع. كل واحد بيعمل commits. لما تيجوا تدمجوا، بيحصل تعارض، ومحدش عارف مين غيّر إيه، ولا ليه.

المشكلة مش تقنية بحتة. المشكلة إن فيه شغل بيتنقل من غير سياق: ليه التغيير ده؟ إيه اللي اتجرب؟ إيه اللي ناقص؟

## محاولتك الأولى

بتعمل push مباشر على `main`. شغال، لحد ما تكسر حاجة، والباقي مش عارفين مين السبب.

الـ Pull Request بيحل ده: كل تغيير بيعدي على مراجعة واختبار قبل ما يوصل للفرع الرئيسي.

## التشبيه

تخيل إنك في مطبخ كبير. الطباخ بيجهز الطبق، وبعدها بيديه لشيف تاني يتذوق قبل ما يطلع للعميل.

الشيف التاني مش بيرفض الطبق كشخص. بيقول «فيه ملح زيادة» أو «التقديم محتاج تحسين». الكود كده: المراجعة بتحسّن الشغل، مش بتحكم على الشخص.

**فين التشبيه بيقف؟** الطبخ بيتذوق في ثواني. المراجعة ممكن تاخد يومين، وبتعتمد على توفر الفريق.

## الرسمة

```text
دورة الـ Pull Request:

  main ──●──────────────●──────────●───>
          \            /          /
           ●──●──●────●          /     (feature branch)
                       \        /
                        ●──●───●       (branch تاني)

1. branch من main
2. commits
3. push
4. Pull Request (وصف + مراجعين)
5. CI (اختبارات آلية)
6. مراجعة بشرية
7. Merge
8. حذف الفرع
```

## التتبع بالإيد

**خطوات عملية:**

```bash
git switch main
git pull
git switch -c feature/search
git add .
git commit -m "أضف بحث بالاسم"
git push -u origin feature/search
```

بين `switch` و`push` بيبقى فيه شغل: بتكتب الكود، بتراجع، وبتحفظه في commits صغيرة.

بعد كده، GitHub بيعرض «Compare & pull request». بتكتب الوصف، بتحط مراجعين، وبتفتح PR.

**هيكل وصف PR:**

```text
## إيه اللي بيتغير
أضفت بحث بالاسم في صفحة المنتجات.

## ليه
المستخدمين بيدوروا بالاسم، ومكانوش قادرين.

## إزاي
- دالة search_by_name في products.py
- endpoint /api/products?q=
- اختبارات للحالة الفارغة وللبحث الجزئي

## إيه اللي اتجرب
- unit tests: كلها نجحت
- جربت يدوياً على 100 منتج

## ملاحظات
مش هنضيف بحث بالوصف دلوقتي. ده PR منفصل.
```

**إيه اللي المراجع بيدور عليه؟**

| البند | السؤال |
|---|---|
| الهدف | التغيير واضح ومحدود؟ |
| الصحة | منطق سليم، وحالات حدية مغطاة؟ |
| الاختبارات | فيه اختبارات كافية؟ |
| الأثر | فيه كسر لحاجة تانية؟ |
| الأسلوب | متوافق مع الكود المحيط؟ |
| الأمان | مدخلات محمية، صلاحيات صح؟ |

**التعامل مع التعليقات:**

```text
مراجع: "ممكن تشرح ليه استخدمت loop بدل map؟"
إنت: "عشان محتاج أقف عند أول خطأ، وmap مش بيسمح بده."

مراجع: "فيه حالة لو list فاضية، هيكراش."
إنت: "تمام، هضيف شرط، وأضيف اختبار."
```

القاعدة: الرد على الفكرة، مش على الشخص. لو مش فاهم التعليق، اسأل. لو شايف إن كودك صح، اشرح ليه بأدب.

**الـ CI:**

```text
GitHub Actions بيشغل اختبارات مع كل push.
لو فيه فشل، الـ PR بيبان عليه علامة حمراء.
مفيش merge لحد ما يبقى أخضر.
```

```yaml
name: tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: pytest
```

## المعنى العلمي

**Trunk-Based vs Git Flow:** فرق كبير. Trunk-Based بيعني commits صغيرة على `main` مباشرة (مع فروع قصيرة جداً)، وبيعتمد على CI قوي. Git Flow بيعني فروع طويلة (`develop`، `release`)، ومناسب للإصدارات المتقطعة.

الناس بتختلف. الأهم: الفريق كله يمشي على نفس النمط.

**حجم الـ PR:** PR صغير (أقل من 400 سطر) بيتقرا أسرع، وبيقلل مخاطر الدمج. PR كبير (2000 سطر) بيبقى مراجعة سطحية، وبيفضل مفتوح أسابيع.

**Draft PR:** بتفتحه بدري عشان تجمع رأي، مش للدمج. ده بيمنع المفاجآت في الآخر.

**Protected Branch:** `main` محمي: مفيش push مباشر، لازم PR، ولازم موافقة واختبارات. ده مش تعقيد، ده حماية.

**Squash vs Merge Commit:**

```text
Squash: كل commits الفرع بتتحول لـ commit واحد في main
  الميزة: تاريخ main نضيف
  العيب: بتخسر تفاصيل التطوير

Merge commit: كل commits بتتحفظ + commit دمج
  الميزة: تاريخ كامل
  العيب: main بيبقى مليان commits صغيرة
```

{{< warning title="غلطة شائعة: PR عملاق" >}}
PR فيه 3000 سطر، ومفتوح 3 أسابيع. المراجعين بيبصوا على أول 200 سطر، وبعدها بيقولوا «تمام». النتيجة: باجات بتعدي، وتعارضات بتتراكم.

القاعدة: PR صغير، مركّز على هدف واحد. لو الميزة كبيرة، قسّمها لـ PRs صغيرة متتابعة. لو لسه شغال، افتحه Draft.

وكمان: متخلطش refactor مع ميزة في نفس الـ PR. المراجع مش هيعرف يفصل بينهم، والمراجعة هتبقى سطحية.
{{< /warning >}}

## كود

```python
import json
import urllib.request


def github_request(path, token=None):
    request = urllib.request.Request(f"https://api.github.com{path}")
    request.add_header("Accept", "application/vnd.github+json")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=15) as response:
        return json.loads(response.read())


def summarize_pr(owner, repo, number, token=None):
    data = github_request(f"/repos/{owner}/{repo}/pulls/{number}", token)
    print("العنوان:", data["title"])
    print("الحالة:", data["state"])
    print("من:", data["head"]["ref"], "إلى:", data["base"]["ref"])
    print("تغييرات:", data["changed_files"], "ملف")
    print("إضافات:", data["additions"], "حذف:", data["deletions"])
    return data


def list_open_prs(owner, repo, token=None):
    items = github_request(f"/repos/{owner}/{repo}/pulls?state=open", token)
    for item in items[:10]:
        print(f"#{item['number']}: {item['title']} ({item['user']['login']})")
    return items


def pr_checklist(title, description, changed_files):
    issues = []
    if len(title) < 10:
        issues.append("العنوان قصير أو مش واضح")
    if "##" not in description:
        issues.append("الوصف من غير أقسام")
    if changed_files > 30:
        issues.append("PR كبير، فكر في تقسيمه")
    if not issues:
        print("الوصف جاهز للمراجعة")
    for issue in issues:
        print("-", issue)
    return issues


pr_checklist(
    "أضف بحث بالاسم",
    "## إيه اللي بيتغير\nبحث بالاسم\n## ليه\nمطلوب\n## اختبارات\nنجحت",
    8,
)

pr_checklist("fix", "تم", 45)
```

`github_request` بيستخدم GitHub API من غير مكتبات. لو عندك توكن، بيمرر في الهيدر.

`pr_checklist` بتفحص أساسيات الـ PR قبل ما تبعته. الفكرة: فحص آلي لأشياء بسيطة، مش بديل عن المراجعة البشرية.

## التعقيد

| النشاط | الوقت التقريبي |
|---|---|
| مراجعة PR صغير (200 سطر) | 15-30 دقيقة |
| مراجعة PR كبير (2000 سطر) | ساعات، وبجودة أقل |
| CI (اختبارات) | 2-15 دقيقة |
| وقت انتظار المراجعة | ساعات إلى أيام |

## تمارين

**سهل:** افتح PR في ريبو تجريبي، واكتب وصف بالأقسام الستة.

**متوسط:** اعمل PR فيه تعليق مراجعة، وعدّل الكود، وحل التعليق.

**تحدي:** أعد ترتيب فريق صغير: احفظوا قواعد الـ PR في `CONTRIBUTING.md`.

## بنستخدمه فين في الشغل

- كل فريق بيستخدم GitHub أو GitLab.
- مراجعة الكود قبل الدمج.
- أتمتة الاختبارات.
- تتبع المهام (Issues).
- إدارة الإصدارات.
- التوثيق (README، Wiki).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه المراجعة بتفشل أحياناً؟ مش لأن الناس مش شاطرة. لأن المراجعة كبيرة، أو الهدف مش واضح، أو مفيش وقت. المراجعة الفعالة بتحتاج PR صغير، ووصف واضح، ومراجع فاهم السياق. لو الثلاثة موجودين، المراجعة بتلاقي باجات حقيقية. لو ناقصين، بتبقى ختم.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">PR صغير أفضل ليه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gw1" value="1"><span>بيبان أحلى</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gw1" value="2"><span>بيتراجع أعمق وبأخطاء أقل</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gw1" value="3"><span>بياخد وقت أقل في الـ CI</span></label>
</div>
<p class="quiz__explain">المراجعة بتبقى جدية.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">Draft PR بيفيد في إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gw2" value="1"><span>جمع رأي بدري من غير دمج</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gw2" value="2"><span>دمج أسرع</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gw2" value="3"><span>تخطي الاختبارات</span></label>
</div>
<p class="quiz__explain">بيقلل المفاجآت.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">Protected Branch بيمنع إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gw3" value="1"><span>الفروع الجديدة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gw3" value="2"><span>الـ commits الصغيرة</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gw3" value="3"><span>push مباشر بدون مراجعة</span></label>
</div>
<p class="quiz__explain">بيحمي الفرع الرئيسي.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">الـ CI بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gw4" value="1"><span>بيراجع الكود بشرياً</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gw4" value="2"><span>بيشغّل اختبارات آلية مع كل push</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gw4" value="3"><span>بيعمل commits</span></label>
</div>
<p class="quiz__explain">Continuous Integration.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">متخلطش refactor مع ميزة في PR ليه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gw5" value="1"><span>المراجعة بتبقى صعبة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gw5" value="2"><span>الـ Git بيرفض</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gw5" value="3"><span>الـ CI بيفشل</span></label>
</div>
<p class="quiz__explain">هدف واحد لكل PR.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: دورة فريق" >}}
اعمل ريبو تجريبي وطبّق دورة فريق كاملة.

**معايير النجاح:**
- `CONTRIBUTING.md` فيه قواعد الـ PR.
- `main` محمي.
- GitHub Actions بيشغّل اختبارات.
- 3 PRs، واحد منهم فيه تعليقات مراجعة اتحلت.
- PR واحد Draft اتحول لـ Ready.
- README يشرح الدورة.

**تحدي إضافي:** ضيف قالب PR (`.github/pull_request_template.md`) وقوالب Issues.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه أهم حاجة في Code Review؟

**الإجابة:** إنه يبقى على هدف واضح، وفي وقت معقول، وبحجم قابل للقراءة. المراجعة مش بس «صح/غلط»، هي نقل معرفة: ليه القرار ده، وإيه اللي مش واضح.

اللي بيفرّقك: إنك تذكر إن المراجعة لازم تفصل بين «لازم يتصلح» و«اقتراح». لو خلطت، الفريق بيحس إن كل تعليق أمر. وتذكر إن الـ PR الصغير بيخلّي المراجعة الفعالة ممكنة.
{{< /interview >}}

{{< summary >}}
- PR = وصف + مراجعة + اختبارات + دمج.
- PR صغير بيتقرا أحسن.
- CI بيمنع كسر الفرع الرئيسي.
- التعليقات على الفكرة، مش على الشخص.
{{< /summary >}}

{{< again >}}
تخيل إنك بتبعت شغل لمديرك قبل ما يطلع للعميل. مش بتبعت كل حاجة مرة واحدة، بتبعت جزء، ويقولك رأيه، وتعدّل. الكود كده: مراجعة قبل الدمج، مش بعده.
{{< /again >}}

{{< grandma >}}
زي ما تدي أكل لحد يقوله إيه رأيه قبل ما تقدمه للضيوف. لو قال «الملح زيادة»، بتظبط. لو قال «تمام»، بتقدم. المراجعة كده.
{{< /grandma >}}
