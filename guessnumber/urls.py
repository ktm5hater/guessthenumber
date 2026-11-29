from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("new/", views.new_game, name="new_game"),
    path("game/<int:pk>/", views.game_detail, name="game_detail"),
    path("accounts/register/", views.register, name="register"),
]