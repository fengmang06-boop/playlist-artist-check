import unittest
from check import compare,read,clean
class Test(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual(list(compare(read('before.csv'),read('after.csv'))),[('artist-change',1,'Quiet Harbor','Nora Vale',2,'Loft Trio'),('missing',3,'Brass Kite','Outer Steps','','')])
    def test_ambiguity(self):
        self.assertEqual(list(compare([(1,'X','A')],[(1,'X','D'),(2,'X','E')]))[0][0],'ambiguous')
    def test_late_exact(self):
        self.assertEqual(list(compare([(1,'X','One'),(2,'X','Two')],[(1,'x','TWO')])),[('missing',1,'X','One','','')])
    def test_dupes(self):
        self.assertEqual(len(list(compare([(1,'Z','A'),(2,'Z','A')],[(1,'Z','A')]))),1)
    def test_unicode(self):
        self.assertEqual(list(compare([(1,'悠 然','Ａ')],[(1,'悠  然','a')])),[])
    def test_cells(self):
        self.assertEqual(clean('=SUM()'),"'=SUM()")
