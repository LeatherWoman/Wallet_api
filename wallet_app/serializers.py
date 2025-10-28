from decimal import Decimal
from typing import Any, Dict

from rest_framework import serializers

from .models import Wallet, Operation


class WalletSerializer(serializers.ModelSerializer):
    """Сериализатор для кошелька."""
    
    class Meta:
        model = Wallet
        fields = ['id', 'balance', 'created_at', 'updated_at']
        read_only_fields = ['id', 'balance', 'created_at', 'updated_at']


class OperationSerializer(serializers.ModelSerializer):
    """Сериализатор для операций."""
    
    class Meta:
        model = Operation
        fields = ['operation_type', 'amount']
    
    def validate_amount(self, value: Decimal) -> Decimal:
        """Валидация суммы операции."""
        if value <= Decimal('0'):
            raise serializers.ValidationError("Сумма должна быть положительной.")
        return value

    def validate(self, attrs: Dict[str, Any]) -> Dict[str, Any]:
        """Дополнительная валидация для операции списания."""
        wallet = self.context['wallet']
        operation_type = attrs['operation_type']
        amount = attrs['amount']
        
        if operation_type == Operation.OperationType.WITHDRAW:
            if wallet.balance < amount:
                raise serializers.ValidationError(
                    "Недостаточно средств на счете."
                )
        
        return attrs