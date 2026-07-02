from django.urls import path,include
from . import views


urlpatterns = [
    path('login/',views.LoginView.as_view(),name='login'),
    path('msg/',views.UserMsgView.as_view(),name='msg'),
    path('save/',views.UserSaveView.as_view(),name='save'),
    path('pwd/',views.UserPwdView.as_view(),name='pwd'),
    path('avatar/',views.UserAvatarView.as_view(),name='avatar'),
    path('userMenu/',views.UserMenuView.as_view(),name='userMenu'),
    path('userMenu/<int:user_id>/',views.UserDetailView.as_view(),name='userDetail'),
]
