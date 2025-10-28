import uuid
from decimal import Decimal
from typing import TYPE_CHECKING, Literal

from django.db import models
from django.core.validators import MinValueValidator

if TYPE_CHECKING:
    from django.db.models.manager import Manager


class Wallet(models.Model):
    """Модель кошелька с балансом."""
    
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="UUID"
    )
    balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[MinValueValidator(Decimal('0.00'))],
        verbose_name="Баланс"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )

    # Аннотация для менеджера операций
    operations: 'Manager[Operation]'

    class Meta:
        verbose_name = "Кошелек"
        verbose_name_plural = "Кошельки"
        db_table = "wallets"

    def __str__(self) -> str:
        return f"Wallet {self.id} - {self.balance}"


class Operation(models.Model):
    """Модель операции над кошельком."""
    
    class OperationType(models.TextChoices):
        DEPOSIT = 'DEPOSIT', 'Пополнение'
        WITHDRAW = 'WITHDRAW', 'Списание'

    wallet = models.ForeignKey(
        Wallet,
        on_delete=models.CASCADE,
        related_name='operations',
        verbose_name="Кошелек"
    )
    operation_type = models.CharField(
        max_length=10,
        choices=OperationType.choices,
        verbose_name="Тип операции"
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        verbose_name="Сумма"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата операции"
    )

    class Meta:
        verbose_name = "Операция"
        verbose_name_plural = "Операции"
        db_table = "operations"
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f"{self.operation_type} {self.amount} to {self.wallet_id}"