from django.shortcuts import render
from django.views import View
from django.http import HttpResponse,JsonResponse
from .models import User
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt import settings

# Create your views here.

from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

@method_decorator(csrf_exempt, name='dispatch')
class LoginView(View):
    def post(self,request):
        import json
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')
        print(username)
        print(password)

        user = User.objects.filter(username=username,password=password).first()
        if user:
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)
            refresh_token = str(refresh)
            return JsonResponse({
                'code':'200',
                'msg':'success',
                'data':{
                    'access': access_token,
                    'refresh': refresh_token,
                    'username': user.username,
                    'password': user.password,
                }
            })
        else:
            return JsonResponse({'code':'400','msg':'用户不存在'})
        
class TestView(View):
    def get(self,request):
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        token = auth_header.replace('Bearer ', '')

        if token != None and token != '':
            users = User.objects.all()
            users_list = list(users.values())
            return JsonResponse({'code':'200','msg':'has token','data':users_list})
        
        return JsonResponse({'code':'400','msg':'no token found'})

class JwtTestView(View):
    def get(self,request):
        user = User.objects.filter(username='admin',password='admin123').first()
        if not user:
            return JsonResponse({'code':'400','msg':'用户不存在'})
        
        # 新版 simplejwt 用法
        refresh = RefreshToken.for_user(user)
        print(refresh)
        print(type(refresh))
        
        access_token = str(refresh.access_token)
        refresh_token = str(refresh)
        print(refresh_token)
        print(type(refresh_token))
        
        return JsonResponse({
            'code':'200',
            'msg':'success',
            'data':{
                'access': access_token,
                'refresh': refresh_token
            }
        })
