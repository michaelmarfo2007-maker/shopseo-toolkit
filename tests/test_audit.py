import unittest
from shopseo import Audit

class AuditTests(unittest.TestCase):
    def test_metadata(self):
        a = Audit()
        a.feed('<title>Shop</title><meta name="description" content="Products"><h1>Shop</h1><img src="a.png">')
        r = a.report()
        self.assertEqual(r['title'], 'Shop')
        self.assertEqual(r['description'], 'Products')
        self.assertEqual(r['missing_alt'], 1)
        self.assertEqual(r['h1'], 1)

    def test_invalid_json(self):
        a = Audit()
        a.feed('<script type="application/ld+json">invalid</script>')
        self.assertEqual(a.report()['invalid_json_ld'], 1)

if __name__ == '__main__':
    unittest.main()
