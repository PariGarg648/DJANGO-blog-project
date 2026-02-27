from django.contrib import admin
from .models import Post        #dot means that the directory is present in the current folder

admin.site.register(Post)       #to register our model to the admin site
