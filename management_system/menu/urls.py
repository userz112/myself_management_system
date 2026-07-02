from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.MenuListView.as_view()),
    path('create/', views.MenuCreateView.as_view()),
    path('update/', views.MenuUpdateView.as_view()),
    path('delete/', views.MenuDeleteView.as_view()),
]
