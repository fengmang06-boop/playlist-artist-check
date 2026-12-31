import csv
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from check import compare,read,clean,order_report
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

    def test_demo_order(self):
        self.assertEqual(order_report(read('practice/order-before.csv'),read('practice/order-after.csv')),('reversed',6,6,6,1))
    def test_identical_duplicates(self):
        def seq(s):
            return [(i,c,'artist') for i,c in enumerate(s)]
        self.assertEqual(order_report(seq('AABC'),seq('BAAC')),('reordered',4,4,2,1))
        self.assertEqual(order_report(seq('ABBA'),seq('ABBA')),('aligned',4,4,0,''))
        self.assertEqual(order_report(seq('AB'),seq('AC'))[0],'different_entries')
        self.assertEqual(order_report(seq('A'),seq('A'))[0],'insufficient')
    def test_ambiguous_headers(self):
        from unittest.mock import mock_open,patch
        with patch('builtins.open',mock_open(read_data='title,track name,artist\nA,B,C\n')):
            with self.assertRaisesRegex(ValueError, 'ambiguous title'):
                list(read('demo.csv'))


class CsvTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.file = Path(folder.name) / 'test.csv'

    def cli(self, *args):
        return subprocess.run([sys.executable, '-B', 'check.py', *args], capture_output=True)

    def test_mixed_practice(self):
        a, b = 'practice/mixed-before.csv', 'practice/mixed-after.csv'
        before = list(read(a))
        after = list(read(b))
        self.assertEqual(before, [(1, '0007', 'A; B'), (2, 'One; "Hi"\nTwo', '北岸'),
                                  (3, '0007', 'A; B'), (4, "'003", 'Band')])
        self.assertEqual([r[1:] for r in after], [r[1:] for r in reversed(before)])
        self.assertEqual(list(compare(before, after, True)), [])
        for mode in ([], ['--show-candidates'], ['--order']):
            result = self.cli(a, b, *mode)
            self.assertEqual((result.returncode, result.stderr), (0, b''))
            rows = list(csv.reader(io.StringIO(result.stdout.decode('utf-8'))))
            expected = [['reversed', '4', '4', '4', '1']] if mode == ['--order'] else []
            self.assertEqual(rows[1:], expected)
            self.assertIn(rows[0][0], ('flag', 'status'))

    def test_separators_and_escapes(self):
        for sep in ',;\t|':
            for ending in ('\r\n', '\n', '\r'):
                with self.subTest(sep=sep, ending=ending):
                    title = '0001,;"quoted"\t|\n\n"second"'
                    with self.file.open('w', encoding='utf-8-sig', newline='') as f:
                        writer = csv.writer(f, delimiter=sep, quoting=csv.QUOTE_ALL, lineterminator=ending)
                        writer.writerow(['Artist Name(s)', 'Track Name', 'Notes,;|\t'])
                        writer.writerow(['北岸', title.replace('\n', ending), ''])
                        writer.writerow([])
                        writer.writerow(['A";B', '00012345678901234567890', 'note'])
                    self.assertEqual(list(read(self.file)),
                                     [(1, title, '北岸'), (2, '00012345678901234567890', 'A";B')])

    def test_invalid_input(self):
        for text in ('', 'title,artist\n', 'title,artist\n\n', 'title:artist\nX:Y',
                     'title,artist,x;title;artist\nA,B,C;D;E', 'title,artists,artist\nA,B,C',
                     'title,artist,\nA,B,C', 'title,artist,Album,album\nA,B,C,D',
                     'title,album\nA,B', 'sep=;\ntitle;artist\nX;Y',
                     'title,artist\nbad"quote,Y', 'title,artist\n"bad"x,Y',
                     'title,artist\n"open,Y\nZ,A', 'title,artist\nA,"unclosed""',
                     'title,artist\nA,B\n,', 'title,artist\nA,\x00B',
                     'title,artist,album\nA,B', 'title,artist\nA,B,C',
                     'title,artist\n" ",B', 'title,artist\nA;B'):
            with self.subTest(text=text):
                self.file.write_bytes(text.encode())
                with self.assertRaises(ValueError):
                    list(read(self.file))

    def test_no_report_on_late_failure(self):
        self.file.write_bytes(b'title,artist\nOne,Two\nThree,Four\n"Broken,Five')
        for side in (0, 1):
            for mode in ([], ['--show-candidates'], ['--order']):
                paths = ['before.csv', 'after.csv']
                paths[side] = self.file
                result = self.cli(*paths, *mode)
                self.assertEqual((result.returncode, result.stdout), (2, b''))
                self.assertIn([b'Original:', b'Destination:'][side], result.stderr)
                self.assertIn(b'line 4', result.stderr)
                self.assertNotIn(b'Broken', result.stderr)

    def test_no_report_on_bad_encoding_or_missing_file(self):
        for data in (None, b'title,artist\nA,\xff', 'title,artist\nA,B'.encode('utf-16')):
            if data is not None:
                self.file.write_bytes(data)
            result = self.cli('before.csv', self.file)
            self.assertEqual((result.returncode, result.stdout), (2, b''))
            self.assertIn(b'Destination:', result.stderr)
            if data is not None:
                self.assertIn(b'UTF-8', result.stderr)

    def test_reopen_report(self):
        self.file.write_bytes('title;artist\r\n"One; ""Hi""\r\nTwo";北岸\r\n0007;=Example\r\n'.encode())
        result = self.cli(self.file, 'after.csv')
        self.assertEqual((result.returncode, result.stderr), (0, b''))
        report = list(csv.reader(io.StringIO(result.stdout.decode('utf-8')), strict=True))
        self.assertEqual(report[1:], [['missing', '1', 'One; "Hi"\nTwo', '北岸', '', ''],
                                     ['missing', '2', '0007', "'=Example", '', '']])

    def test_order_compares_internal_breaks_exactly(self):
        original = 'practice/mixed-before.csv'
        data = Path(original).read_text(encoding='utf-8-sig')
        self.file.write_bytes(data.replace('\n', '\r\n').encode())
        self.assertEqual(order_report(read(original), read(self.file)), ('aligned', 4, 4, 0, ''))
        self.file.write_bytes(data.replace('\nTwo', ' Two').encode())
        self.assertEqual(list(compare(read(original), read(self.file))), [])
        self.assertEqual(order_report(read(original), read(self.file)), ('different_entries', 4, 4, '', ''))
