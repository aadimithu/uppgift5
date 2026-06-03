from django.contrib import admin
from .models import course


# Register your models here.
@admin.register(course)
class courseAdmin(admin.ModelAdmin):
    list_display = ['course_id', 'course_name', 'teacher_name', 'course_duration', 'course_fee', 'seats']