import unittest

def add(a, b):
  return a + b

class TestAddition(unittest.TestCase):
  def test_add(self):
    self.assertEqual(add(3, 4), 7)

  def test_add_negative(self):
    self.assertEqual(add(3, -4), -1)

if __name__ == '__main__':
  unittest.main()
