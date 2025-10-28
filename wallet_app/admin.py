from django.contrib import admin
from .models import Wallet, Operation

@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ('id', 'balance', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('id',)
    readonly_fields = ('id', 'created_at', 'updated_at')
    fieldsets = (
        (None, {
            'fields': ('id', 'balance')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

@admin.register(Operation)
class OperationAdmin(admin.ModelAdmin):
    list_display = ('wallet', 'operation_type', 'amount', 'created_at')
    list_filter = ('operation_type', 'created_at')
    search_fields = ('wallet__id',)
    readonly_fields = ('created_at',)
    fieldsets = (
        (None, {
            'fields': ('wallet', 'operation_type', 'amount')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )