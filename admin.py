#admin.py
from django.contrib import admin
from .models import Assessment, StressRecord, Doctor, Feedback, CustomQuestion, SystemSettings

@admin.register(SystemSettings)
class SystemSettingsAdmin(admin.ModelAdmin):
    list_display = ('enable_notifications', 'stress_threshold', 'export_format')

@admin.register(CustomQuestion)
class CustomQuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'category', 'position')
    list_filter = ('category',)
    search_fields = ('question_text',)

@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ['user', 'result', 'score', 'date_created']
    list_filter = ['result', 'date_created']
    search_fields = ['user__username', 'result']

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'location', 'contact')
    search_fields = ('name', 'specialization')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'subject')
    search_fields = ('user__username', 'subject')

@admin.register(StressRecord)
class StressRecordAdmin(admin.ModelAdmin):
    list_display = ['user', 'score', 'timestamp']
    search_fields = ['user__username', 'score']
    ordering = ['-timestamp']
