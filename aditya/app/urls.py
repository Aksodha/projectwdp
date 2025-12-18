from django.urls import path 
from .views import index,about,booking,menu,service,contact,team,login_view,register_view,logout_view
urlpatterns = [ 
 
path('',index,name='index'), 
 
path('about/',about,name='about'), 
 
path('booking/',booking,name='booking'), 
 
path('menu/',menu,name='menu'), 
 
path('service/',service,name='service'), 
 
path('contact/',contact,name='contact'),

path('team/',team,name='team'),

path('login/',login_view,name='login'),

path('register/',register_view,name='register'),

path('logout/',logout_view,name='logout'),
 
]
