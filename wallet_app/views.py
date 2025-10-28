from typing import Any
from decimal import Decimal

from django.db import transaction
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request

from .models import Wallet, Operation
from .serializers import WalletSerializer, OperationSerializer


@method_decorator(never_cache, name='dispatch')
class WalletDetailView(APIView):
    """Представление для получения информации о кошельке."""
    
    def get(self, request: Request, wallet_uuid: str) -> Response:
        """Получить баланс кошелька."""
        wallet = get_object_or_404(Wallet, id=wallet_uuid)
        serializer = WalletSerializer(wallet)
        return Response(serializer.data)


@method_decorator(never_cache, name='dispatch')
class WalletOperationView(APIView):
    """Представление для выполнения операций с кошельком."""
    
    def post(self, request: Request, wallet_uuid: str) -> Response:
        """Выполнить операцию с кошельком."""
        wallet = get_object_or_404(Wallet, id=wallet_uuid)
        serializer = OperationSerializer(
            data=request.data,
            context={'wallet': wallet}
        )
        
        if not serializer.is_valid():
            return Response(
                serializer.errors, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            with transaction.atomic():
                # Блокируем кошелек для предотвращения race condition
                locked_wallet = Wallet.objects.select_for_update().get(id=wallet_uuid)
                self._perform_operation(locked_wallet, serializer.validated_data)
                
            return Response({'status': 'success'}, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )
    
    def _perform_operation(self, wallet: Wallet, operation_data: dict) -> None:
        """Выполнить операцию с кошельком."""
        operation_type = operation_data['operation_type']
        amount = operation_data['amount']
        
        if operation_type == Operation.OperationType.DEPOSIT:
            wallet.balance += amount
        elif operation_type == Operation.OperationType.WITHDRAW:
            wallet.balance -= amount
        
        wallet.save()
        
        # Создаем запись об операции
        Operation.objects.create(
            wallet=wallet,
            operation_type=operation_type,
            amount=amount
        )

class HealthCheckView(APIView):
    """Health check endpoint."""
    
    def get(self, request):
        return Response({"status": "healthy"}, status=status.HTTP_200_OK)
