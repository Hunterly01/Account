import unittest
from src.account import Account

class MyTestAccount(unittest.TestCase):
    def test_to_see_name(self):
        ac = Account("hunter lee", 100)
        ac.set_name("hunter lee")
        self.assertEqual(ac.get_name(), "hunter lee")

    def test_to_see_balance(self):
        ac = Account("hunter lee", 100)
        ac.set_balance(100)
        self.assertEqual(ac.get_balance(), 100)

    def test_to_validate_balance(self):
        ac = Account("hunter lee", -1)
        self.assertRaises(ValueError, ac.set_balance, -1)

    def test_deposit(self):
        ac = Account("hunter lee", 100)
        ac.set_balance(100)
        result = ac.deposit(100)
        self.assertEqual(result, 200)

    def test_deposit_negative(self):
        ac = Account("hunter lee", 100)
        self.assertRaises(ValueError, ac.deposit, -1)

    def test_withdraw(self):
        ac = Account("hunter lee", 100)
        ac.set_balance(100)
        result = ac.withdraw(100)
        self.assertEqual(result, 0)

    def test_withdraw_negative(self):
        ac = Account("hunter lee", 100)
        self.assertRaises(ValueError, ac.withdraw, -1)

