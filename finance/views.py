from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Sum
from django.db.models.functions import TruncMonth

from .models import Transaction
from .serializers import TransactionSerializer
from .permissions import RoleBasedPermission


# 🔹 CRUD + FILTERING API
class TransactionViewSet(ModelViewSet):
    queryset = Transaction.objects.all()   
    serializer_class = TransactionSerializer
    permission_classes = [RoleBasedPermission]

    def get_queryset(self):
        queryset = super().get_queryset()

        type_param = self.request.query_params.get('type')
        category = self.request.query_params.get('category')
        date = self.request.query_params.get('date')

        if type_param:
            queryset = queryset.filter(type=type_param)

        if category:
            queryset = queryset.filter(category__icontains=category)

        if date:
            queryset = queryset.filter(date=date)

        return queryset


# 🔹 Dashboard Summary
@api_view(['GET'])
def dashboard_summary(request):
    income = Transaction.objects.filter(type='income').aggregate(total=Sum('amount'))['total'] or 0
    expense = Transaction.objects.filter(type='expense').aggregate(total=Sum('amount'))['total'] or 0

    return Response({
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    })


# 🔹 Category Summary
@api_view(['GET'])
def category_summary(request):
    data = (
        Transaction.objects
        .values('category')
        .annotate(total=Sum('amount'))
    )
    return Response(data)


# 🔹 Monthly Trends
@api_view(['GET'])
def monthly_trends(request):
    data = (
        Transaction.objects
        .annotate(month=TruncMonth('date'))
        .values('month')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )
    return Response(data)