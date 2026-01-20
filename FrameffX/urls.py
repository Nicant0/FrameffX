from django.contrib import admin
from django.urls import path, include
from rest_framework import routers

from users import views
from teachings.api.views import TeachingViewSet, TeachingCRUDView

router = routers.DefaultRouter()
router.register('teachings', TeachingViewSet, basename='teachings')
router.register('teachings-crud', TeachingCRUDView, basename='teachings-crud')

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home
    path('home/', views.HomeView.as_view(), name='home'),
    path('', views.LoginView.as_view(), name='login'),

    # CRUD Usuarios
    path('usuarios/create/', views.UsuariosCreateView.as_view(), name='usuarios_create'),
    path('usuarios/update/<int:pk>/', views.UsuariosUpdateView.as_view(), name='usuarios_update'),
    path('usuarios/delete/<int:pk>/', views.UsuariosDeleteView.as_view(), name='usuarios_delete'),
    path('usuarios/', views.UsuariosListView.as_view(), name='usuarios_list'),

    # Auth
    path('accounts/', include('allauth.urls')),

    # API
    path('api/', include(router.urls)),
]
