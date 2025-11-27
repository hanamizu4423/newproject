from django.shortcuts import render,redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.views.generic import TemplateView,ListView,UpdateView


#p455追記 forms.pyのmodelsモジュールからデータベースのPhotoPostをインポート
from .models import PhotoPost

#以下444追記
from django.views.generic import CreateView , FormView
from django.urls import reverse_lazy,reverse
from .forms import PhotoPostForm,ContactForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import EmailMessage

#490追記
from django.views.generic import DetailView

#p507追記 削除のために使う
from django.views.generic import DeleteView


# Create your views here.
#index.htmlをレンダリングするクラス。urls.pyで呼び出されて使用される。
class IndexView(ListView):
    template_name = 'index.html'

    #データベースのPhotopostのオブジェクトにorder_byを適応して投稿日時の降順で並べ替えている。
    queryset = PhotoPost.objects.order_by('-posted_at')

    #1ページに表示するレコードの件数
    paginate_by = 9
    
    

#ユーザー投稿一覧のビュー
#上のクラスと同じ働き。作られたURLに機能を持たせる。
class UserView(ListView):
    template_name = 'index.html'

    paginate_by = 9

    def get_queryset(self):
        user_id = self.kwargs['user']

        user_list = PhotoPost.objects.filter(
            user=user_id).order_by('-posted_at')
        
        return user_list

#444追記
@method_decorator(login_required,name='dispatch')
class CreatePhotoView(CreateView):
    form_class = PhotoPostForm
    template_name = "post_photo.html"
    success_url = reverse_lazy('newapp:post_done')
    def form_valid(self,form):
        postdata = form.save(commit=False)
        postdata.user = self.request.user
        postdata.save()
        return super().form_valid(form)

#p449
#投稿完了ページpost_success.htmlをレンダリングする
class PostSuccessView(TemplateView):
    template_name = 'post_success.html'
    

#p476　カテゴリページのビュー。
#photo/urlsで使われ、間接的にphoto/photos_list.htmlでも使用されるクラス。
class CategoryView(ListView):
    #index.htmlをレンダリングする。
    template_name = 'index.html'

    paginate_by = 9

    #クエリ実行。
    def get_queryset(self):
        Category_id = self.kwargs['Category']
        #カテゴライズだけはreturn以外と共通していないため、returnと同じ名前なら名前はなんでもいい
        categorise =  PhotoPost.objects.filter(
            Category=Category_id).order_by('-posted_at')
        return categorise

class DetailView(DetailView):
    template_name = 'detail.html'
    model = PhotoPost

#p498 mypage/へのアクセスがあれば、urls.pyを通してこのMypageViewクラスが呼び出される。
class MypageView(ListView):
    #mypage.htmlをレンダリングする
    template_name = 'mypage.html'

    paginate_by = 9

    #クエリを実行する場所
    def get_queryset(self):

        #user名を取り出す
        queryset = PhotoPost.objects.filter(
            user=self.request.user).order_by('-posted_at')
        return queryset

# views.py の MyBookmarkView をこのコードに完全に置き換える

class MyBookmarkView(LoginRequiredMixin, ListView):
    template_name = 'mybookmark_page.html'
    
    # ページネーションの正しいプロパティは 'paginate_by' です
    paginate_by = 9 

    def get_queryset(self):
        # ログイン中のユーザーを取得
        user = self.request.user
        
        # ユーザーのブックマークIDリストを取得
        bookmarked_ids = user.my_list_data

        # ブックマークが空リストの場合、DBクエリでエラーになるのを防ぐ
        if not bookmarked_ids:
            return PhotoPost.objects.none() 

        # pk（プライマリキー）がリストに含まれるレコードのみを抽出
        queryset = PhotoPost.objects.filter(
            pk__in=bookmarked_ids
        ).order_by('-posted_at')

        return queryset
        


	

#p507urls.pyを通してこのPhotoDeleteViewクラスが呼び出される
class PhotoDeleteView(DeleteView):
    #PhotoPostというデータベースを操作対象にする
    model = PhotoPost

    #photo_delete.htmlをレンダリングする
    template_name = 'photo_delete.html'

    #処理完了後に、マイページにリダイレクトする
    success_url = reverse_lazy('newapp:mypage')

    #レコードの削除を行う
    def delete(self,request, *args,**kwargs):
        #<pk>のレコードが渡される。
        return super().delete(request, *args , **kwargs)

#上書きクラス。購入完了のページに誘導するのと同時に、テーブルをsold outに書き換える。
class ShopBuyView(UpdateView):
    template_name = 'buy_page.html'
    model = PhotoPost
    form_class = PhotoPostForm
    
    #postメソッドが実行されたとき(ボタンが押されたとき)
    def post(self,request, *args,**kwargs):
        self.object = self.get_object()

        #購入状態を表すis_soldに、購入済みを表すTrueを代入する。
        self.object.is_sold = True

        self.object.image1 = 'img/sold.jpg'

        self.object.save()

        success_url = reverse('newapp:success',kwargs={'pk':self.object.pk})

        return redirect(success_url)

class FavoriteView(UpdateView):
    model = PhotoPost
    form_class = PhotoPostForm

    def post(self,request,pk):
        self.object = self.get_object()
        if self.object.like is None:
            self.object.like = 0

        self.object.like = self.object.like + 1
        self.object.save()
        return redirect('newapp:photo_detail',pk=pk)

class ListFavoriteView(UpdateView):
    model=PhotoPost
    form_class=PhotoPostForm

    def post(self,request,pk):
        self.object = self.get_object()
        if self.object.like is None:
            self.object.like = 0
        self.object.like = self.object.like + 1
        self.object.save()
        return redirect('newapp:index')

class ListBookmarkView(LoginRequiredMixin, View):
    # HTMLのonclick(リンク移動)で動くように get メソッドを使います
    def get(self, request, pk, *args, **kwargs):
        # 1. ログイン中のユーザーを取得
        user = request.user
        
        # 2. ユーザーの持っているリスト(my_list_data)を取得
        # ※JSONFieldは自動でPythonのリストとして扱えます
        current_list = user.my_list_data
        
        # 3. 既にブックマーク済みかチェック (重複登録を防ぐ)
        if pk not in current_list:
            # 4. リストに写真のID(pk)を追加
            current_list.append(pk)
            
            # 5. リストを更新して保存
            user.my_list_data = current_list
            user.save()
        
        # 6. 元の画面(一覧ページなど)に戻る
        return redirect('newapp:index')

class SuccessView(TemplateView):
    template_name = 'buy_success.html'

class ContactView(FormView):
    template_name = 'contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('newapp:contact')

    def form_valid(self,form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']
        subject = 'お問い合わせ:{}'.format(title)
        message = '送信者名：{0}\n メールアドレス: {1}\n タイトル:{2}\n メッセージ\n{3}'.format(name, email , title ,message)

        from_email = 'kmm2559311@stu.o-hara.ac.jp'

        to_list = ['kmm2559311@stu.o-hara.ac.jp']
        message = EmailMessage(subject=subject,body=message,from_email=from_email,to=to_list,)
        message.send()
        messages.success(self.request,'お問い合わせは正常に送信されました。')
        return super().form_valid(form)