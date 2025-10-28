from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from decimal import Decimal
from wallet_app.models import Wallet, Operation


class WalletAPITestCase(TestCase):
    """Тесты для API кошелька."""
    
    def setUp(self):
        """Настройка тестовых данных."""
        self.client = APIClient()
        self.wallet = Wallet.objects.create(balance=Decimal('1000.00'))
        self.wallet_url = reverse('wallet_app:wallet-detail', 
                                kwargs={'wallet_uuid': self.wallet.id})
        self.operation_url = reverse('wallet_app:wallet-operation', 
                                   kwargs={'wallet_uuid': self.wallet.id})
    
    def test_get_wallet_balance(self):
        """Тест получения баланса кошелька."""
        response = self.client.get(self.wallet_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Decimal(response.data['balance']), self.wallet.balance)
    
    def test_get_nonexistent_wallet(self):
        """Тест получения несуществующего кошелька."""
        import uuid
        fake_uuid = uuid.uuid4()
        url = reverse('wallet_app:wallet-detail', 
                     kwargs={'wallet_uuid': fake_uuid})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
    
    def test_deposit_operation(self):
        """Тест операции пополнения."""
        data = {
            'operation_type': 'DEPOSIT',
            'amount': '500.00'
        }
        response = self.client.post(self.operation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, Decimal('1500.00'))
    
    def test_withdraw_operation(self):
        """Тест операции снятия."""
        data = {
            'operation_type': 'WITHDRAW',
            'amount': '300.00'
        }
        response = self.client.post(self.operation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.wallet.refresh_from_db()
        self.assertEqual(self.wallet.balance, Decimal('700.00'))
    
    def test_insufficient_funds(self):
        """Тест снятия при недостаточных средствах."""
        data = {
            'operation_type': 'WITHDRAW',
            'amount': '2000.00'
        }
        response = self.client.post(self.operation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('Недостаточно средств', str(response.data))