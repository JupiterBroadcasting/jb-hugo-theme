import unittest

from check_version import check


class CheckVersionTest(unittest.TestCase):
    def test_valid(self):
        for v in ["v1.0.0", "v1.2.3-rc.1", "v1.2.3+build.5", "v0.0.0", "v1.2.3-alpha.1+sha.abc"]:
            with self.subTest(v):
                check(v)

    def test_invalid(self):
        for v in ["1.0.0", "v01.0.0", "v1.0", "v1.0.0-", "vv1.0.0", "v1.0.0-01", "v1.0.0 ", "v1.0.0\n", "junk", ""]:
            with self.subTest(v), self.assertRaises(ValueError):
                check(v)

    def test_newer_than_latest(self):
        for v in ["v1.0.1", "v1.1.0-rc.1", "v2.0.0"]:
            with self.subTest(v):
                check(v, "v1.0.0")

    def test_not_newer_than_latest(self):
        for v in ["v1.0.0", "v1.0.0+build.1", "v1.0.0-rc.1", "v0.9.9"]:
            with self.subTest(v), self.assertRaises(ValueError):
                check(v, "v1.0.0")


if __name__ == "__main__":
    unittest.main()
