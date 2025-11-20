#p431
from django.contrib import admin

from .models import Category,PhotoPost


#管理ページのレコード一覧に表示するカラムを設定するクラス
class CategoryAdmin(admin.ModelAdmin):
    
    #レコード一覧にidとtitleを表示
    list_display=('id','title')

    #表示するカラムにリンク設定
    list_display_links=('id','title')

#管理ページのレコード一覧に表示するカラムを設定するクラス
class PhotoPostAdmin(admin.ModelAdmin):
    #レコード一覧にidとtitleを表示
    list_display =('id','title')
    #表示するカラムにリンクを設定
    list_display_links=('id','title')

#django管理サイトにCategory,CategoryAdminを登録する
admin.site.register(Category,CategoryAdmin)

#Django管理サイトにPhotopost,PhotoPostAdminを登録する
admin.site.register(PhotoPost,PhotoPostAdmin)