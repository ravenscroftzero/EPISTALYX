"""Exact integer vector primitives for GENESIS.

AI-assisted teaching prototype, not independent R001 research.
Run directly for a demonstration or with --test for regression checks.
"""


def _validate(left, right):
    """Require nonempty, equal-length lists or tuples of built-in integers."""
    if type(left) not in (list, tuple) or type(right) not in (list, tuple):
        raise TypeError("Vectors must be lists or tuples")
    if not left or len(left) != len(right):
        raise ValueError("Vectors must have equal, nonzero length")
    for vector in (left, right):
        for value in vector:
            if type(value) is not int:
                raise TypeError("Vector elements must be integers")


def dot(left, right):
    """Return the exact integer dot product."""
    _validate(left, right)
    total = 0
    for index in range(len(left)):
        total += left[index] * right[index]
    return total


def squared_distance(left, right):
    """Return the squared Euclidean distance without rounding."""
    _validate(left, right)
    total = 0
    for index in range(len(left)):
        difference = left[index] - right[index]
        total += difference * difference
    return total


def _run_tests():
    import unittest

    class VectorTests(unittest.TestCase):
        def test_dot(self):
            self.assertEqual(dot([2, 3], [4, -1]), 5)

        def test_distance(self):
            self.assertEqual(squared_distance([2, 3], [4, -1]), 20)

        def test_zero_and_identity(self):
            self.assertEqual(dot([0, 0], [9, -8]), 0)
            self.assertEqual(squared_distance([9, -8], [9, -8]), 0)

        def test_large_integer(self):
            self.assertEqual(dot([10**30, 1], [10**30, 1]), 10**60 + 1)

        def test_symmetry(self):
            a, b = (3, -7, 0), (1, 2, 9)
            self.assertEqual(dot(a, b), dot(b, a))
            self.assertEqual(squared_distance(a, b), squared_distance(b, a))

        def test_algebraic_identity(self):
            a, b = (3, -7, 0), (1, 2, 9)
            expected = dot(a, a) + dot(b, b) - 2 * dot(a, b)
            self.assertEqual(squared_distance(a, b), expected)

        def test_dimension_mismatch(self):
            for operation in (dot, squared_distance):
                with self.assertRaises(ValueError):
                    operation([1], [1, 2])

        def test_empty_vectors(self):
            for operation in (dot, squared_distance):
                with self.assertRaises(ValueError):
                    operation([], [])

        def test_invalid_elements(self):
            for operation in (dot, squared_distance):
                for value in (True, 1.5, "2"):
                    with self.subTest(value=value):
                        with self.assertRaises(TypeError):
                            operation([value], [1])

        def test_invalid_container(self):
            for operation in (dot, squared_distance):
                with self.assertRaises(TypeError):
                    operation("12", [1, 2])

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(VectorTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    import sys

    if sys.argv[1:] == ["--test"]:
        raise SystemExit(_run_tests())
    if sys.argv[1:]:
        raise SystemExit("Usage: python3 integer_vectors.py [--test]")
    a, b = [2, 3], [4, -1]
    print(f"Dot product: {dot(a, b)}")
    print(f"Squared distance: {squared_distance(a, b)}")
