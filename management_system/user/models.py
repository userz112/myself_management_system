from django.db import models
from django.db.models import Model

# Create your models here.

class User(Model):
    username = models.CharField(max_length=20, unique=True, verbose_name='用户名')
    password = models.CharField(max_length=20, verbose_name='密码')
    avatar = models.ImageField(upload_to='avatar/', verbose_name='头像', default='avatar/default.png')
    email = models.EmailField(max_length=50, verbose_name='邮箱', null=True)
    phone = models.CharField(max_length=11, verbose_name='手机号', null=True)
    role = models.ForeignKey('role.Role', on_delete=models.DO_NOTHING, default=3, verbose_name='角色')
    login_date = models.DateTimeField(verbose_name='最后登录时间', null=True)
    create_date = models.DateTimeField(verbose_name='创建时间', auto_now_add=True)
    update_date = models.DateTimeField(verbose_name='更新时间', auto_now=True)

    class Meta:
        db_table = 'user'
        verbose_name = '用户'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.username
