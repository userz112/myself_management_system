from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.RoleListView.as_view()),
    path('menu/', views.RoleMenuListView.as_view()),
    path('tree/', views.MenuTreeView.as_view()),
    path('users/', views.RoleUserListView.as_view()),
    path('refresh/', views.MenuRefreshView.as_view()),
]
