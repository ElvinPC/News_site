from django.shortcuts import render, redirect
# from django.http import HttpResponse
# from unicodedata import category
from .models import *
from configapp.forms import *
from .forms import SearchForm


from .models import News, Category
def index(request):
    news = News.objects.all()
    category = Category.objects.all()
    query = ""

    if request.method == "POST":
        form = SearchForm(request.POST)
        if form.is_valid():
            query = form.cleaned_data.get("title")
            if query:
                news = news.filter(title__icontains=query)
    else:
        form = SearchForm()

    context = {
        "news": news,
        "category": category,
        "form": form,
        "query": query,
        "title": "NEWS TITLE"
    }
    return render(request, 'index.html', context)
# def index(request):
#     query = request.GET.get('q')  # input name="q" dagi qiymat
#     news = News.objects.all()
#
#     if query:  # agar qidiruv so‘zi bo‘lsa
#         news = news.filter(title__icontains=query)  # faqat title bo‘yicha filter
#         if not news.exists():  # agar hech nima topilmasa
#             return render(request, 'index.html', {
#                 'news': [],
#                 'category': Category.objects.all(),
#                 'title': 'NEWS TITLE',
#                 'query': query,
#                 'message': f'"{query}" bo‘yicha natija topilmadi.'
#             })
#
#     context = {
#         'news': news,
#         'category': Category.objects.all(),
#         'title': 'NEWS TITLE',
#         'query': query
#     }
#     return render(request, 'index.html', context)

# def index(request):
#     # s="<h1>Newslar </h1> \n"
#     if request.method =="POST":
#         data =request.POST
#         # form =
#         news = News.objects.all()
#         category = Category.objects.all()
#         context = {
#             "news": news,
#             "category": category,
#             "title": "NEWS TITLE"
#          }
#     # for item in news:
#     #     s+=f"<h3> NEWS:{item.title} context:{item.context} </h3> \n <hr>"
#     return render(request, 'index.html', context=context)



def add_news(request):
    if request.method == 'POST':
        form = NewsForm(request.POST, request.FILES)
        if form.is_valid():
            News.objects.create(**form.cleaned_data)
            return redirect('home')  # yoki 'index'
    else:
        form = NewsForm()

    return render(request, 'add_news.html', {'form': form})


def category_view(request, pk):
    category = Category.objects.all()
    news = News.objects.filter(category_id=pk)

    context = {
        "news": news,
        "category": category,
        "title": f"Category {pk}"
    }
    return render(request, 'index.html', context)
