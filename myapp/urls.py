
from django.contrib import admin
from django.urls import include, path
from myapp import views

urlpatterns = [
    path('error/', views.error, name='error'),
    path('details/', views.details, name='details'),
    path('blog/', views.blog, name='blog'),
    path('index/', views.index, name='index'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('service/', views.service, name='service'),
    path('starter/', views.starter, name='starter'),
    path('show/', views.show, name='show'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('edit/<int:id>/', views.edit, name='edit'),
    path('add/', views.add_contact, name='add'),
    path('admin/', admin.site.urls),
    path('register/', views.register, name='register'),
    path('', views.register, name='home-register'),
    path('login/', views.login_view, name='login'),
]
