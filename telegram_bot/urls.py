from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="telegram_bot_index"),
]
