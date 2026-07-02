from django.shortcuts import render
from django.views import View
from django.http import HttpResponse,JsonResponse
from .models import User
from role.models import RoleMenu,Role
from menu.models import Menu
from rest_framework_simplejwt.tokens import RefreshToken
from management_system.settings import MEDIA_URL,BASE_DIR
from django.core.paginator import Paginator,EmptyPage
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import logging

@method_decorator(csrf_exempt, name='dispatch')
class LoginView(View):
    def post(self,request):
        import json
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')

        user = User.objects.filter(username=username,password=password).first()

        if user:
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)
            refresh_token = str(refresh)

            menu = RoleMenu.objects.filter(role_id=user.role.id).all()
            menu_dict = {}

            for m in menu:
                menu_dict[m.menu_id] = m.menu.name

            menu_node = self.menuListSorted(user,menu)

            return JsonResponse({
                'code':'200',
                'data':{
                    'access': access_token,
                    'refresh': refresh_token,
                    'username': user.username,
                    'avatar': user.avatar.url if user.avatar else MEDIA_URL + 'avatar/default.png',
                    'role_id': user.role.id,
                },
                'menu':menu_node
            })
        else:
            return JsonResponse({'code':'400','msg':'用户不存在'})

    def menuListSorted(self,user,menu):
        one_menu = [(m.menu.name,m.menu.id,m.menu.sort,m.menu.icon) for m in menu if m.menu.menu_type == 1]
        one_menu.sort(key=lambda x: x[2])

        children_menu = [(m.menu.name,m.menu.id,m.menu.sort,m.menu.icon,m.menu.parent_id) for m in menu if m.menu.menu_type == 2]
        children_menu.sort(key=lambda x: x[2])

        menu_node = [
            {
                'id': id,
                'name': name,
                'sort': sort,
                'icon': icon or 'Folder',
                'children': [child for child in children_menu if child[4] == id],
            }
            for name, id, sort, icon in one_menu
        ]
        return menu_node

class UserMsgView(View):
    def get(self,request):
        user = request.user
        return JsonResponse({
            'code':'200',
            'data':{
                'username': user.username,
                'avatar': user.avatar.url if user.avatar else MEDIA_URL + 'avatar/default.png',
                'email': user.email,
                'phone': user.phone,
                'role': user.role.get_name_display(),
                'create_time': user.create_date.strftime('%Y-%m-%d'),
            }
        })

class UserSaveView(View):
    def post(self,request):
        import json
        data = json.loads(request.body)

        username = data.get('username')
        email = data.get('email')
        phone = data.get('phone')
        avatar = data.get('avatar')

        user = request.user
        user.username = username
        user.email = email
        user.phone = phone
        user.avatar = avatar
        user.save()
        return JsonResponse({'code':'200','msg':'保存成功'})

@method_decorator(csrf_exempt, name='dispatch')
class UserPwdView(View):
    def post(self,request):
        import json
        data = json.loads(request.body)

        oldPassword = data.get('oldPassword').strip()
        newPassword = data.get('newPassword').strip()
        if len(newPassword) < 6:
            return JsonResponse({'code':'400','msg':'密码长度不能小于6位'})

        user = request.user
        if not user.password == oldPassword:
            return JsonResponse({'code':'400','msg':'旧密码错误'})
        user.password = newPassword
        user.save()
        return JsonResponse({'code':'200','msg':'密码修改成功'})

@method_decorator(csrf_exempt, name='dispatch')
class UserAvatarView(View):
    def post(self,request):
        new_avatar = request.FILES.get('avatar')
        user = request.user
        user.avatar = new_avatar
        user.save()
        return JsonResponse({'code':'200','msg':'头像修改成功','data':{'avatar':user.avatar.url}})

@method_decorator(csrf_exempt, name='dispatch')
class UserMenuView(View):
    def get(self,request):
        search_username = request.GET.get('search_username','')
        fields = ('id', 'username', 'email', 'phone', 'role_id', 'create_date', 'login_date', 'avatar')
        if search_username:
            user = User.objects.filter(username__contains=search_username).values(*fields)
        else:
            user = User.objects.all().values(*fields)

        page_size = int(request.GET.get('page_size', 10))
        paginator = Paginator(user, page_size)
        try:
            page = int(request.GET.get('page', 1))
        except (ValueError, TypeError):
            page = 1
        try:
            page_obj = paginator.page(page)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages)

        user_list = list(page_obj.object_list)

        return JsonResponse({
            'code':'200',
            'data':{
                'total':paginator.count,
                'current':page_obj.number,
                'userMenu':user_list,
                'page_size':page_size,
            }
        })

    def post(self, request):
        import json
        data = json.loads(request.body)

        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        email = data.get('email', '').strip()
        phone = data.get('phone', '').strip()
        role_id = data.get('role_id')
        avatar = request.FILES.get('avatar') if request.FILES.get('avatar') else MEDIA_URL + 'avatar/default.png'

        if not username:
            return JsonResponse({'code': '400', 'msg': '用户名不能为空'})
        if User.objects.filter(username=username).exists():
            return JsonResponse({'code': '400', 'msg': '用户名已存在'})
        if not password:
            password = '123456'
        if len(password) < 6:
            return JsonResponse({'code': '400', 'msg': '密码长度不能少于6位'})
        if not role_id:
            return JsonResponse({'code': '400', 'msg': '请选择角色'})

        User.objects.create(
            username=username,
            password=password,
            email=email or None,
            phone=phone or None,
            role_id=role_id,
            avatar=avatar
        )
        return JsonResponse({'code': '200', 'msg': '添加成功'})


@method_decorator(csrf_exempt, name='dispatch')
class UserDetailView(View):
    def put(self, request, user_id):
        import json
        data = json.loads(request.body)

        user = User.objects.filter(id=user_id).first()
        if not user:
            return JsonResponse({'code': '400', 'msg': '用户不存在'})

        username = data.get('username', '').strip()
        if not username:
            return JsonResponse({'code': '400', 'msg': '用户名不能为空'})
        if User.objects.filter(username=username).exclude(id=user_id).exists():
            return JsonResponse({'code': '400', 'msg': '用户名已存在'})

        password = data.get('password', '').strip()
        if password and len(password) < 6:
            return JsonResponse({'code': '400', 'msg': '密码长度不能少于6位'})

        user.username = username
        user.email = data.get('email', '').strip() or None
        user.phone = data.get('phone', '').strip() or None
        user.role_id = data.get('role_id')
        user.avatar = request.FILES.get('avatar') if request.FILES.get('avatar') else user.avatar
        if password:
            user.password = password
        user.save()
        return JsonResponse({'code': '200', 'msg': '更新成功'})

    def delete(self, request, user_id):
        user = User.objects.filter(id=user_id).first()
        if not user:
            return JsonResponse({'code': '400', 'msg': '用户不存在'})
        user.delete()
        return JsonResponse({'code': '200', 'msg': '删除成功'})

    def post(self, request, user_id):
        user = User.objects.filter(id=user_id).first()
        if not user:
            return JsonResponse({'code': '400', 'msg': '用户不存在'})
        new_avatar = request.FILES.get('avatar')
        if not new_avatar:
            return JsonResponse({'code': '400', 'msg': '未收到头像文件'})
        user.avatar = new_avatar
        user.save()
        return JsonResponse({'code': '200', 'msg': '头像更新成功', 'data': {'avatar': user.avatar.url}})
