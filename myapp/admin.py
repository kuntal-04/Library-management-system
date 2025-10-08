from django.contrib import admin
from .models import *
# Register your models here.
class teacherView(admin.ModelAdmin):
    list_display = [
        'Firstname',
    ]
admin.site.register(teacher,teacherView)