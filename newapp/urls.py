from django.urls import path
from . import views
from .views import ShopBuyView,UpdateView

app_name = 'newapp'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    
    #446追記
    #写真投稿ページへのアクセスはviewsモジュールのCreatPhotoViewを実行
    path('post/',views.CreatePhotoView.as_view(),name='post'),

    #450追記
    #投稿完了ページへのアクセスはviewsモジュールのPostSuccessViewを実行。
    #views.pyのPostSuccessViewは、投稿完了ページpost_success.htmlをレンダリングする機能を持つ。
    path('post_done/',views.PostSuccessView.as_view(),name='post_done'),

    #カテゴリ一覧ページ
    #photos_listにあるURLパターンの本体はここで作られている。
    #photos/5のURLでアクセスされたとき、photo/<int:category>の部分でcategoryviewクラスでなんとかしてデータベースのクエリを実行して対象のカテゴリのレコードを抽出する。
    #CategoryViewはまだないので、後に作る必要がある。
    #views urls photos_listで共通して使用されるCategoryは、大文字小文字を区別しているため、必ず一致させること。
    path('photos/<int:Category>',
         views.CategoryView.as_view(),
         name='photos_cat'),

    #上記のユーザー投稿一覧ページに推移する版
    path('user-list/<int:user>',
         views.UserView.as_view(),
         name = 'user_list'),

    #詳細ページ
    #photos_listにあるURLパターンの本体
    #views urls photos_listで共通して使用される。
    path('photo-detail/<int:pk>',
         views.DetailView.as_view(),
         name = 'photo_detail'),

     #マイページp497
     # mypage/ へのアクセスはMypageViewを実行する。
     #viewsにHTMLをレンダリングするMypageViewクラスを作る必要がある。
     path('mypage/',views.MypageView.as_view(),name='mypage'),

     #p505 投稿写真の削除
     #テーブルのIDである<int:pk>を、DetailViewに渡す。
     path('photo/<int:pk>/delete/',views.PhotoDeleteView.as_view(),name = 'photo_delete'),

     #購入処理
     #編集対象の商品のプライマリキーを取得するため<int:pk>を入れる。
     path('photo/<int:pk>/buy/',views.ShopBuyView.as_view(),name='buy'),

     path('photo/<int:pk>/buy/success',views.SuccessView.as_view(),name='success'),

     #問い合わせ用のURLパターン
     path('contact/',views.ContactView.as_view(),name='contact'),

     #詳細ページのいいね機能。詳細ページのボタンからまずここにくる。そしていいね機能をもつFavoriteViewクラスを実行。
     path('photo/<int:pk>/favorite/',views.FavoriteView.as_view(),name='favorite'),

     path('photo/<int:pk>/list_favorite',views.ListFavoriteView.as_view(),name='list_favorite'),

     path('photo/<int:pk>/list_bookmark',views.ListBookmarkView.as_view(),name='bookmark'),

     path('bookmark_page/',views.MyBookmarkView.as_view(),name='mybookmark_page'),
]  