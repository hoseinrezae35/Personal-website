from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [

    path('', views.HomeView.as_view(), name='index'),
    path('contact', views.ContactView.as_view(), name='contact'),
    path('about', views.AboutView.as_view(), name='about'),
    path('service', views.ServiceView.as_view(), name='service'),
    path('portfolio', views.PortfolioView.as_view(), name='portfolio'),
    path('blog', views.BlogView.as_view(), name='blog'),
    path('contact-me', views.ContactMeView.as_view(), name='contact-me'),
    path('blog-detail/<int:pk>', views.BlogDetailView.as_view(), name='blog-detail'),
    path('service-detail/<int:pk>', views.ServiceDetailView.as_view(), name='service-detail'),
    path('portfolio-detail/<int:pk>', views.PortfolioDetailView.as_view(), name='portfolio-detail'),

]
