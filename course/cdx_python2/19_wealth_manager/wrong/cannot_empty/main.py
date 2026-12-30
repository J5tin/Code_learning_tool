import unittest

class BankAccount:
  def __init__(self, balance=0):
    self.balance = balance

  def deposit(self, amount):
    if amount <= 0:
      raise ValueError('The amount must be positive')
    self.balance += amount

  def withdraw(self, amount):
    if amount <= 0:
      raise ValueError('The amount must be positive')
    if amount >= self.balance:
      raise ValueError('Not enough money')
    self.balance -= amount

class TestBankAccount(unittest.TestCase):
  def setUp(self):
    self.account = BankAccount(100)

  def test_starting_balance(self):
    self.assertEqual(self.account.balance, 100)

  def test_deposit(self):
    self.account.deposit(50)
    self.assertEqual(self.account.balance, 150)

  def test_deposit_zero(self):
    with self.assertRaises(ValueError):
      self.account.deposit(0)

  def test_withdraw_everything(self):
    self.account.withdraw(100)
    self.assertEqual(self.account.balance, 0)

  def test_withdraw_too_much(self):
    with self.assertRaises(ValueError):
      self.account.withdraw(101)

if __name__ == '__main__':
  unittest.main()
