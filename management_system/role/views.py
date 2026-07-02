from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views.generic import View
from .models import Role, RoleMenu
from user.models import User
from menu.models import Menu


class RoleListView(View):
    def get(self, request):
        roles = Role.objects.all()
        role_list = []
        for r in roles:
            role_list.append({
                'id': r.id,
                'name': r.name,
                'name_display': r.get_name_display(),
                'description': r.description,
                'user_count': User.objects.filter(role_id=r.id).count(),
            })
        return JsonResponse({
            'code': '200',
            'data': {
                'roleList': role_list,
            }
        })


@method_decorator(csrf_exempt, name='dispatch')
class RoleMenuListView(View):
    def get(self, request):
        role_menus = RoleMenu.objects.all().values('role_id', 'menu_id')
        return JsonResponse({
            'code': '200',
            'data': {
                'roleMenuList': list(role_menus),
            }
        })

    def post(self, request):
        import json
        data = json.loads(request.body)
        role_id = data.get('role_id')
        menu_ids = data.get('menu_ids', [])

        if not role_id:
            return JsonResponse({'code': '400', 'msg': '请选择角色'})

        # 删除该角色旧的菜单关联，再批量创建新的
        RoleMenu.objects.filter(role_id=role_id).delete()
        for mid in menu_ids:
            RoleMenu.objects.create(role_id=role_id, menu_id=mid)
        return JsonResponse({'code': '200', 'msg': '菜单权限保存成功'})


class MenuTreeView(View):
    def get(self, request):
        menus = list(Menu.objects.all().values('id', 'name', 'parent_id', 'sort').order_by('sort'))

        def build_tree(parent_id=None):
            children = []
            for m in menus:
                if m['parent_id'] == parent_id:
                    node = {'id': m['id'], 'name': m['name']}
                    sub = build_tree(m['id'])
                    if sub:
                        node['children'] = sub
                    children.append(node)
            return children

        return JsonResponse({
            'code': '200',
            'data': build_tree(None),
        })


class RoleUserListView(View):
    def get(self, request):
        role_id = request.GET.get('role_id')
        if not role_id:
            return JsonResponse({'code': '400', 'msg': '请提供角色ID'})
        try:
            role_id = int(role_id)
        except (ValueError, TypeError):
            return JsonResponse({'code': '400', 'msg': '角色ID无效'})

        users = User.objects.filter(role_id=role_id).values(
            'id', 'username', 'email', 'phone', 'avatar', 'create_date'
        )
        return JsonResponse({
            'code': '200',
            'data': {
                'users': list(users),
            }
        })

class MenuRefreshView(View):
    def get(self, request):
        role_id = request.GET.get('role_id')
        if not role_id:
            return JsonResponse({'code': '400', 'msg': '请提供角色ID'})
        try:
            role_id = int(role_id)
        except (ValueError, TypeError):
            return JsonResponse({'code': '400', 'msg': '角色ID无效'})

        role_menus = RoleMenu.objects.filter(role_id=role_id).select_related('menu')

        # 一级目录（menu_type=1），与登录接口格式完全一致
        one_menu = [
            (rm.menu.name, rm.menu.id, rm.menu.sort, rm.menu.icon)
            for rm in role_menus if rm.menu.menu_type == 1
        ]
        one_menu.sort(key=lambda x: x[2])

        # 二级菜单（menu_type=2），与登录接口格式完全一致：5元素元组
        children_menu = [
            (rm.menu.name, rm.menu.id, rm.menu.sort,
             rm.menu.icon or 'Menu', rm.menu.parent_id)
            for rm in role_menus if rm.menu.menu_type == 2
        ]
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

        return JsonResponse({'code': '200', 'data': menu_node})
