from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from rest_framework.routers import DefaultRouter
from finance.views import TransactionViewSet, dashboard_summary, category_summary, monthly_trends

router = DefaultRouter()
router.register('transactions', TransactionViewSet)

def home(request):
    return HttpResponse("Backend is running 🚀")

urlpatterns = [
    path('', home), 
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/dashboard/summary/', dashboard_summary),
    path('api/dashboard/category-summary/', category_summary),
    path('api/dashboard/monthly-trends/', monthly_trends), ]