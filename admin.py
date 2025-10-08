from django.contrib import admin
from .models import Departments,Tutors,Booking
admin.site.register(Departments),
admin.site.register(Tutors),
class BookingAdmin(admin.ModelAdmin):
    list_display=('id','s_name','s_phone','s_email','tutor_name','booking_date','booking_on')
admin.site.register(Booking,BookingAdmin),