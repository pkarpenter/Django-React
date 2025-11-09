# #api/urls.py
# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import MyModelViewSet

# router = DefaultRouter()
# router.register(r'mymodels', MyModelViewSet)

# urlpatterns = [
#     path('', include(router.urls)),
# ]



# api/urls.py
from django.urls import path
from .views import hello

urlpatterns = [
    path('hello/', hello),
    # path('hello/', hello_api),  # /api/hello/
]
