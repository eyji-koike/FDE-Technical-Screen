from unittest import TestCase
from main import sort, stacks
from model import SortedObject


class test_case(TestCase):
    def setUp(self):
        self.mock_object = SortedObject(width=100, length=100, height=100, weight=10)
        return super().setUp()
    
    def tearDown(self):
        return super().tearDown()
    
    def test_bulky_object(self):
        self.mock_object.width = 160
        result = sort(width=self.mock_object.width, height=self.mock_object.height, length=self.mock_object.length, mass=self.mock_object.weight)
        self.assertEqual(stacks.SPECIAL, result)

        self.mock_object.height = 160
        result = sort(width=self.mock_object.width, height=self.mock_object.height, length=self.mock_object.length, mass=self.mock_object.weight)
        self.assertEqual(stacks.SPECIAL, result)

        self.mock_object.length = 160
        result = sort(width=self.mock_object.width, height=self.mock_object.height, length=self.mock_object.length, mass=self.mock_object.weight)
        self.assertEqual(stacks.SPECIAL, result)

        self.mock_object.width = 100
        self.mock_object.length = 100
        self.mock_object.height = 100
        self.mock_object.weight = 25
        result = sort(width=self.mock_object.width, height=self.mock_object.height, length=self.mock_object.length, mass=self.mock_object.weight)
        self.assertEqual(stacks.SPECIAL, result)

    def test_normal_object(self):
        result = sort(width=self.mock_object.width, height=self.mock_object.height, length=self.mock_object.length, mass=self.mock_object.weight)
        self.assertEqual(stacks.STANDARD, result)

    def test_rejected_object(self):
        object = self.mock_object
        object.width = 101
        object.weight = 25
        result = sort(width=object.width, height=object.height, length=object.length, mass=object.weight)
        self.assertEqual(stacks.REJECTED, result)


    