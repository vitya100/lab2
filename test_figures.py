import unittest

from circle import area as circle_area, perimeter as circle_perimeter
from rectangle import area as rectangle_area, perimetr as rectangle_perimeter
from square import area as square_area, perimeter as square_perimeter
from triangle import area as triangle_area, perimetr as triangle_perimeter


class CircleTestCase(unittest.TestCase):

    def test_area(self):
        res = circle_area(3)
        self.assertAlmostEqual(res, 28.27, places=2)

    def test_perimeter(self):
        res = circle_perimeter(3)
        self.assertAlmostEqual(res, 18.85, places=2)

    def test_zero_radius(self):
        res = circle_area(0)
        self.assertEqual(res, 0)

    def test_zero_perimeter(self):
        res = circle_perimeter(0)
        self.assertEqual(res, 0)

    def test_negative_radius(self):
        with self.assertRaises(ValueError):
            res = circle_area(-3)

    def test_negative_perimeter(self):
        with self.assertRaises(ValueError):
            res = circle_perimeter(-3)

    def test_string_radius(self):
        with self.assertRaises(TypeError):
            res = circle_area("3")


class RectangleTestCase(unittest.TestCase):

    def test_area(self):
        res = rectangle_area(3, 4)
        self.assertEqual(res, 12)

    def test_perimeter(self):
        res = rectangle_perimeter(3, 4)
        self.assertEqual(res, 14)

    def test_zero_side(self):
        res = rectangle_area(0, 4)
        self.assertEqual(res, 0)

    def test_equal_sides(self):
        res = rectangle_area(5, 5)
        self.assertEqual(res, 25)

    def test_negative_side_area(self):
        with self.assertRaises(ValueError):
            res = rectangle_area(-3, 4)

    def test_negative_side_perimeter(self):
        with self.assertRaises(ValueError):
            res = rectangle_perimeter(-3, 4)

    def test_string_side_area(self):
        with self.assertRaises(TypeError):
            res = rectangle_area("3", 4)

    def test_string_side_perimeter(self):
        with self.assertRaises(TypeError):
            res = rectangle_perimeter(3, "4")


class SquareTestCase(unittest.TestCase):

    def test_area(self):
        res = square_area(3)
        self.assertEqual(res, 9)

    def test_perimeter(self):
        res = square_perimeter(3)
        self.assertEqual(res, 12)

    def test_zero_side(self):
        res = square_area(0)
        self.assertEqual(res, 0)

    def test_negative_side_area(self):
        with self.assertRaises(ValueError):
            res = square_area(-3)

    def test_negative_side_perimeter(self):
        with self.assertRaises(ValueError):
            res = square_perimeter(-3)

    def test_string_side_area(self):
        with self.assertRaises(TypeError):
            res = square_area("3")

    def test_string_side_perimeter(self):
        with self.assertRaises(TypeError):
            res = square_perimeter("3")


class TriangleTestCase(unittest.TestCase):

    def test_area(self):
        res = triangle_area(3, 4)
        self.assertEqual(res, 6)

    def test_perimeter(self):
        res = triangle_perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_zero_area(self):
        res = triangle_area(0, 4)
        self.assertEqual(res, 0)

    def test_zero_perimeter(self):
        res = triangle_perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_decimal_values(self):
        res = triangle_area(2.5, 4)
        self.assertEqual(res, 5)

    def test_negative_area(self):
        with self.assertRaises(ValueError):
            res = triangle_area(-3, 4)

    def test_negative_perimeter(self):
        with self.assertRaises(ValueError):
            res = triangle_perimeter(-3, 4, 5)

    def test_string_area(self):
        with self.assertRaises(TypeError):
            res = triangle_area("3", 4)

    def test_string_perimeter(self):
        with self.assertRaises(TypeError):
            res = triangle_perimeter(3, "4", 5)


if __name__ == '__main__':
    unittest.main()