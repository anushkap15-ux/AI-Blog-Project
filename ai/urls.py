from django.urls import path
from .views import ai_chat, ai_Summarizer, ai_tag_generator
from . import views
urlpatterns = [
    path('chat/', views.ai_chat, name='ai_chat'),
    path('summarizer/', views.ai_Summarizer, name='ai_summarizer'),
    path('tags/', views.ai_tag_generator, name='ai_tags'),
]