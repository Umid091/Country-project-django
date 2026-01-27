from django.urls import path
from . import views

urlpatterns =[

    path('', views.RegisterView.as_view(), name='register'),
    path('login/',views.LoginView.as_view(),name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('verfy_email/',views.Verfy_Email.as_view(),name='verfy_email')

]

