
from django.contrib import admin
from django.urls import path, include
from  . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    # path("login", views.index, name='login'),
    # path("log", views.Return, name='log'),
    # path("saveenquiry", views.saveenquiry, name='saveenquiry'),
    
    path('api/', include('api.urls')),
    
    
    
    # path("saveenquiry", views.saveenquiry, name='saveenquiry'),
    






    # path("index_1", views.index_1, name='index_1'),
    # path("index_2", views.index_2, name='index_2'),
    # path("index_3", views.index_3, name='index_3'),
    # path("index_4", views.index_4, name='index_4'),
    # path("index_5", views.index_5, name='index_5'),
    # path("index_6", views.index_6, name='index_6'),
    # path("index_7", views.index_7, name='index_7'),
    # path("index_8", views.index_8, name='index_8'),
    # path("index_9", views.index_9, name='index_9'),
]
