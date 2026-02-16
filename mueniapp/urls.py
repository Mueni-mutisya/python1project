from django.urls import path
from mueniapp import views
urlpatterns = [
path('',views.home,name='index'),
path('about/',views.aboutus,name='about'),
path('contact/',views.contactus,name='contact'),
]