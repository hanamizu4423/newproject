from django.shortcuts import render
from django.views.generic import CreateView,TemplateView
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy

#urls.pyでsignup/へのアクセスがあれば呼び出される。サインアップページをレンダリングするクラス。
class SignUpView(CreateView):
    form_class = CustomUserCreationForm

    template_name = "signup.html"

    #signup.htmlでサインアップが完了した場合、完了ページのsignup_success.htmlにリダイレクトするようになっている。
    success_url = reverse_lazy('accounts:signup_success')

    #ここでサインアップ時(アカウント作成)に入力されたユーザ名とパスワードをデータベースに登録する。
    def form_valid(self, form):
        user = form.save()
        self.object = user
        return super().form_valid(form)

#urls.pyから直接呼び出されることはなく、signup.htmlからサインアップ完了時にリダイレクトされて呼び出される。
class SignUpSuccessView(TemplateView):
    template_name = "signup_success.html"