from django.contrib import admin
from unicodedata import category

from  .models import Category,News
# Register your models here.



@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'category', 'status']   # убрал published_time и created_time, если их нет
    list_filter = ['status']                                 # убрал несуществующие поля
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title']                                # было пустым — теперь нормально
    ordering = ('-title',)                                   # было 'titile' → исправил на 'title'
    # date_hierarchy = 'published_time'                      # закомментируй или удали, пока не уверен в поле

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id','name']
    search_fields = ['name']