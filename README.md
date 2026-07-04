# Door-Window-Generator 🚪🪟

مشروع برمجي لأتمتة إنشاء الأبواب والشبابيك في AutoCAD تلقائياً.

## المميزات ✨

- 🚪 مكتبة من أنواع الأبواب المختلفة
- 🪟 مكتبة من أنواع الشبابيك المختلفة
- 📏 قابلة للتكبير والتصغير تلقائياً
- 🎯 تحديد المكان والنوع والأبعاد بسهولة
- ⚡ إنشاء الرسومات تلقائياً دون قطع ولصق يدوي

## البنية 📁

```
Door-Window-Generator/
├── README.md
├── requirements.txt
├── main.py
├── config/
│   └── defaults.json
├── components/
│   ├── __init__.py
│   ├── doors.py
│   ├── windows.py
│   └── base.py
├── utils/
│   ├── __init__.py
│   └── helpers.py
└── examples/
    └── example.py
```

## التثبيت 🔧

```bash
pip install -r requirements.txt
```

## الاستخدام 💻

```python
from components.doors import Door
from components.windows import Window

# إنشاء باب
door = Door(width=100, height=200, door_type="single")

# إنشاء شباك
window = Window(width=120, height=100, window_type="double")
```

## المساهمة 🤝

نرحب بمساهماتك! يرجى فتح issue أو pull request.

---

**تم الإنشاء:** 2026-07-04