from django.urls import path
<<<<<<< HEAD
from .views import home, generate_report, sales_dashboard_view

urlpatterns = [
    path('', home, name='home'),
    path('report/<str:report_type>/', generate_report, name='generate_report'),
]

=======
from .views import home, generate_report

urlpatterns = [
    path('', home, name='home'), 
    path('report/<str:report_type>/', generate_report, name='generate_report'),
]
>>>>>>> upstream/main
