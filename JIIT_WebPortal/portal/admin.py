from django.contrib import admin
from .models import Student, Subject


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        'student_id',
        'name',
        'roll_number',
        'email',
        'branch',
        'semester'
    )
    search_fields = ('name', 'roll_number', 'student_id')


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = (
        'subject_id',
        'subject_code',
        'subject_name',
        'credits',
        'student'
    )
    search_fields = ('subject_code', 'subject_name')