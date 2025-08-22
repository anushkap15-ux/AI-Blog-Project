from django.shortcuts import render

# Create your views here.
def ai_chat(request):
    return render(request, 'ai/chat.html')
def ai_Summarizer(request):
    return render(request, 'summarizer.html')
def ai_tag_generator(request):
    return render(request, 'ai/tags.html')

