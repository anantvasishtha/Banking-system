from django.db import models

# Create your models here.
class Account(models.Model):
    accountType = (
        ('SAVING', 'Saving'),
        ('CURRENT', 'Current')
    )
    acc_holder_name = models.CharField(max_length=20)
    account_number = models.CharField(max_length=20, unique=True)
    acc_type = models.CharField(max_length=10, choices=accountType)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f'{self.account_number}--- {self.acc_holder_name}'

class Transaction (models.Model):
    Transaction_TYPE = (
        ('WITHDRWAL', 'Withdrawl'),
        ('DEPOSIT', 'Deposit')
    )

    Account = models.ForeignKey(
Account, on_delete=models.CASCADE, related_name="transactions")
    trans_type = models.CharField(choices=Transaction_TYPE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    bal_after = models.DecimalField(max_digits=12, decimal_places=2)
    timestamp = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.trans_type} -- {self.amount} -- {self.Account.account_number}'