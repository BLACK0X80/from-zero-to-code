**سهل:** الأمرين اللي محتاجهم:

```bash
python --version
where python
```

على لينكس أو ماك، `where` مش موجودة، استخدم `which python3`. لو `python` مش معروف على ويندوز، جرب `py --version`، لأن مثبّت ويندوز بيحط `py` كأداة تشغيل عامة.

عندي على الجهاز: `3.14.7`، والمكان `C:\Users\hacke\AppData\Local\Programs\Python\Python314\python.exe`.

**متوسط:**

```bash
mkdir exercises
cd exercises
echo print\("ملف أول"\) > a.py
echo print\("ملف تاني"\) > b.py
echo print\("ملف تالت"\) > c.py
python a.py && python b.py && python c.py
```

`&&` معناها "نفّذ التالي لو اللي قبله نجح". لو عايز تنفّذهم مهما حصل، استخدم `;` في bash أو `;` في PowerShell.

على ويندوز PowerShell، `echo` و`>` بيكتبوا بترميز UTF-16 في بعض الإصدارات، والبايثون بيقرا UTF-8 افتراضياً. لو طلع خطأ ترميز، اكتب الملفات من داخل بايثون نفسه، أو استخدم `Out-File -Encoding utf8`.

الطريقة الأضمن: ملف واحد بيستدعي التلاتة.

```python
import subprocess
import sys

for name in ["a.py", "b.py", "c.py"]:
    result = subprocess.run([sys.executable, name], capture_output=True, text=True)
    print(name, "->", result.stdout.strip())
```

`sys.executable` هو مسار نفس البايثون اللي بيشغّل السكربت، فمش محتاج تعرف المسار.

**تحدي:**

```bash
python -m venv env
```

بعدها التفعيل:
- ويندوز PowerShell: `.\env\Scripts\Activate.ps1`
- ويندوز CMD: `env\Scripts\activate.bat`
- لينكس/ماك: `source env/bin/activate`

اللي بيتغير في الـ Terminal: اسم البيئة بيظهر في أول السطر، زي `(env) C:\...`. وده مش مجرد شكل، ده معناه إن `python` و`pip` بقوا بيشاوروا على نسخة جوه `env` مش على النسخة العامة.

تحقق:

```bash
python -c "import sys; print(sys.prefix)"
```

قبل التفعيل بيطبع مسار البايثون العام، وبعد التفعيل بيطبع مسار الـ `env`. أي مكتبة بتعملها `pip install` وإنت مفعّل بتتسطب جوه `env` بس، وده اللي بيمنع تعارض النسخ بين مشاريعك.

للخروج: `deactivate`.
