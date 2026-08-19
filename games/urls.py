from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.game_list),
    path('add/', views.add_game),
    path('edit/<int:game_id>/',views.edit_game),
    path('delete/<int:game_id>/',views.delete_game),
]