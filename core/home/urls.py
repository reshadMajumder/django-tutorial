


from django.urls import path
from .views import result
from contact.views import contact

from .views import course_list


urlpatterns = [
    path('result/', result, name='result'),
    path('course-list/', course_list, name='course_list'),
    path('course-list/<int:id>/', course_list, name='course_detail'),


]
