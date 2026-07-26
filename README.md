# مساعد صوتي ذكي (Voice Assistant)

مشروع بسيط ينفذ 3 خطوات:
1. تحويل صوت إلى نص (Speech to Text)
2. توليد رد بالذكاء الاصطناعي (LLM - Cohere)
3. تحويل الرد إلى صوت (Text to Speech)

## المتطلبات
- Python 3.9 أو أحدث
- حساب على [Cohere](https://cohere.com) للحصول على API Key مجاني

## التثبيت والتشغيل
```bash
pip install -r requirements.txt
export COHERE_API_KEY="ضع_مفتاحك_هنا"
python main.py input_audio.wav
```

## ملاحظات
- ملف الصوت المدخل يجب أن يكون WAV.
- الناتج الصوتي يُحفظ باسم `response.mp3`.
