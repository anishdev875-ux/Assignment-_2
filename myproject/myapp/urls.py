from django.urls import path
from . import views

urlpatterns = [
    
     path('resume', views.resume, name='resume'),
    path('gallery/', views.image_gallery, name='gallery'),
    path('report/', views.student_report, name='report'),
    path('schedule/', views.weekly_schedule, name='schedule'),
    path('movies/', views.favorite_movies, name='movies'),
    path('hobbies/', views.hobbies, name='hobbies'),
    path('css/', views.css_styling, name='css'),
    path('table/', views.styled_table, name='table'),
    path('', views.hover_effect, name='hover'),
    path('div/', views.div_layout, name='div'),
]