from django.db import models

# Create your models here.


class Menu(models.Model):
    TYPE = (
        (1, '目录'),
        (2, '菜单'),
        (3, '按钮'),
    )

    name = models.CharField(max_length=20, verbose_name='菜单名称')
    url = models.CharField(max_length=200, verbose_name='菜单路径')
    icon = models.CharField(max_length=20, verbose_name='菜单图标')
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, verbose_name='父菜单')
    menu_type = models.IntegerField(choices=TYPE, null=False, default=1, verbose_name='菜单类型')
    sort = models.IntegerField(default=0, db_index=True, verbose_name='排序')
    create_time = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    update_time = models.DateTimeField(auto_now=True, verbose_name='更新时间')


    def __str__(self):
        return self.name

    class Meta:
        db_table = 'menu'
        verbose_name = '菜单'
        verbose_name_plural = verbose_name
        ordering = ['sort']
