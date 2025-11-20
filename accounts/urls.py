#newproject/urlsからルーティングされてくる
from django.urls import path
from . import views

from django.contrib.auth import views as auth_views

app_name = 'accounts'

urlpatterns = [
    #signup/のアクセスがあればviews.pyのSignUpviewを呼び出しsignup.htmlをレンダリングする。
    #トップページにあるナビゲーションのサインアップボタンからsignup/にアクセスされ、ページをレンダリングする。
    path('signup/',views.SignUpView.as_view(),name='signup'),

    #signup_success/のアクセスがあればviews.pyのSignUpSuccessViewを呼び出しsignup_success.htmlをレンダリングする。
    #サインアップページでサインアップの完了を表示するためだけにリダイレクトでアクセスされる。
    path('signup_success/',views.SignUpSuccessView.as_view(),name='signup_success'),

    #空URLのアクセスがあったとき、ログインページをレンダリングするLoginViewクラスが呼び出され、login.htmlをレンダリングする
    path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),

    #トップページのナビゲーションのログアウトボタンからlogout/のアクセスがあったとき、レンダリングクラスを呼び出しlogout.htmlをレンダリングする。
    path('logout/',auth_views.LogoutView.as_view(template_name='logout.html'),name='logout'),
]