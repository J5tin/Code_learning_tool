import unittest
from coffee_menu import CoffeeMenu

class TestCoffeeMenu(unittest.TestCase):
  def setUp(self):
    self.menu = CoffeeMenu()

  def test_prices(self):
    self.assertEqual(self.menu.get_price('espresso'), 2.50)
    self.assertEqual(self.menu.get_price('latte'), 2.75)
    self.assertEqual(self.menu.get_price('cappuccino'), 3.20)
    self.assertEqual(self.menu.get_price('americano'), 2.70)

  def test_unknown_item(self):
    self.assertIsNone(self.menu.get_price('mocha'))

  def test_add_item(self):
    self.menu.add_item('mocha', 3.50)
    self.assertEqual(self.menu.get_price('mocha'), 3.50)

if __name__ == '__main__':
  unittest.main()
