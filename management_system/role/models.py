from django.db import models

# Create your models here.

class Role(models.Model):
    ROLE_CHOICES = (
        (1, '超级管理员'),
        (2, '管理员'),
        (3, '成员'),
    )

    name = models.IntegerField(choices=ROLE_CHOICES, verbose_name='角色等级')
    description = models.CharField(max_length=100, verbose_name='角色描述', null=True, blank=True)
    create_date = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_date = models.DateTimeField(verbose_name='更新时间', auto_now=True)

    class Meta:
        db_table = 'role'
        verbose_name = '角色'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.get_name_display()


class RoleMenu(models.Model):
    role = models.ForeignKey('Role', on_delete=models.CASCADE, verbose_name='角色')
    menu = models.ForeignKey('menu.Menu', on_delete=models.CASCADE, verbose_name='菜单')
    create_date = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)

    class Meta:
        db_table = 'role_menu'
        verbose_name = '角色菜单关联'
        verbose_name_plural = verbose_name
        unique_together = ('role', 'menu')

    def __str__(self):
        return f'{self.role.get_name_display()} - {self.menu.name}'
