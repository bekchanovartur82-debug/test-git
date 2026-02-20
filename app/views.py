from django.shortcuts import render, get_object_or_404
from .models import News


def news_list(request):
    news_list = News.objects.filter(status='PB').order_by('-publish_time')

    context = {
        'news_list': news_list,
    }
    return render(request, 'news/news_list.html', context)


def news_detail(request, id):
    news = get_object_or_404(News, id=id, status='PB')
    # или эквивалентно: status=News.Status.PUBLISHED

    context = {
        'news': news,           # ← лучше называть просто 'news', а не 'news_'
    }
    return render(request, 'news/news_detail.html', context)
    # ↑ здесь был неправильный шаблон → news_list.html вместо news_detail.html



def home_page(request):
    news_list = News.objects.filter(status='PB').order_by('-publish_time')

    context = {
        'news_list': news_list,
    }
    return render(request, 'news/home.html', context)



def uzb_page(request):
    news_list = News.objects.filter(status='PB').order_by('-publish_time')

    context = {
        'news_list': news_list,
    }
    return render(request, 'news/home.html', context)



def uzb_page(request):
    news_list = News.objects.filter(status='PB').order_by('-publish_time')

    context = {
        'news_list': news_list,
    }
    return render(request, 'news/uzb.html', context)