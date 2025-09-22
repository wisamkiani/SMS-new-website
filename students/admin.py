from django.contrib import admin
from .models import user,Course,Student


# Register your models here.
admin.site.register (user)
admin.site.register(Course)  
admin.site.register(Student)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'level', 'duration']



