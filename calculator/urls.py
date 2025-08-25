"""
URL configuration for calculator project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from calc.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/',Index.as_view()),
    path('add/',Addition.as_view()),
    path('sub/',Subtraction.as_view()),
    path('div/',Division.as_view()),
    path('multiply/',Multiply.as_view()),
    path('area_triangle.html/',Area_triangle.as_view()),  
    path('area_circle/',Area_circle.as_view()),
    path('addview/',Add_display_view.as_view()),
    path('subview/',Sub_display_view.as_view()),
    path('multipltview/',Multiply_display_view.as_view()),
    path('divview/',div_display_view.as_view()),
    path('circleview/',Area_circle_display_view.as_view()),
    path('triangleview/',Area_triangle_view.as_view()),
    path('adddelete/<int:id>',Add_delete_view.as_view()), 
    #<int:id> : used to add id ,here an id data is passing through the url 
    path('subdelete/<int:id>',Sub_delete_view.as_view()),
    path('multiplydelete/<int:id>',multiply_delete_view.as_view()),
    path('employee_view/',employee_display_view.as_view()),
    path('filmcreate/',film_create.as_view()),
    path('filmview/',display_film.as_view()),
    path('filmdisplay/',display_film.as_view()),
    path('details/<int:id>',film_detailview.as_view()),
    path('filmupdate/<int:id>',film_update.as_view()),

]



