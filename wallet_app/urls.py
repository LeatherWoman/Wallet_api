from django.urls import path
from . import views

app_name = 'wallet_app'

urlpatterns = [
    path('api/v1/health/', views.HealthCheckView.as_view(), name='health-check'),
    path('api/v1/wallets/<uuid:wallet_uuid>', 
         views.WalletDetailView.as_view(), 
         name='wallet-detail'),
    path('api/v1/wallets/<uuid:wallet_uuid>/operation', 
         views.WalletOperationView.as_view(), 
         name='wallet-operation'),
]