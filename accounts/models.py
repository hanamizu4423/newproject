#ユーザー管理を行うために必要。p363
#settings.pyでCustomUserの登録をしたら、makemigrationsとmigrateをしてDBを作る。
from django.db import models

from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    my_list_data = models.JSONField(
        default=list, 
        verbose_name='ブックマーク', 
        null=True, 
        blank=True # フォームでの空欄も許可
    )