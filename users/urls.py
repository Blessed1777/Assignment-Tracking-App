from django.urls import path
from . import views # The . means from dis current directory(App) import all the views or connect the views to the url
urlpatterns = [
   path('', views.register, name="register"),   # Signup page


   path('login/', views.login_view, name="login"),   # Login page
   path('logout/', views.logout_view, name="logout"),   # Logout page
   path('dashboard/', views.dashboard, name="dashboard"),   # Dashboard page
]
