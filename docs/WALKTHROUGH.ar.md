[English](WALKTHROUGH.md) | **العربية**

<div dir="rtl">

# شرح الكود: آلة حاسبة بايثون

الملف `src/calculator.py` فيه ثلاث أجزاء:

| الجزء | وظيفته |
|---|---|
| `OPERATIONS` | قاموس يربط كل عملية بالدالة اللي تنفذها |
| `read_number()` | تطلب رقم لين يكون المدخل صحيح |
| `main()` | الحلقة الرئيسية: تقرأ العملية، وبعدها الرقمين، وتطبع النتيجة |

---

## 1. قاموس العمليات

</div>

```python
OPERATIONS = {
    '+': lambda x, y: x + y,
    '-': lambda x, y: x - y,
    '*': lambda x, y: x * y,
    '/': lambda x, y: x / y,
}
```

<div dir="rtl">

- **القاموس** (Dictionary) يخزن أزواج بالشكل `مفتاح: قيمة`. وهنا المفتاح هو العملية اللي يكتبها المستخدم، والقيمة دالة.
- `lambda x, y: x + y` اسمها **Lambda**، وهي دالة صغيرة بدون اسم. وهي نفس هذي الدالة بالضبط:

</div>

```python
def add(x, y):
    return x + y
```

<div dir="rtl">

- `OPERATIONS['+']` يرجّع دالة الجمع، و`OPERATIONS['+'](2, 3)` يستدعيها ويطلع الناتج `5`.

**ليش استخدمت قاموس بدل `if / elif`؟** لو ما استخدمته، كان لازم تكتب شرط لكل عملية:

</div>

```python
if op == '+':
    result = x + y
elif op == '-':
    result = x - y
...
```

<div dir="rtl">

بينما مع القاموس، سطر واحد `OPERATIONS[op](x, y)` يشتغل مع كل العمليات. ولو تبغى تضيف عملية جديدة، مثلاً `'%': lambda x, y: x % y`، تضيف سطر واحد بس.

---

## 2. الدالة `read_number()`: إدخال آمن

</div>

```python
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print('Please enter a number.')
```

<div dir="rtl">

- `input()` ترجّع نص دايماً، فـ `float()` تحوّله لرقم.
- وإذا النص مو رقم، مثلاً `abc`، ترمي `float()` خطأ اسمه **`ValueError`**.
- `except ValueError` يمسك الخطأ، ويطبع رسالة، وحلقة `while True` ترجع تسأل من جديد.
- و`return` تنهي الدالة أول ما ينقرأ رقم صحيح، فتوقف الحلقة بعد.

ولو ما كانت هذي الدالة موجودة، كان البرنامج يطيح لو المستخدم كتب حرف.

---

## 3. الدالة `main()`: الحلقة الرئيسية

</div>

```python
print('Operators: + - * /   (q to quit)')
while True:
    op = input('op or q: ').strip()
    if op == 'q':
        break
```

<div dir="rtl">

- `while True` تتكرر للأبد، لين شي يوقفها.
- `.strip()` تشيل المسافات، فـ `" + "` تنقرأ كأنها `"+"`.
- ولو كتب المستخدم `q`، ينفذ **`break`**، فيطلع من الحلقة ويخلص البرنامج.

### التحقق من العملية

</div>

```python
if op not in OPERATIONS:
    print('Unknown operator. Use + - * /')
    continue
```

<div dir="rtl">

- `op not in OPERATIONS` تتحقق هل العملية من مفاتيح القاموس.
- **`continue`** تتجاوز باقي الحلقة، وترجع تسأل عن العملية من جديد. ولو ما كان هذا التحقق موجود، أي عملية مو معروفة كانت بتسبب خطأ `KeyError` ويطيح البرنامج.

### الحساب

</div>

```python
x = read_number('x: ')
y = read_number('y: ')

try:
    print(OPERATIONS[op](x, y))
except ZeroDivisionError:
    print('undefined')
```

<div dir="rtl">

1. يقرأ الرقمين بشكل آمن.
2. `OPERATIONS[op]` يختار الدالة، و`(x, y)` يشغّلها.
3. القسمة على صفر ترمي خطأ **`ZeroDivisionError`**، و`except` تطبع `undefined`، لأن القسمة على صفر ما لها ناتج في الرياضيات.

---

## 4. السطر `if __name__ == '__main__'`

</div>

```python
if __name__ == '__main__':
    main()
```

<div dir="rtl">

بايثون يخلي قيمة `__name__` تساوي `'__main__'` بس لما تشغّل الملف مباشرة. فلو ملف ثاني استورد `calculator.py`، مثلاً عشان يستخدم `OPERATIONS`، ما تشتغل `main()` لحالها. وهذي الطريقة المعتمدة لتنظيم سكربتات بايثون.

---

## 5. مسار البرنامج

</div>

```
start
  │
  ▼
ask for operator ──"q"──► end
  │
  ├── unknown ──► "Unknown operator" ──► ask again
  │
  ▼
read x and y (ask again if not a number)
  │
  ▼
OPERATIONS[op](x, y) ──division by zero──► "undefined"
  │
  ▼
print result ──► ask for operator again
```
