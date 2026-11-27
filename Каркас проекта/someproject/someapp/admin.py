from django.contrib import admin
from .models import UserWithPhone, Course, Request

@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'transport', 'start_date', 'status')
    list_filter = ('status', 'transport', 'payment_method') 
    search_fields = ('user__username', 'user__phone') 
    list_editable = ('status',) 
    list_per_page = 10 

admin.site.register(UserWithPhone)
admin.site.register(Course)