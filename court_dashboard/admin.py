from django.contrib import admin
from .models import CourtQueryLog

@admin.register(CourtQueryLog)
class CourtQueryLogAdmin(admin.ModelAdmin):
    list_display = ['case_type', 'case_number', 'court_name', 'year', 'timestamp']
    list_filter = ['court_name', 'year', 'timestamp']
    search_fields = ['case_number', 'court_name']
    readonly_fields = ['timestamp']
    
    fieldsets = (
        ('Case Information', {
            'fields': ('case_type', 'case_number', 'court_name', 'year')
        }),
        ('System Data', {
            'fields': ('timestamp', 'raw_response'),
            'classes': ('collapse',)
        }),
    )
