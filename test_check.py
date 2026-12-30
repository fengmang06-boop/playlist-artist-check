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
    def test_candidates(self):
        a=[(1,'Salt','H'),(2,'Salt','Z')]
        b=[(1,'Salt','L'),(2,'salt','Z'),(3,'SALT','K')]
        self.assertEqual(list(compare(a,b,True)),[('ambiguous',1,'Salt','H','',''),
            ('candidate','','Salt','',1,'L'),('candidate','','SALT','',3,'K')])
        self.assertEqual(len(list(compare(a,b))),1)
    def test_duplicate_candidates_once(self):
        rows=list(compare([(i,'Salt','H') for i in range(100)],[(i,'Salt','L') for i in range(50)],True))
        self.assertEqual(len(rows),150)
        self.assertTrue(all(row[0]=='candidate' and row[1]=='' for row in rows[100:]))
    def test_practice(self):
        rows=list(compare(read('practice/before.csv'),read('practice/after.csv'),True))
        self.assertEqual([r[0] for r in rows],['missing','missing','artist-change','missing','ambiguous','candidate','candidate'])
        self.assertEqual([r[4] for r in rows[-2:]],[5,7])
