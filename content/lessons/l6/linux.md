---
title: "Linux للطالب"
level: "L6"
weight: 3
date: 2026-07-05
tags: ["tools"]
description: "Linux مش نظام غريب. هو نفس الأفكار اللي اتعلمتها، بس بالطريقة اللي بيشتغل بيها السيرفرات. لو عرفت 20 أمر، هتقدر تشتغل على أي سيرفر."
---

{{< learn >}}
- تتحرك في نظام الملفات من الـ Terminal.
- تتعامل مع الملفات والصلاحيات.
- تفهم الـ Pipes والـ Redirection.
- تعرف تتصرف لما حاجة تبوظ على سيرفر.
{{< /learn >}}

{{< prereq >}}
درس نظام التشغيل.
{{< /prereq >}}

## المشكلة

بتفتح الـ Terminal، ومش عارف تبدأ منين. كل الدروس بتقول «اكتب الأمر»، ومحدش بيقولك إيه اللي بيحصل.

وفي الشغل، السيرفر بيبقى Linux، ومفيش واجهة. لازم تتكلم مع الجهاز بالأوامر.

## محاولتك الأولى

بتنسخ الأوامر من النت من غير ما تفهمها. شغالة، لحد ما تنسخ أمر `rm -rf` في المكان الغلط.

المشكلة إن نسخ الأوامر بيديك نتيجة، مش فهم. وفهم Linux بسيط: كل حاجة ملف، والأوامر أدوات صغيرة بتتجمع.

## التشبيه

تخيل ورشة نجارة. عندك أدوات: منشار، مطرقة، مسطرة. كل أداة بتعمل حاجة واحدة. لما تجمعهم، بتعمل حاجة كبيرة.

Linux كده: `ls` بتعرض، `grep` بتدوّر، `sort` بترتب. بتوصلهم بـ `|` فبيشتغلوا مع بعض.

**فين التشبيه بيقف؟** الأدوات اليدوية مابتفهمش بعض. أوامر Linux بتتكلم بنصوص، فالتوصيل سهل.

## الرسمة

```text
شجرة الملفات:

  /
  ├── etc      (إعدادات النظام)
  ├── home     (ملفات المستخدمين)
  │   └── ahmed
  │       ├── projects
  │       └── notes.txt
  ├── var      (بيانات متغيرة: logs)
  ├── usr      (البرامج)
  ├── tmp      (مؤقت)
  └── proc     (معلومات النظام)

المسارات:
  /home/ahmed/notes.txt   (مطلق، من الجذر)
  notes.txt               (نسبي، من مكانك)
  ~/notes.txt             (من البيت)
  ../notes.txt            (من الفولدر الأعلى)
```

## التتبع بالإيد

**التنقل:**

```bash
pwd
ls
ls -la
cd projects
cd ..
cd ~
```

| الأمر | بيعمل إيه |
|---|---|
| `pwd` | أنا فين دلوقتي |
| `ls` | إيه الموجود في المكان ده |
| `ls -la` | كله، بتفاصيل وصلاحيات |
| `cd projects` | ادخل فولدر |
| `cd ..` | اطلع فولدر لفوق |
| `cd ~` | روح لفولدر البيت |

**الملفات:**

```bash
touch notes.txt
mkdir -p a/b/c
cp file.txt copy.txt
mv file.txt dir/
rm file.txt
cat file.txt
less file.txt
head -5 file.txt
tail -5 file.txt
```

| الأمر | بيعمل إيه |
|---|---|
| `touch` | اعمل ملف فاضي |
| `mkdir -p` | اعمل فولدرات متداخلة في مرة |
| `cp` | انسخ |
| `mv` | انقل (أو غيّر الاسم) |
| `rm` | امسح |
| `cat` | اطبع المحتوى |
| `less` | اقرا بصفحات |
| `head -5` | أول 5 سطور |
| `tail -5` | آخر 5 سطور |

**البحث:**

```bash
grep "keyword" file.txt
grep -r "keyword" .
find . -name "*.py"
which python
```

| الأمر | بيعمل إيه |
|---|---|
| `grep "keyword" file` | دوّر في ملف |
| `grep -r "keyword" .` | دوّر في فولدر بكل اللي جواه |
| `find . -name "*.py"` | لاقي ملفات بالاسم |
| `which python` | فين البرنامج ده متسطّب |

**الصلاحيات:**

```bash
ls -l
chmod +x script.sh
chmod 644 file.txt
chown ahmed:users file
```

الـ `ls -l` بيرجع سطر شكله كده:

```text
-rw-r--r--  1 ahmed users  1024 Jun 1 notes.txt
```

وقراية السطر:

| الجزء | معناه |
|---|---|
| الحرف الأول | نوع الحاجة: `-` ملف، `d` فولدر |
| `rw-` | صلاحيات المالك: قراية وكتابة |
| `r--` | صلاحيات المجموعة: قراية بس |
| `r--` | صلاحيات الباقي: قراية بس |

| الأمر | بيعمل إيه |
|---|---|
| `chmod +x` | خليه قابل للتنفيذ |
| `chmod 644` | المالك يقرا ويكتب، والباقي يقرا بس |
| `chown` | غيّر المالك |

**التوصيل:**

```bash
ls | grep ".py"
cat file | sort | uniq
ps aux | grep python
ls > files.txt
echo "text" >> log.txt
```

| الأمر | بيعمل إيه |
|---|---|
| `ls \| grep` | فلتر الخارج |
| `cat \| sort \| uniq` | رتّب وشيل المكرر |
| `ps aux \| grep` | لاقي عملية بالاسم |
| `>` | اكتب في ملف (بيمسح القديم) |
| `>>` | ضيف في آخر الملف |
| `2>` | وجّه الأخطاء وحدها |

**العمليات:**

```bash
ps aux
top
kill 1234
kill -9 1234
```

| الأمر | بيعمل إيه |
|---|---|
| `ps aux` | كل العمليات الشغالة |
| `top` | مراقبة حية للمعالج والذاكرة |
| `kill 1234` | أنهي عملية بالـ PID |
| `kill -9` | أنهيها بالقوة |
| `Ctrl+C` | أوقف الأمر الحالي |
| `Ctrl+Z` | وقفه في الخلفية |
| `fg` | رجّعه للمقدمة |

**الشبكة:**

```bash
curl https://example.com
curl -I https://example.com
ping 8.8.8.8
ss -tulpn
ssh user@server
scp file.txt user@server:/path
```

| الأمر | بيعمل إيه |
|---|---|
| `curl` | طلب HTTP |
| `curl -I` | الرؤوس بس |
| `ping` | اختبر الاتصال |
| `ss -tulpn` | المنافذ المفتوحة |
| `ssh` | اتصل بسيرفر |
| `scp` | انقل ملف لسيرفر |

## المعنى العلمي

**كل حاجة ملف.** الجهاز نفسه (`/dev`)، العمليات (`/proc`)، الشبكة. ده اللي بيخلي الأدوات بسيطة: بتقرا وتكتب وخلاص.

**الـ Permission Bits:** 3 مجموعات (owner، group، others)، كل واحدة 3 بتات (read=4، write=2، execute=1). عشان كده `755` = `rwxr-xr-x`.

**الـ Shebang:** أول سطر في السكربت (`#!/bin/bash`) بيقول للنظام يشتغل بإيه.

**PATH:** قائمة فولدرات النظام بيدور فيها على الأمر. `which` بيقولك فين الأمر.

**Exit Code:** كل أمر بيرجع رقم. `0` = نجاح، غير كده = خطأ. `$?` بيقراه. ده أساس السكربتات.

```bash
cp a b && echo "نجح"
cp a b || echo "فشل"
```

الـ `&&` بتشتغل بس لو الأمر الأول نجح، و`||` بتشتغل بس لو الأمر الأول فشل.

**stdin, stdout, stderr:** 3 قنوات. 0 للإدخال، 1 للإخراج، 2 للأخطاء. التوجيه بيشتغل عليهم.

**systemd:** مدير الخدمات في معظم التوزيعات. `systemctl start nginx` بيشغّل خدمة، `status` بيقولك حالتها، `journalctl` بيعرض الـ logs.

{{< warning title="غلطة شائعة: rm -rf من غير تفكير" >}}
`rm -rf` بيمسح من غير سؤال، ومن غير سلة محذوفات. مفيش تراجع.

الأوامر الخطيرة:
- `rm -rf /` بيمسح النظام (لو الجذر).
- `rm -rf *` بيمسح كل حاجة في مكانك.
- `mv * /dev/null` بيمسح كل حاجة.

القاعدة: قبل أي `rm -rf`، اكتب المسار كامل، واقراه تاني. وجرّب بـ `ls` الأول على نفس المسار. وفي السيرفر، خد نسخة احتياطية قبل أي عملية كبيرة.

وكمان: `sudo` بيدي صلاحيات كاملة. أي أمر بـ `sudo` ممكن يكسر النظام. متستخدمهوش إلا وإنت فاهم الأمر.
{{< /warning >}}

## كود

```python
import os
import shutil
import subprocess
from pathlib import Path


def explore(path="."):
    root = Path(path)
    for item in sorted(root.iterdir()):
        kind = "dir" if item.is_dir() else "file"
        size = item.stat().st_size if item.is_file() else 0
        print(f"{kind}  {size:>8}  {item.name}")


def safe_remove(path):
    target = Path(path)
    if not target.exists():
        print("مش موجود:", target)
        return False
    if target.is_dir():
        print("فولدر، الاستخدام مقصود:", target)
        return False
    target.unlink()
    print("اتمسح:", target)
    return True


def run_command(args, cwd="."):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    print("الأمر:", " ".join(args))
    print("الخروج:", result.returncode)
    if result.stdout:
        print("الإخراج:", result.stdout.strip()[:200])
    if result.stderr:
        print("الأخطاء:", result.stderr.strip()[:200])
    return result.returncode


def count_by_extension(path="."):
    counts = {}
    for item in Path(path).rglob("*"):
        if item.is_file():
            suffix = item.suffix or "(بدون)"
            counts[suffix] = counts.get(suffix, 0) + 1
    return dict(sorted(counts.items(), key=lambda pair: -pair[1]))


def disk_usage(path="."):
    total = 0
    for item in Path(path).rglob("*"):
        if item.is_file():
            total += item.stat().st_size
    return total


def make_executable(path):
    mode = os.stat(path).st_mode
    os.chmod(path, mode | 0o111)
    return oct(os.stat(path).st_mode)


explore(".")
print(count_by_extension("."))
print("الحجم:", disk_usage("."), "بايت")
run_command(["echo", "مرحبا"])
```

`explore` بيلف على فولدر ويعرض محتواه. `count_by_extension` بيجمع الملفات بنوعها، وده بيستخدم في تنظيف المشاريع.

`count_by_extension` بتستخدم `rglob` اللي بيلف على كل الفولدرات الفرعية. `disk_usage` بيجمع الأحجام.

`safe_remove` بترفض الفولدرات، عشان تمنع مسح بالغلط.

## التعقيد

| العملية | التعقيد |
|---|---|
| ls | O(عدد الملفات) |
| find | O(عدد الملفات) |
| grep بسيط | O(حجم الملف) |
| grep -r | O(حجم الشجرة) |
| sort | O(n log n) |

## تمارين

**سهل:** اعمل فولدر، و3 ملفات، وعدّل صلاحياتهم، وشوف الفرق بـ `ls -l`.

**متوسط:** استخدم `grep` و`wc` لحساب عدد الأسطر اللي فيها كلمة في ملف.

**تحدي:** اكتب سكربت `backup.sh` بياخد فولدر، ويضغطه، ويسميه بالتاريخ، ويمسح النسخ القديمة.

## بنستخدمه فين في الشغل

- إدارة السيرفرات (كل السيرفرات تقريباً Linux).
- Docker (الصور مبنية على Linux).
- نشر التطبيقات.
- قراءة السجلات (Logs).
- الأتمتة (Shell Scripts).
- التعامل مع CI/CD.

{{< bit state="thinking" >}}
سؤال يفرّقك: ليه بنقول «كل حاجة ملف»؟ لأن الفكرة دي بتوحّد التعامل. لو عايز تعرف استخدام المعالج، بتقرا `/proc/stat`. لو عايز تكتب على جهاز، بتكتب في ملف في `/dev`. لما كل حاجة ليها واجهة واحدة، الأدوات بتبقى بسيطة، وده سبب قوة Unix.
{{< /bit >}}

{{< quiz title="كويز الدرس" >}}
<div class="quiz__item" data-answer="2">
<p class="quiz__question">chmod 755 معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ln1" value="1"><span>الكل يقرا ويكتب</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ln1" value="2"><span>المالك كامل، والباقي قراية وتنفيذ</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ln1" value="3"><span>مفيش صلاحيات</span></label>
</div>
<p class="quiz__explain">7=rwx، 5=r-x.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">الـ Pipe `|` بيعمل إيه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ln2" value="1"><span>بيوصل إخراج أمر لإدخال أمر تاني</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ln2" value="2"><span>بيشغّل أمرين مع بعض</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ln2" value="3"><span>بيوقف أمر</span></label>
</div>
<p class="quiz__explain">زي سلسلة أدوات.</p>
</div>

<div class="quiz__item" data-answer="3">
<p class="quiz__question">`>` و`>>` الفرق بينهم؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ln3" value="1"><span>مفيش فرق</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ln3" value="2"><span>`>` بيضيف، `>>` بيمسح</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ln3" value="3"><span>`>` بيمسح ويكتب، `>>` بيضيف</span></label>
</div>
<p class="quiz__explain">الكتابة مقابل الإضافة.</p>
</div>

<div class="quiz__item" data-answer="1">
<p class="quiz__question">`.gitignore` مكانه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ln4" value="1"><span>في جذر الريبو</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ln4" value="2"><span>في /etc</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ln4" value="3"><span>في /tmp</span></label>
</div>
<p class="quiz__explain">بيتقرأ من مكانه.</p>
</div>

<div class="quiz__item" data-answer="2">
<p class="quiz__question">Exit code 0 معناه؟</p>
<div class="quiz__options">
<label class="quiz__option" data-value="1"><input type="radio" name="ln5" value="1"><span>خطأ</span></label>
<label class="quiz__option" data-value="2"><input type="radio" name="ln5" value="2"><span>نجاح</span></label>
<label class="quiz__option" data-value="3"><input type="radio" name="ln5" value="3"><span>مفيش نتيجة</span></label>
</div>
<p class="quiz__explain">غير كده = خطأ.</p>
</div>
{{< /quiz >}}

{{< project title="مشروع صغير: سكربت صيانة" >}}
اكتب سكربت Bash بيعمل صيانة لفولدر مشروع.

**معايير النجاح:**
- يحسب حجم الفولدرات الفرعية.
- يعرض أكبر 10 ملفات.
- يمسح الملفات المؤقتة (`.pyc`، `.log` أقدم من 7 أيام).
- يعمل نسخة مضغوطة بالتاريخ.
- يطلع تقرير في ملف.
- يستخدم `set -e` وExit Codes صح.

**تحدي إضافي:** ضيف `--dry-run` بيوضح إيه اللي هيتعمل من غير تنفيذ.
{{< /project >}}

{{< interview title="سؤال انترفيو" >}}
**السؤال:** السيرفر بطيء. إزاي تشخّص من غير واجهة؟

**الإجابة:** بتبدأ بالطبقات: `top` أو `htop` للمعالج والذاكرة، `df -h` للقرص، `free -h` للذاكرة، `ss -tulpn` للمنافذ، `journalctl` للسجلات. بعدها بتشوف لو المشكلة في عملية معينة أو موارد.

اللي بيفرّقك: إنك تذكر إن البطء ممكن يكون من IO (القرص) مش من المعالج. `iostat` و`vmstat` بيوضحوا ده. وكمان `dmesg` بيعرض مشاكل على مستوى النواة، زي OOM Killer.
{{< /interview >}}

{{< summary >}}
- كل حاجة ملف، والأدوات صغيرة بتتجمع.
- الصلاحيات 3 مجموعات × 3 بتات.
- Pipes والتوجيه بيوصلوا الأوامر.
- exit code أساس السكربتات.
{{< /summary >}}

{{< again >}}
تخيل ورشة فيها أدوات. المنشار بيقطع، المطرقة بتدق، والمسطرة بتقيس. لو استخدمت كل أداة لوحدها، الشغل بطيء. لو جمعتهم، بتعمل حاجة. Linux كده: أدوات صغيرة بتتجمع بـ `|`.
{{< /again >}}

{{< grandma >}}
زي ما في المطبخ عندك سكينة وملعقة وحلة. كل واحدة بتعمل حاجة. الطبخ بيتم لما تستخدمهم مع بعض. الأوامر كده: كل واحد بسيط، ومجموعهم بيعمل شغل كبير.
{{< /grandma >}}
