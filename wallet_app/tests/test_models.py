from django.test import TestCase
from decimal import Decimal
from wallet_app.models import Wallet, Operation


class WalletModelTest(TestCase):
    def test_wallet_creation(self):
        """Тест создания кошелька."""
        wallet = Wallet.objects.create(balance=Decimal('1000.00'))
        self.assertEqual(wallet.balance, Decimal('1000.00'))
        self.assertIsNotNone(wallet.id)
    
    def test_operation_creation(self):
        """Тест создания операции."""
        wallet = Wallet.objects.create(balance=Decimal('1000.00'))
        operation = Operation.objects.create(
            wallet=wallet,
            operation_type=Operation.OperationType.DEPOSIT,
            amount=Decimal('500.00')
        )
        self.assertEqual(operation.wallet, wallet)
        self.assertEqual(operation.operation_type, 'DEPOSIT')
        self.assertEqual(operation.amount, Decimal('500.00'))