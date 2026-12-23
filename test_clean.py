import unittest
from clean import clean_rows, parse_date
class T(unittest.TestCase):
    def test_dates(self):
        self.assertEqual(parse_date("05/01/2026"), "2026-01-05")
        self.assertIsNone(parse_date("bad"))
    def test_clean(self):
        rows=[{"name":" A ","email":"a@x.com","date":"05/01/2026","amount":"1,000"},
              {"name":"A","email":"a@x.com","date":"05/01/2026","amount":"1,000"},
              {"name":"B","email":"bad","date":"2026-01-06","amount":"5"}]
        c,f,s=clean_rows(rows)
        self.assertEqual((len(c),len(f),s["duplicates_removed"]),(1,1,1))
        self.assertEqual(c[0]["amount"],"1000.00")
if __name__=="__main__": unittest.main()
