from django.contrib import admin
from django.urls import path 
from myapp import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'),
    path('contacts/',views.contacts,name='contacts'),
    path('liscence_policy/',views.liscence_policy,name='liscence_policy'),
    path('user_agreement/',views.user_agreement,name='user_agreement'),
    path('data_security/',views.data_security,name='data_security'),
    path('dashboard/',views.dashboard,name='dashboard'),
    
    
]