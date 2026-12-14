# سجل التحقق من المراجع

التحقق اتعمل بتاريخ 2026-12-14 من بيئة التطوير المحلية باستخدام طلب HTTP مباشر. القايمة كلها اتفحصت تاني في اليوم ده، والنتايج تحت هي من الفحص التاني.

كل الروابط اتفحصت بحالة الرد الحقيقية. الرخصة اتاخدت من صفحة المصدر نفسه لما كانت مذكورة، واللي مش ظاهر فيها مكتوب عنده «راجع الرخصة من الموقع».

| # | المرجع | حالة الرد | الرخصة |
|---|---|---|---|
| 1 | https://cs50.harvard.edu/x/ | 200 | CC BY-NC-SA 4.0 |
| 2 | https://opendsa-server.cs.vt.edu/ | 200 | راجع الرخصة من الموقع |
| 3 | https://algs4.cs.princeton.edu/ | 200 | GPL للكود، الكتاب حقوق محفوظة |
| 4 | https://cp-algorithms.com/ | 200 | CC BY-SA 4.0 |
| 5 | https://visualgo.net/ | 200 | راجع الرخصة من الموقع |
| 6 | https://pages.cs.wisc.edu/~remzi/OSTEP/ | 200 | CC BY 4.0 |
| 7 | https://gaia.cs.umass.edu/kurose_ross/ | 200 | الكتاب تجاري |
| 8 | https://developer.mozilla.org/en-US/docs/Web/HTTP | 200 | CC BY-SA 2.5 |
| 9 | https://www.elsevier.com/books/computer-architecture/hennessy/978-0-12-811905-1 | 200 | الكتاب تجاري |
| 10 | https://www.postgresql.org/docs/current/ | 200 | PostgreSQL License |
| 11 | https://www.sqlite.org/docs.html | 200 | Public Domain |
| 12 | https://use-the-index-luke.com/ | 200 | راجع الرخصة من الموقع |
| 13 | https://owasp.org/www-project-top-ten/ | 200 | راجع الرخصة من الموقع |
| 14 | https://cheatsheetseries.owasp.org/ | 200 | CC BY-SA 4.0 |
| 15 | https://www.3blue1brown.com/topics/neural-networks | 200 | راجع الرخصة من الموقع |
| 16 | https://scikit-learn.org/stable/user_guide.html | 200 | BSD-3-Clause |
| 17 | https://git-scm.com/book/en/v2 | 200 | CC BY-NC-SA 3.0 |
| 18 | https://docs.github.com/en | 200 | CC BY 4.0 للمحتوى |
| 19 | https://linuxcommand.org/tlcl.php | 200 | CC BY-NC-ND 3.0 |
| 20 | https://www.crackingthecodinginterview.com/ | 200 | الكتاب تجاري |
| 21 | https://www.techinterviewhandbook.org/ | 200 | راجع الرخصة من الموقع |
| 22 | https://www.themuse.com/advice/star-interview-method | 200 | راجع الرخصة من الموقع |
| 23 | https://codeforces.com/ | 200 | راجع الرخصة من الموقع |
| 24 | https://icpc.global/ | 200 | راجع الرخصة من الموقع |
| 25 | https://cses.fi/problemset/ | 200 | راجع الرخصة من الموقع |
| 26 | https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/ | 200 | CC BY-NC-SA 4.0 |
| 27 | https://www.khanacademy.org/math | 200 | راجع الرخصة من الموقع |
| 28 | https://www.3blue1brown.com/topics/calculus | 200 | راجع الرخصة من الموقع |
| 29 | https://www.3blue1brown.com/topics/linear-algebra | 200 | راجع الرخصة من الموقع |
| 30 | https://docs.python.org/3/ | 200 | Python Software Foundation License Version 2 |
| 31 | https://google.github.io/eng-practices/ | 200 | راجع الرخصة من الموقع |
| 32 | https://12factor.net/ | 200 | راجع الرخصة من الموقع |

## تصحيح اتاخد في التحقق

- الرابط القديم للنسخة العربية من Pro Git كان `https://git-scm.com/book/ar/v2` وبيرجع **404**. استبدلناه بالنسخة الإنجليزية `https://git-scm.com/book/en/v2` اللي بترجع 200.
- رخصة MIT OCW (رقم 26) اتقرت من الـ JSON اللي في صفحة الكورس نفسه (`"license": "https://creativecommons.org/licenses/by-nc-sa/4.0/"`).
- رخصة Python Docs (رقم 30) مكتوبة في فوتر الصفحة: «This page is licensed under the Python Software Foundation License Version 2».

## حدود التحقق

- حالة الرد بتأكد إن الرابط شغال وقت الفحص، مش بتضمن إن المحتوى ما اتغيرش بعد كده.
- الرخص اللي مكتوب عندها «راجع الرخصة من الموقع» معناها إن صفحة المصدر مش بتعلن ترخيص صريح في الصفحة اللي اتفحصت. لازم حد يراجعها بنفسه قبل أي استخدام للمحتوى.
- الفحص اتعمل من جهاز واحد، وممكن يكون فيه اختلاف لو الجهاز وراه شبكة بتحجب بعض المواقع.
