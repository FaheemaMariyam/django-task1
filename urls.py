from django.urls import path
from . import views
from .views import HomeView
urlpatterns=[
    # path('',views.index,name='home'),
    path('',HomeView.as_view(),name='home'),
    path('about',views.about,name='about'),
    path('department',views.department,name='department'),
    path('tutor',views.tutor,name='tutor'),
    path('booking',views.booking,name='booking'),
    path('students',views.students,name='students'),
    path('students/<int:student_id>',views.student_details,name='student_details'),
    path('contact',views.contact,name='contact'),


]