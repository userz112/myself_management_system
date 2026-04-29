from django.urls import path,include
from . import views


urlpatterns = [
    path('login/',views.LoginView.as_view(),name='login'),
    path('test/',views.TestView.as_view(),name='test'),
    path('jwt_test/',views.JwtTestView.as_view(),name='jwt_test'),
]
