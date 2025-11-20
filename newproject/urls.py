"""
URL configuration for newproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

#パスワードリセットのためのインポート
from django.contrib.auth  import views as auth_views



#DBの写真を表示するためのモジュールインポートp466
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    #トップページなどのレンダリング機能を持つnewapp/urlsへのルーティング
    path('',include('newapp.urls')),

    #ログイン・サインインページなどのレンダリング機能を持つaccounts/urlsへのルーティング
    #accounts/urlsにルーティングされるということはaccounts/urls.pyを作成する必要がある。
    #空URLにアクセスすると、最初にログインページに飛ぶ。ログインされていたならnewapp/urlsのルーティングがされる。
    path('',include('accounts.urls')),

    #以下はパスワードリセットのためのURLパターンになる
    #パスワードリセット申し込みページ
    path('password_reset/',auth_views.PasswordResetView.as_view(template_name="password_reset.html"),name='password_reset'),
    #リセット申し込みメールの送信完了ページ
    path('password_reset/done/',auth_views.PasswordResetDoneView.as_view(template_name="password_reset_sent.html"),name='password_reset_done'),
    #パスワードリセットページ
    #メールに添付されているパスリセットURLにアクセスする機能passwordresetconfirmviewは、project内のurls.pyに入れないと使えないから、パスワードリセットのためのURLパターンはこのディレクトリに書かれている。
    #このdjangoのクラスが、メールにパスワードリセット用のＵＲＬを作ってくれる。
    path('reset/<uidb64>/<token>',auth_views.PasswordResetConfirmView.as_view(template_name="password_reset_form.html"),name='password_reset_confirm'),
    #パスワードリセット完了ページ
    path('reset/done/',auth_views.PasswordResetCompleteView.as_view(template_name="password_reset_done.html"),name='password_reset_complete'),
]

#p466 urlpatternsにmediaフォルダのURLパターンを追加
#これがないと、/media/へのアクセスをmediaフォルダにリダイレクトできない。
urlpatterns += static(
    settings.MEDIA_URL,document_root=settings.MEDIA_ROOT
)