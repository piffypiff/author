from django.contrib import admin
from .models import Author, Article


# Встроенное отображение статей прямо в карточке автора
class ArticleInline(admin.TabularInline):
    model = Article
    extra = 1


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name", "email")
    inlines = [ArticleInline]


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "author")


# Register your models here.
