from django.urls import path
from .views import TranslateAndSpeakAPIView, play_page

urlpatterns = [
    path('translate-tts/', TranslateAndSpeakAPIView.as_view(), name='translate-tts-api'),
    path('play/', play_page, name='tts-play-page'),
]
