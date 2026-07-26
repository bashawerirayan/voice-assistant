"""
مشروع: مساعد صوتي ذكي (Voice Assistant)
الخطوات:
1) تحويل الصوت المُدخل إلى نص (Speech to Text)
2) توليد رد باستخدام نموذج لغوي (LLM) - هنا نستخدم Cohere
3) تحويل الرد النصي إلى صوت (Text to Speech)

طريقة التشغيل:
    python main.py input_audio.wav

ملاحظة: يجب أن يكون ملف الصوت المُدخل بصيغة WAV (يمكن تحويل أي صيغة أخرى
إليها باستخدام موقع أونلاين أو برنامج مثل ffmpeg أو Audacity).
"""

import os
import sys

import speech_recognition as sr
from gtts import gTTS
import cohere


# ==============================
# 1) إعداد مفتاح Cohere API
# ==============================
# يفضل وضع المفتاح كمتغير بيئة باسم COHERE_API_KEY بدلاً من كتابته هنا مباشرة
COHERE_API_KEY = os.environ.get("COHERE_API_KEY", "ضع_مفتاح_Cohere_هنا")


def speech_to_text(audio_path: str) -> str:
    """الخطوة 1: تحويل ملف الصوت إلى نص."""
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_path) as source:
        audio_data = recognizer.record(source)
    # اللغة العربية - يمكن تغييرها إلى "en-US" للإنجليزية
    text = recognizer.recognize_google(audio_data, language="ar-SA")
    return text


def generate_response(user_text: str) -> str:
    """الخطوة 2: توليد رد باستخدام نموذج Cohere اللغوي."""
    co = cohere.Client(COHERE_API_KEY)
    response = co.chat(
        message=user_text,
        model="command-r",
    )
    return response.text


def text_to_speech(text: str, output_path: str = "response.mp3") -> str:
    """الخطوة 3: تحويل النص الناتج إلى ملف صوتي."""
    tts = gTTS(text=text, lang="ar")
    tts.save(output_path)
    return output_path


def main():
    if len(sys.argv) < 2:
        print("طريقة الاستخدام: python main.py input_audio.wav")
        sys.exit(1)

    input_audio = sys.argv[1]
    if not os.path.exists(input_audio):
        print(f"خطأ: الملف {input_audio} غير موجود.")
        sys.exit(1)

    print("جارٍ تحويل الصوت إلى نص...")
    user_text = speech_to_text(input_audio)
    print("النص المستخرج:", user_text)

    print("\nجارٍ توليد الرد باستخدام النموذج اللغوي...")
    reply_text = generate_response(user_text)
    print("رد النموذج:", reply_text)

    print("\nجارٍ تحويل الرد إلى صوت...")
    output_file = text_to_speech(reply_text)
    print(f"تم حفظ الرد الصوتي في الملف: {output_file}")


if __name__ == "__main__":
    main()
