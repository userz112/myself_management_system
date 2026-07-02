from django.db import migrations, models


def create_roles(apps, schema_editor):
    Role = apps.get_model('role', 'Role')
    Role.objects.create(name=1, description='拥有系统所有权限，仅限一人')
    Role.objects.create(name=2, description='拥有大部分管理权限')
    Role.objects.create(name=3, description='普通成员，基础操作权限')


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Role',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.IntegerField(choices=[(1, '超级管理员'), (2, '管理员'), (3, '成员')], verbose_name='角色等级')),
                ('description', models.CharField(blank=True, max_length=100, null=True, verbose_name='角色描述')),
                ('create_date', models.DateTimeField(auto_now_add=True, verbose_name='创建时间')),
                ('update_date', models.DateTimeField(auto_now=True, verbose_name='更新时间')),
            ],
            options={
                'verbose_name': '角色',
                'verbose_name_plural': '角色',
                'db_table': 'role',
            },
        ),
        migrations.RunPython(create_roles, migrations.RunPython.noop),
    ]
