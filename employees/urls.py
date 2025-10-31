
from django.urls import path
from .views import EmployeeListView, EmployeeRetrieveView

urlpatterns = [
    path("",EmployeeListView.as_view() , name ="EmployeeView"),
    path("<int:pk>/",EmployeeRetrieveView.as_view() , name ="EmployeeRetrieveView"),
]
