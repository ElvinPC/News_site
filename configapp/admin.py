from django.contrib import admin
from .models import *
class NewsAdmin(admin.ModelAdmin):
    list_display=('id','title','created_ed','updated_ed','is_bool')
    # list_display_link =['title','created_ed']
    # search_field= ['title']
    list_editable = ['is_bool']

admin.site.register(News,NewsAdmin)
admin.site.register(Category)
