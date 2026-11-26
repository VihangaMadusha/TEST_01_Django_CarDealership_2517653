from django.contrib import admin
from .models import Car, Enquiry, TestDrive

# This setup allows the admin to easily see and filter cars
class CarAdmin(admin.ModelAdmin):
    list_display = ('make', 'model', 'price', 'is_sold')
    list_filter = ('make', 'is_sold')
    search_fields = ('make', 'model')

admin.site.register(Car, CarAdmin)
admin.site.register(Enquiry)
admin.site.register(TestDrive)