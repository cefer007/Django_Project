from django.contrib import admin
from .models import Tag


from .models import Author, Category, Post

admin.site.register(Author)
admin.site.register(Category)
admin.site.register(Post)
admin.site.register(Tag)



