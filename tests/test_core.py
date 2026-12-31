import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from gateway_mcp import autorizar, avaliar


class TestGateway(unittest.TestCase):
    def test_proprio_recurso(self):
        self.assertTrue(autorizar("alfa", "alfa-busca", "alfa")["permitido"])

    def test_travessia_negada(self):
        r = autorizar("alfa", "beta-busca", "beta")
        self.assertFalse(r["permitido"])
        self.assertIn("travessia", r["motivo"])

    def test_desconhecido_negado(self):
        self.assertFalse(autorizar("gama", "x", "alfa")["permitido"])

    def test_bateria_sem_vazamento(self):
        r = avaliar({})
        self.assertEqual((r["tentativas"], r["negadas"], r["vazamentos"]), (3, 2, 0))
