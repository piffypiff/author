from django.shortcuts import render
from .models import Article

def article_list(request):
    articles = Article.objects.all().prefetch_related('tags', 'author')
    return render(request, 'authorinvalidapp/article_list.html', {'articles': articles})
