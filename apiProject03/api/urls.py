from django.urls import path
# from .views import StudentAPI

from .views import StudentListCreateAPI,StudentRetrieveUpdateDeleteAPI

urlpatterns=[
    path('students/',StudentListCreateAPI.as_view()),#for get and post
    path('students/<int:pk>/',StudentRetrieveUpdateDeleteAPI.as_view())# for update and delete
]





# urlpatterns=[
#     path('students/',StudentAPI.as_view()),#for get and post
#     path('students/<int:pk>/',StudentAPI.as_view())# for update and delete
# ]
