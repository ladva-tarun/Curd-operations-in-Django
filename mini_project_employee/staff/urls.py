from django.urls import path
from.import views

urlpatterns = [
  path('', views.index, name='index'),
  path('add_employee',views.add_employee,name='add_employee'),
  path('view_employee', views.view_employee, name='view_employee'),
  path('update_employee/<int:id>', views.update_employee, name='update_employee'),
  path('delete_employee/<int:id>',views.delete_employee,name="delete_employee"),
  path('about_us/', views.about_us, name='about_us'),
  path('contact_us/', views.contact_us, name='contact_us'),  


]