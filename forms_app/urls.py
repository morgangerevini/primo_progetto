from django.urls import path
from forms_app.views import contatti
from django.contrib import admin

app_name="forms_app"

urlpatterns = [
    path('contattaci/', contatti, name='contatto'),

]




