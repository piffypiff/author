from django.contrib import admin
from .models import Author, Article, Tag


# Встроенные статьи внутри автора
class ArticleInline(admin.TabularInline):
    model = Article
    extra = 1


# Админка для автора
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name", "email")
    inlines = [ArticleInline]


# Админка для тегов
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


# Админка для статей
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "display_tags")
    list_filter = ("author", "tags")
    search_fields = ("title", "content")
    filter_horizontal = ("tags",)  # <--- ✅ вот это даёт возможность выбирать теги вручную

    def display_tags(self, obj):
        """Показывает теги через запятую"""
        return ", ".join(tag.name for tag in obj.tags.all())

    display_tags.short_description = "Теги"
