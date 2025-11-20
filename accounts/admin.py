#models.pyでユーザー管理を行う準備(customuserクラスの作成)をしてマイグレーション＆マイグレートをした後
#ここでcustomuserクラスをdjango管理サイトで扱えるように登録する。
#customuserクラスの登録記述ができたら、cmd内でcreatsuperuserしてaccountsアプリの管理サイトのスーパーユーザー登録をする。
#ユーザー登録後、このユーザー管理機能を利用するサインアップの仕組みを作るためにaccounts/templatesにサインアップHTMLを作る。
from django.contrib import admin

from .models import CustomUser

class CustomUserAdmin(admin.ModelAdmin):
    #レコード一覧にidとusernameを表示
    list_display = ('id','username')
    #idとusernameにはリンクを設定する
    list_display_links = ('id','username')

#django管理サイトにCustomUser,CustomUserAdminを登録する。
admin.site.register(CustomUser, CustomUserAdmin)