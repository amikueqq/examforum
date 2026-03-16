from django.contrib import admin
from .models import Forum, Topic, Post   # ← это самая важная строка!

admin.site.register(Forum)
admin.site.register(Topic)
admin.site.register(Post)