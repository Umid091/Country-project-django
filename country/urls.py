from django.urls import path
from .views import list_view, Detail_view, Create_country, UpdateCountryView, Deleteview

urlpatterns = [

    path('index/', list_view.as_view(), name='index'),
    path('detail/<int:id>/',Detail_view.as_view(),name='detail'),
    path('create/', Create_country.as_view(),name='create'),
    path('update/<int:id>/',UpdateCountryView.as_view(),name='update'),
    path('delete/<int:id>',Deleteview.as_view(),name='delete')

]
