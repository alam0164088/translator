from rest_framework.views import APIView
from rest_framework.response import Response
from gtts import gTTS
from gtts.lang import tts_langs
from googletrans import Translator
import os
import uuid
from django.conf import settings
from django.shortcuts import render

# gTTS-supported language mapping
GTTS_LANG_MAP = {
    'en': 'en', 'bn': 'bn', 'fr': 'fr', 'es': 'es', 'de': 'de',
    'it': 'it', 'ja': 'ja', 'ko': 'ko', 'ru': 'ru', 'zh': 'zh-cn'
}

# Google Translate compatible language codes
TRANSLATE_LANG_MAP = {
    'en': 'en', 'bn': 'bn', 'fr': 'fr', 'es': 'es', 'de': 'de',
    'it': 'it', 'ja': 'ja', 'ko': 'ko', 'ru': 'ru', 'zh': 'zh-cn',
    'ht': 'ht'  # Haitian Creole add
}

class TranslateAndSpeakAPIView(APIView):
    def post(self, request):
        text = request.data.get('text')
        lang = request.data.get('lang', 'en')  # default English

        if not text:
            return Response({"error": "No text provided"}, status=400)

        # Google Translate language mapping
        translate_lang = TRANSLATE_LANG_MAP.get(lang)
        if not translate_lang:
            return Response({"error": f"Invalid language code: {lang}"}, status=400)

        translator = Translator()
        try:
            translated_text = translator.translate(text, dest=translate_lang).text
        except Exception as e:
            return Response({"error": f"Translation failed: {str(e)}"}, status=500)

        # Ensure media folder
        os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

        # gTTS language
        tts_lang = GTTS_LANG_MAP.get(lang, 'en')
        if tts_lang not in tts_langs():
            tts_lang = 'en'  # unsupported language হলে English voice use করবে

        # Generate MP3
        file_name = f"{uuid.uuid4()}_{lang}.mp3"
        file_path = os.path.join(settings.MEDIA_ROOT, file_name)
        tts = gTTS(text=translated_text, lang=tts_lang)
        tts.save(file_path)

        # File URL
        file_url = request.build_absolute_uri(settings.MEDIA_URL + file_name)

        return Response({
            "original_text": text,
            "translated_text": translated_text,
            "audio_url": file_url
        })

def play_page(request):
    return render(request, 'play.html')
