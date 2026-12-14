---
title: "Git من غير خوف"
level: "L6"
weight: 1
date: 2026-12-09
tags: ["tools"]
description: "Git مش أوامر بتحفظها. هو تاريخ بيحفظ كل نسخة من شغلك، عشان ترجع لأي نقطة، وتشتغل مع غيرك من غير ما تدوس على شغل حد."
reviewed: false
---

{{< learn >}}
- تفهم إيه اللي Git بيحفظه فعلاً.
- تعمل commit وbranch وmerge من غير خوف.
- تفهم إيه اللي بيحصل لما تحصل مشكلة.
- تعرف متى تستخدم كل أمر.
{{< /learn >}}

{{< prereq >}}
مفيش. أول درس في المستوى.
{{< /prereq >}}

## المشكلة

بتعدّل في ملف، بتحفظ نسخة `project_final_v2`, `project_final_v3`, `project_final_LAST`. بعد أسبوع، مش عارف أي نسخة فيها الحل الصح.

ولو حد تاني بيشتغل معاك، بتبعتوا الملفات على واتساب، وكل واحد بيعدّل، وفي الآخر مش عارفين مين ضاف إيه.

## محاولتك الأولى

بتعمل نسخة احتياطية من الفولدر كله كل يوم. شغال، بس كل نسخة بتاخد مساحة، ومفيش طريقة تعرف الفرق بينهم غير إنك تفتح وتقارن.

Git بيحل ده: بيحفظ التغييرات بس، وبيعرفك إيه اللي اتغير، وإمتى، وليه.

## التشبيه

تخيل إنك بتكتب مذكرات. كل يوم بتكتب صفحة جديدة، وبتحط تاريخ. لو غلطت، بتمزق الصفحة وبتكتب غيرها.

Git زي كده، بس أذكى: بيحفظ كل التغييرات، وممكن ترجع لأي يوم. وكمان بيسمح لكل واحد يكتب في دفتر منفصل، وبعدين تدمجوا الدفاتر.

**فين التشبيه بيقف؟** المذكرات خط واحد. Git فيه فروع (branches)، يعني أكتر من قصة بتتكتب في نفس الوقت.

## الرسمة

```text
Working Directory      Staging Area       Repository
   (ملفاتك)            (اللي هيتحفظ)       (التاريخ)

  git add              git commit
     ──────────────────────────────>

  تعديل ملف  →  git add  →  git commit  →  نسخة محفوظة

تاريخ الـ commits:

  A ← B ← C ← D ← E
              ↑
            main

  فرع تاني:

  A ← B ← C ← D ← E    (main)
           \
            F ← G      (feature)
```

## التتبع بالإيد

**الإعداد الأول (مرة واحدة):**

```bash
git config --global user.name "اسمك"
git config --global user.email "your@email.com"
git config --global init.defaultBranch main
```

**دورة يومية:**

```bash
git status
git add file.py
git add .
git commit -m "وصف التغيير"
git log --oneline
```

| الأمر | بيعمل إيه |
|---|---|
| `git status` | إيه اللي اتغير ومستني |
| `git add file.py` | حط الملف في الـ Staging |
| `git add .` | حط كل التعديلات |
| `git commit -m` | احفظ النسخة |
| `git log --oneline` | شوف التاريخ مختصر |

**الفروع:**

```bash
git switch -c feature/login
git switch main
git merge feature/login
git branch -d feature/login
```

| الأمر | بيعمل إيه |
|---|---|
| `git switch -c` | اعمل فرع جديد وروح له |
| `git switch main` | ارجع لـ main |
| `git merge feature/login` | دمج الفرع في اللي إنت فيه |
| `git branch -d` | امسح الفرع بعد الدمج |

**الرجوع (الأهم):**

```bash
git restore file.py
git restore --staged file.py
git revert <commit>
git reset --hard <commit>
```

| الأمر | بيعمل إيه |
|---|---|
| `git restore file.py` | ارجع تعديلات ملف (قبل add) |
| `git restore --staged` | شيله من الـ Staging بس |
| `git revert` | commit جديد بيلغي commit قديم |
| `git reset --hard` | ارجع لنسخة (خطر: بيمسح تعديلات) |

`revert` آمن للفريق لأنه بيضيف commit جديد. `reset --hard` بيمسح التعديلات، ولو اتعمل على فرع مشترك، بيبوّظ شغل الناس.

**حل التعارض (Conflict):**

```text
1. git merge feature
2. لو فيه تعارض، Git بيعلّم الملف:

   <<<<<<< HEAD
   سطر من main
   =======
   سطر من feature
   >>>>>>> feature

3. عدّل الملف، واختار السطر الصح (أو الاتنين).
4. git add file
5. git commit
```

## المعنى العلمي

**Git بيحفظ Snapshots مش Diffs.** كل commit بيحتوي على شجرة كاملة من الملفات. المساحة مش مشكلة لأن الملفات المتطابقة بتتشارك (Content-Addressable Storage).

**كل commit ليه هوية:** SHA-1 (أو SHA-256) من المحتوى. لو غيّرت حاجة، الهوية بتتغير. عشان كده Git آمن ضد التغيير الخفي.

**المناطق التلاتة:**

| المنطقة | إيه فيها |
|---|---|
| Working Directory | الملفات اللي بتعدّلها |
| Staging Area (Index) | اللي هيخش في الـ commit الجاي |
| Repository | التاريخ كامل (.git) |

**الـ Branch مؤشر، مش نسخة.** فرع `feature` هو مؤشر لـ commit. لما تعمل commit جديد، المؤشر بيتحرك. عشان كده الفروع رخيصة جداً.

**الـ HEAD:** مؤشر للمكان اللي إنت فيه. عشان كده `git checkout` (أو `git switch`) بتغيّر الـ HEAD.

**Fast-forward vs Merge Commit:**

```text
Fast-forward: الفرع متفرعش، فـ main بيقفز للأمام
  A ← B ← C   (main)
          ↑
        feature

Merge commit: الفرع اتفرع، فبيتعمل commit دمج
  A ← B ← C ← M  (main)
        \     /
         D ← E   (feature)
```

{{< warning title="غلطة شائعة: reset --hard على فرع مشترك" >}}
`git reset --hard` بيمسح التعديلات من الـ Working Directory، وبيرجّع الفرع لـ commit قديم. لو عملته على فرع مشترك، وبعدين عملت push (بقوة)، بتدوس على شغل الناس.

الحل: على الفروع المشتركة، استخدم `git revert`. بيعمل commit جديد بيلغي القديم، والتاريخ بيفضل موجود.

ولو عملت `reset --hard` بالغلط، تقدر ترجع بـ `git reflog` (بيسجل كل حركة) و`git reset --hard <hash>`.

القاعدة: `revert` للفريق، `reset` لفرعك المحلي بس قبل الـ push.
{{< /warning >}}

## كود

```python
import subprocess


def run(args, cwd="."):
    result = subprocess.run(
        ["git"] + args, cwd=cwd, capture_output=True, text=True
    )
    return result.returncode, result.stdout.strip(), result.stderr.strip()


def show_status(cwd="."):
    code, out, err = run(["status", "--short"], cwd)
    print("الحالة:", out or "نضيف")
    return code == 0


def show_log(cwd=".", limit=5):
    code, out, err = run(["log", f"-{limit}", "--oneline"], cwd)
    for line in out.splitlines():
        print(line)


def commit_all(message, cwd="."):
    run(["add", "-A"], cwd)
    code, out, err = run(["commit", "-m", message], cwd)
    if code != 0:
        print("مفيش حاجة تتحفظ:", err.splitlines()[0] if err else "")
        return False
    print("اتحفظ:", message)
    return True


def create_branch(name, cwd="."):
    code, out, err = run(["switch", "-c", name], cwd)
    print("فرع جديد:", name if code == 0 else err)
    return code == 0


def list_branches(cwd="."):
    code, out, err = run(["branch", "--format=%(refname:short)"], cwd)
    for branch in out.splitlines():
        print(" -", branch)


show_status()
show_log()
list_branches()
```

`run` بتلف حوالين أوامر Git وبترجع النتيجة. الفكرة إنك تقدر تعمل سكربتات بتشتغل على الريبو، زي فحص قبل النشر.

`commit_all` بيضيف كل حاجة ويحفظ. لو مفيش تعديلات، Git بيرجع خطأ، والسكربت بيتعامل معاه بدل ما يقع.

## التعقيد

| العملية | التعقيد |
|---|---|
| commit | O(الملفات المتغيرة) |
| branch | O(1) |
| switch | O(الملفات المتغيرة) |
| merge (بدون تعارض) | O(التغييرات) |
| clone | O(حجم التاريخ) |

الـ clone بيكبر مع التاريخ. عشان كده الريبوهات الكبيرة بتستخدم shallow clone (`--depth 1`).

## تمارين

**سهل:** اعمل ريبو، وحفظ 3 commits، وارجع لـ commit الأول بـ `git checkout`.

**متوسط:** اعمل فرعين، عدّل نفس السطر في الاتنين، واعمل merge وحل التعارض.

**تحدي:** اعمل `reset --hard` بالغلط، وارجع بالـ `reflog`.

{{< solution >}}

**سهل:** ريبو، 3 commits، والرجوع للأول.

```python
import subprocess
import tempfile
import shutil
from pathlib import Path


root = Path(tempfile.gettempdir()) / "git_demo_first"
if root.exists():
    shutil.rmtree(root)
root.mkdir()


def run(args):
    result = subprocess.run(
        ["git"] + args,
        cwd=str(root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return result.returncode, result.stdout.strip(), result.stderr.strip()


run(["init", "-b", "main"])
run(["config", "user.name", "demo"])
run(["config", "user.email", "demo@example.com"])

for index, text in enumerate(["first", "second", "third"], start=1):
    (root / "notes.txt").write_text(text + "\n", encoding="utf-8")
    run(["add", "-A"])
    run(["commit", "-m", f"commit {index}"])

code, out, err = run(["log", "--oneline"])
print("log:")
print(out)

first = out.splitlines()[-1].split()[0]
code, out, err = run(["checkout", first, "--", "notes.txt"])
print("checkout", code, err)
print("content now:", (root / "notes.txt").read_text(encoding="utf-8").strip())
```

الناتج:
```text
log:
e5cdad4 commit 3
3cdb1cb commit 2
f49bfcd commit 1
checkout 0
content now: first
```

**التحقق:** الـ `log` بيعرض 3 commits، الأحدث فوق. آخر سطر هو الأول (`f49bfcd`). بعد `checkout f49bfcd -- notes.txt`، الملف رجع لـ `first`.

**`git log --oneline`** بيعرض commit في كل سطر: hash مختصر + الرسالة. الـ hash الكامل 40 حرف، والمختصر 7 بيكفي للتمييز.

**`checkout <hash> -- <file>`** بترجّع **ملف واحد** من commit قديم، من غير ما تغيّر الفرع الحالي. ده مختلف عن `git checkout <hash>` اللي بتنقلك لـ `detached HEAD`.

**الفرق بين `checkout` و`switch` و`restore`:** Git 2.23 قسّم `checkout` (اللي كانت بتعمل 3 حاجات) لأمرين:

| الأمر | بيعمل إيه |
|---|---|
| `switch` | يغيّر الفرع |
| `restore` | يرجّع ملف |
| `checkout` | الاتنين (قديم، لسه شغال) |

`git restore --source=<hash> notes.txt` هي النسخة الحديثة من الأمر اللي فوق.

**`detached HEAD`:** لو عملت `git checkout f49bfcd` من غير اسم ملف، إنت مش على فرع. أي commit جديد هيتعمل هيضيع لو مشيت، لأن مفيش فرع بيشاور عليه. `git switch -` بترجعك.

**متوسط:** فرعين، تعديل نفس السطر، و`merge` مع تعارض.

```python
import subprocess
import tempfile
import shutil
from pathlib import Path


root = Path(tempfile.gettempdir()) / "git_demo_merge"
if root.exists():
    shutil.rmtree(root)
root.mkdir()


def run(args):
    result = subprocess.run(
        ["git"] + args,
        cwd=str(root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return result.returncode, result.stdout.strip(), result.stderr.strip()


run(["init", "-b", "main"])
run(["config", "user.name", "demo"])
run(["config", "user.email", "demo@example.com"])

(root / "shared.txt").write_text("line1\nline2\nline3\n", encoding="utf-8")
run(["add", "-A"])
run(["commit", "-m", "base"])

run(["switch", "-c", "feature-a"])
(root / "shared.txt").write_text("line1\nA wins\nline3\n", encoding="utf-8")
run(["commit", "-am", "a change"])

run(["switch", "main"])
(root / "shared.txt").write_text("line1\nB wins\nline3\n", encoding="utf-8")
run(["commit", "-am", "b change"])

code, out, err = run(["merge", "feature-a"])
print("merge code", code)
print("stdout", out)
print("stderr", err)
print("--- conflicted file ---")
print((root / "shared.txt").read_text(encoding="utf-8"))
print("status", run(["status", "--short"])[1])
print("unmerged", run(["diff", "--name-only", "--diff-filter=U"])[1])
```

الناتج:
```text
merge code 1
stdout Auto-merging shared.txt
CONFLICT (content): Merge conflict in shared.txt
Automatic merge failed; fix conflicts and then commit the result.
stderr 
--- conflicted file ---
line1
<<<<<<< HEAD
B wins
=======
A wins
>>>>>>> feature-a
line3

status UU shared.txt
unmerged shared.txt
```

**`merge code 1`** معناه فشل. **`UU`** في `git status --short` معناها `Unmerged, both modified`.

**إزاي تقرا التعارض:**

```text
<<<<<<< HEAD
B wins          ← نسخة الفرع الحالي (main)
=======
A wins          ← نسخة الفرع اللي بتدمجه (feature-a)
>>>>>>> feature-a
```

**الحل:** تختار نسخة، أو تدمجهم، أو تكتب حاجة تالتة. بعد التعديل:

```python
(root / "shared.txt").write_text("line1\nA wins\nline3\n", encoding="utf-8")
run(["add", "shared.txt"])
code, out, err = run(["commit", "-m", "merge feature-a"])
print("commit", code, out)
```

**مهم:** `git add` بعد الحل هي اللي بتقول لـ Git «التعارض اتحل». من غيرها، `commit` هيرفض.

**`git merge --abort`** بترجع كل حاجة زي ما كانت قبل الـ merge. مفيدة لو التعارض كبير ومحتاج تبدأ من جديد.

**ليه التعارض حصل؟** Git بيقدر يدمج التعديلات في أسطر مختلفة تلقائياً. لما الفرعين عدّلوا **نفس السطر**، مفيش قرار آلي صح، فبيرفع التعارض.

**`merge` مقابل `rebase`:** `rebase` بتعيد تطبيق commits الفرع فوق `main`، فبتدي تاريخ خطي. بس بتحرّف الـ hashes، وده خطر لو الفرع مشترك مع حد تاني.

**تحدي:** `reset --hard` بالغلط، والرجوع بالـ `reflog`.

```python
import subprocess
import tempfile
import shutil
from pathlib import Path


root = Path(tempfile.gettempdir()) / "git_demo_reflog"
if root.exists():
    shutil.rmtree(root)
root.mkdir()


def run(args):
    result = subprocess.run(
        ["git"] + args,
        cwd=str(root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return result.returncode, result.stdout.strip(), result.stderr.strip()


run(["init", "-b", "main"])
run(["config", "user.name", "demo"])
run(["config", "user.email", "demo@example.com"])

for index in range(1, 4):
    (root / "data.txt").write_text(f"version {index}\n", encoding="utf-8")
    run(["add", "-A"])
    run(["commit", "-m", f"v{index}"])

print("before reset:")
print(run(["log", "--oneline"])[1])

run(["reset", "--hard", "HEAD~2"])
print("after reset:")
print(run(["log", "--oneline"])[1])
print("file now:", (root / "data.txt").read_text(encoding="utf-8").strip())

code, out, err = run(["reflog"])
print("reflog:")
print(out)
```

الناتج:
```text
before reset:
9748575 v3
d107adc v2
0bceb4c v1
after reset:
0bceb4c v1
file now: version 1
reflog:
0bceb4c HEAD@{0}: reset: moving to HEAD~2
9748575 HEAD@{1}: commit: v3
d107adc HEAD@{2}: commit: v2
0bceb4c HEAD@{3}: commit (initial): v1
```

**الـ `reset --hard HEAD~2` مسح `v3` و`v2` من التاريخ، ورجّع الملف لـ `version 1`.** الـ commits لسه موجودة في الـ object database، بس مفيش فرع بيشاور عليها.

**الاسترجاع:**

```python
code, out, err = run(["reset", "--hard", "d107adc"])
print("restore code", code)
print("log after restore:")
print(run(["log", "--oneline"])[1])
print("file now:", (root / "data.txt").read_text(encoding="utf-8").strip())
```

الناتج:
```text
restore code 0
log after restore:
d107adc v2
0bceb4c v1
file now: version 2
```

**رجعت `v2` بالـ hash اللي كان في الـ `reflog`.** لو عايز `v3` كمان، `reset --hard 9748575`.

**`reflog` بيحتفظ بكل حركة لـ HEAD لمدة 90 يوم افتراضياً.** ده شبكة الأمان الحقيقية في Git، مش الـ `log`.

**الفرق بين `reset` و`revert`:**

| | `reset --hard` | `revert` |
|---|---|---|
| بيمسح التاريخ | أيوه | لأ |
| آمن على فرع مشترك | لأ | أيوه |
| بيعمل commit جديد | لأ | أيوه |

**`revert` هي الصح على `main`.** `reset --hard` على فرع حد تاني شغال عليه = كارثة، لأن الـ hashes اللي عنده مش هتلاقيها.

**`reflog` مش موجود في الـ remote.** لو الكمبيوتر اتحرق، الـ `reflog` راح. الـ `push` هو النسخ الاحتياطي الحقيقي.

**فخ:** `reset --hard` بيمسح التعديلات **غير المحفوظة** كمان، مش الـ commits بس. لو عندك شغل مش متعمله commit، راح خلاص. `git stash` قبل أي `reset` هي عادة جيدة.

**`git fsck --lost-found`** أداة أخيرة: بتلاقي الـ commits اليتيمة لو الـ `reflog` اتمسح.

{{< /solution >}}

## بنستخدمه فين في الشغل

- كل مشروع برمجي محترم.
- التعاون في الفريق.
- مراجعة التغييرات قبل النشر.
- تتبع الأخطاء (مين غيّر السطر ده؟).
- إدارة الإصدارات (Tags، Releases).
- الأتمتة (CI/CD بيقرا من Git).

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه بنعمل commits صغيرة بدل commit واحد كبير؟ لأن كل commit بيبقى نقطة رجوع. لو حصل باج، تقدر ترجع لآخر نسخة شغالة. وكمان الـ review بيبقى أسهل: تعديل 20 سطر بيتقرا، تعديل 2000 سطر بيتخطى. الـ commit الصغير بيدي تاريخ مفهوم.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">git add بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gb1" value="1"><span>بيحفظ النسخة</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gb1" value="2"><span>بيحط التعديلات في الـ Staging</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gb1" value="3"><span>بيعمل فرع</span></label>
</div>
<p class="quiz__explain">الـ commit بعدها.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">الـ Branch في Git هو؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gb2" value="1"><span>مؤشر لـ commit</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gb2" value="2"><span>نسخة كاملة من الفولدر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gb2" value="3"><span>سيرفر خارجي</span></label>
</div>
<p class="quiz__explain">عشان كده رخيص.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">على فرع مشترك، الصح للرجوع؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gb3" value="1"><span>reset --hard</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gb3" value="2"><span>مسح الفولدر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gb3" value="3"><span>revert</span></label>
</div>
<p class="quiz__explain">بيضيف commit عكسي.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">التعارض (Conflict) بيحصل إمتى؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gb4" value="1"><span>مع كل merge</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gb4" value="2"><span>لما فرعين يعدّلوا نفس السطر</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gb4" value="3"><span>لما النت يقطع</span></label>
</div>
<p class="quiz__explain">مش كل merge فيه تعارض.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">reflog بيفيد في إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="gb5" value="1"><span>الرجوع بعد reset غلط</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="gb5" value="2"><span>تسريع Git</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="gb5" value="3"><span>مسح الفروع</span></label>
</div>
<p class="quiz__explain">بيسجل كل حركة.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: ريبو نضيف" >}}
اعمل ريبو Git من الصفر لمشروع صغير.

**معايير النجاح:**
- 10 commits صغيرة بوصف واضح.
- فرعين، وmerge بينهم.
- تعارض واحد اتحل.
- `.gitignore` بيستثني الملفات المؤقتة.
- README يشرح المشروع.
- تاريخ نظيف بدون commits زي «fix» أو «update».

**تحدي إضافي:** جرّب `git rebase` على فرعك المحلي، واعمل squash لـ 3 commits.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** إيه الفرق بين `git merge` و`git rebase`؟

**الإجابة:** `merge` بيحافظ على التاريخ زي ما هو، وبيعمل commit دمج لو فيه تفرع. `rebase` بياخد commits فرعك ويحطها فوق آخر commit في الفرع التاني، فالتاريخ بيبقى خط مستقيم.

اللي بيفرّقك: إنك تذكر إن `rebase` بيعيد كتابة التاريخ، فممنوع على فرع مشترك (لأنه بيغيّر الـ hashes). `merge` آمن على المشترك. `rebase` ممتاز لتنضيف فرعك المحلي قبل الدمج.
{{< /interview >}}

{{< summary >}}
- Git بيحفظ snapshots كاملة، مش diffs.
- Branch مؤشر رخيص، مش نسخة.
- add للـ Staging، commit للتاريخ.
- revert للفريق، reset لفرعك بس.
{{< /summary >}}

{{< again >}}
تخيل إنك بتحفظ نسخة من شغلك كل شوية، وكل نسخة ليها وصف. لو غلطت، بترجع. لو عايز تجرب فكرة، بتعمل فرع. لو عجبتك، بتدمجها. Git كده: تاريخ آمن بيسمح بالتجربة.
{{< /again >}}

{{< grandma >}}
زي ما تحفظ صور الأولاد في ألبوم، وكل صورة ليها تاريخ. لو عايز تشوف صورة زمان، بتلاقيها. Git ألبوم شغلك، بس بيحفظ كل تعديل.
{{< /grandma >}}

## للاستزادة

روابط عامة للتوسع، مش مصادر نقل منها الدرس.

- [Pro Git](https://git-scm.com/book/en/v2) — Git من الأول
- [GitHub Docs](https://docs.github.com/en) — GitHub والـ PRs
