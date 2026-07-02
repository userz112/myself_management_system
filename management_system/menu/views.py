from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import View
from .models import Menu
from role.models import Role, RoleMenu
import json


class MenuListView(View):
    def get(self, request):
        menus = Menu.objects.all().order_by('sort')
        menu_list = []
        for menu in menus:
            menu_list.append({
                'id': menu.id,
                'name': menu.name,
                'url': menu.url,
                'icon': menu.icon,
                'parent_id': menu.parent_id,
                'menu_type': menu.menu_type,
                'menu_type_display': menu.get_menu_type_display(),
                'sort': menu.sort,
                'create_time': menu.create_time.strftime('%Y-%m-%d %H:%M:%S') if menu.create_time else '',
                'update_time': menu.update_time.strftime('%Y-%m-%d %H:%M:%S') if menu.update_time else '',
            })
        return JsonResponse({'code': '200', 'data': {'menuList': menu_list}})


@method_decorator(csrf_exempt, name='dispatch')
class MenuCreateView(View):
    def post(self, request):
        data = json.loads(request.body)
        name = data.get('name')
        url = data.get('url', '')
        icon = data.get('icon', '')
        parent_id = data.get('parent_id')
        menu_type = data.get('menu_type', 2)
        sort = data.get('sort', 0)

        if not name:
            return JsonResponse({'code': '400', 'msg': '菜单名称不能为空'})

        if menu_type == 1 and parent_id is not None:
            return JsonResponse({'code': '400', 'msg': '目录只能作为一级菜单，不能有父级'})

        menu = Menu.objects.create(
            name=name,
            url=url,
            icon=icon,
            parent_id=parent_id,
            menu_type=menu_type,
            sort=sort
        )

        try:
            super_admin_role = Role.objects.get(id=1)
            RoleMenu.objects.create(role=super_admin_role, menu=menu)
        except Role.DoesNotExist:
            pass

        return JsonResponse({'code': '200', 'msg': '菜单创建成功', 'data': {'id': menu.id}})


@method_decorator(csrf_exempt, name='dispatch')
class MenuUpdateView(View):
    def post(self, request):
        data = json.loads(request.body)
        menu_id = data.get('id')
        name = data.get('name')
        url = data.get('url')
        icon = data.get('icon')
        parent_id = data.get('parent_id')
        menu_type = data.get('menu_type')
        sort = data.get('sort')

        if not menu_id:
            return JsonResponse({'code': '400', 'msg': '菜单ID不能为空'})

        try:
            menu = Menu.objects.get(id=menu_id)
        except Menu.DoesNotExist:
            return JsonResponse({'code': '404', 'msg': '菜单不存在'})

        if menu_type == 1 and parent_id is not None:
            return JsonResponse({'code': '400', 'msg': '目录只能作为一级菜单，不能有父级'})

        if name is not None:
            menu.name = name
        if url is not None:
            menu.url = url
        if icon is not None:
            menu.icon = icon
        if parent_id is not None:
            menu.parent_id = parent_id
        if menu_type is not None:
            menu.menu_type = menu_type
        if sort is not None:
            menu.sort = sort

        menu.save()
        return JsonResponse({'code': '200', 'msg': '菜单更新成功'})


@method_decorator(csrf_exempt, name='dispatch')
class MenuDeleteView(View):
    def post(self, request):
        data = json.loads(request.body)
        menu_id = data.get('id')

        if not menu_id:
            return JsonResponse({'code': '400', 'msg': '菜单ID不能为空'})

        try:
            menu = Menu.objects.get(id=menu_id)
        except Menu.DoesNotExist:
            return JsonResponse({'code': '404', 'msg': '菜单不存在'})
        except Menu.DoesNotExist:
            return JsonResponse({'code': '404', 'msg': '菜单不存在'})

        # 检查是否是受保护的菜单（系统管理、角色管理、用户管理、菜单管理）
        protected_names = ['系统管理', '角色管理', '用户管理', '菜单管理']
        if menu.name in protected_names:
            return JsonResponse({'code': '400', 'msg': '该菜单受保护，不能删除'})

        # 检查是否有子菜单
        if Menu.objects.filter(parent_id=menu_id).exists():
            return JsonResponse({'code': '400', 'msg': '请先删除子菜单'})

        menu.delete()
        return JsonResponse({'code': '200', 'msg': '菜单删除成功'})
