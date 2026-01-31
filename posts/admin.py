from django.contrib import admin

from .models import Author, Category, Post,Tag
from .models import Report

admin.site.register(Report)
admin.site.register(Author)
admin.site.register(Category)

admin.site.register(Post)  
admin.site.register(Tag)  


