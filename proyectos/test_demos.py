import unittest
from reposicion import sugerir
from tree_of_losses import analizar
from catalogos import comparar

class Demos(unittest.TestCase):
    def test_reposicion(self):
        self.assertEqual(sugerir(12,8,6,7,6),7)
        self.assertEqual(sugerir(12,8,6,7,6,False),0)
        self.assertEqual(sugerir(100,8,6,7,6),0)
    def test_fr(self):
        r=analizar([(100,90,'Stock'),(50,30,'Logística')])
        self.assertAlmostEqual(r['fill_rate'],.8)
        self.assertEqual(sum(r['motivos'].values()),30)
        self.assertIsNone(analizar([])['fill_rate'])
    def test_catalogos(self):
        self.assertEqual(comparar({'A':6,'B':4},{'A':12,'C':4}),[('A','Cambio UxB'),('B','Alta'),('C','Baja')])
