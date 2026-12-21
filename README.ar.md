[English](README.md) | **العربية**

<div dir="rtl">

# آلة حاسبة بايثون (Python Calculator)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Console](https://img.shields.io/badge/App-Console-lightgrey?style=flat)

آلة حاسبة صغيرة تشتغل من سطر الأوامر. تجمع وتطرح وتضرب وتقسم رقمين، وتظل شغالة لين تطلع منها.

## المميزات
- أربع عمليات: `+` و`-` و`*` و`/`
- تتكرر لين تكتب `q`
- القسمة على صفر تطبع `undefined` بدل ما يطيح البرنامج
- ترفض أي عملية مو معروفة، وتطلب الرقم من جديد إذا كتبت شي مو رقم

## المهارات المستخدمة
| المهارة | وين استخدمتها |
|---|---|
| القواميس (Dictionaries) | كل عملية مفتاح، ويشير للدالة اللي تنفذها |
| دوال Lambda | دوال قصيرة بسطر واحد لكل عملية |
| الحلقات | `while True` مع `break` عشان يتكرر البرنامج لين يطلع المستخدم |
| التعامل مع الأخطاء | `try/except` للخطأين `ZeroDivisionError` و`ValueError` |
| الدوال | `read_number()` و`main()` يخلون الكود مرتب |

## هيكل المشروع
```
python-calculator/
├── src/
│   └── calculator.py      # الآلة الحاسبة
└── docs/
    ├── WALKTHROUGH.md     # شرح الكود خطوة خطوة (إنجليزي)
    └── WALKTHROUGH.ar.md  # شرح الكود خطوة خطوة (عربي)
```

## طريقة التشغيل
يحتاج Python 3.

</div>

```bash
python src/calculator.py
```

<div dir="rtl">

## مثال

</div>

```
Operators: + - * /   (q to quit)
op or q: +
x: 2
y: 3
5.0
op or q: /
x: 5
y: 0
undefined
op or q: q
```

<div dir="rtl">

## شرح الكود
تلقى الشرح خطوة خطوة في **[docs/WALKTHROUGH.ar.md](docs/WALKTHROUGH.ar.md)**.

## أفكار للتطوير
- إضافة عمليات ثانية، مثل الأس (`**`) وباقي القسمة (`%`)
- إن المستخدم يكتب العملية كاملة، مثل `2 + 3`
- نسخة بواجهة رسومية باستخدام Tkinter

---
*مشروع شخصي، نظم المعلومات، جامعة طيبة.*

</div>
