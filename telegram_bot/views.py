from django.http import HttpResponse


def index(request):
    return HttpResponse("🧙 Добро пожаловать в telegram_bot TrezvyMag!")
