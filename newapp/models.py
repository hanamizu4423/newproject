#p424
#p424
from django.db import models
from django.contrib.auth.models import AbstractUser
from accounts.models import CustomUser

class Category(models.Model):
    title = models.CharField(
        verbose_name='カテゴリ',
        max_length=20
    )

    #オブジェクトを文字列に変換して返す
    def __str__(self):
        return self.title

#投稿されたデータを管理するモデル。
class PhotoPost(models.Model):
    user = models.ForeignKey(
        CustomUser,
        verbose_name='ユーザー',
        on_delete=models.CASCADE
    )

    Category = models.ForeignKey(
        Category,
        verbose_name='カテゴリ',
        on_delete=models.PROTECT
    )

    title = models.CharField(
        verbose_name='商品名',
        max_length=200
    )

    price = models.IntegerField(
        verbose_name='価格',
    )

    comment = models.TextField(
        verbose_name='コメント',
    )

    image1 = models.ImageField(
        verbose_name='イメージ１',
        upload_to='photos'
    )

    image2 = models.ImageField(
        verbose_name='イメージ２',
        upload_to='photos',
        blank=True,
        null=True
    )

    posted_at = models.DateField(
        verbose_name='投稿日時',
        auto_now_add = True
    )

    like = models.IntegerField(
        verbose_name='お気に入り',
        null=True,
        default=0,
    )

    #未購入状態はデフォルトでFalseになっている。
    is_sold = models.BooleanField(default=False)


    #オブジェクトを文字型にして返す。
    def __str__(self):
        return self.title