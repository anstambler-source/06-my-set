from hw.my_set import MySet
from unittest import TestCase, main

class TestMySet(TestCase):
    def setUp(self):
        self.numbers = MySet()

    def test_add_element(self):
        self.assertTrue(self.numbers.add(1))
        self.assertTrue(self.numbers.add(3))
        self.assertTrue(self.numbers.add(4))
        self.assertTrue(self.numbers.add(18))

        self.assertFalse(self.numbers.add(4))
        self.assertFalse(self.numbers.add(3))
        self.assertFalse(self.numbers.add(1))

    def test_get_bucket_index(self):
        self.assertEqual(3, self.numbers._get_bucket_index(3))
        self.assertEqual(2, self.numbers._get_bucket_index(18))

    def test_remove_element(self):
        self.numbers.add(18)
        self.assertTrue(self.numbers.remove(18))
        self.assertFalse(self.numbers.remove(18))
        self.assertFalse(self.numbers.remove(4))

    def test_contains(self):
        self.numbers.add(18)
        self.assertTrue(18 in self.numbers)
        self.assertTrue(self.numbers.__contains__(18))
        self.assertFalse(23 in self.numbers)

    def test_len(self):
        self.assertEqual(0, self.numbers.__len__())
        self.assertEqual(0, len(self.numbers))

        self.numbers.add(1)
        self.numbers.add(3)
        self.numbers.add(4)
        self.numbers.add(18)

        self.assertEqual(4, len(self.numbers))
        self.assertNotEqual(3, len(self.numbers))

    def test_iter(self):
        for i in range(1, 5):
            self.numbers.add(i)

        self.assertEqual([1,2,3,4], list(self.numbers))

    def test_resize(self):
        numbers = MySet(6)
        for i in range(1, 10, 2):
            numbers.add(i)
        self.assertEqual(1, numbers._get_bucket_index(7))
        numbers.add(10)
        self.assertEqual(7, numbers._get_bucket_index(7))




if __name__ == "__main__":
    main()