"""Estados da interface: carregando, vazio e erro reais no app.js."""
import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent
APP = (RAIZ / "assets/app.js").read_text(encoding="utf-8")
HTML = (RAIZ / "index.html").read_text(encoding="utf-8")


class EstadosUi(unittest.TestCase):
    def test_carregando_com_aria_busy(self):
        self.assertIn("mostrarCarregando", APP)
        self.assertIn('dataset.estado = "carregando"', APP)
        self.assertIn("aria-busy", APP)

    def test_vazio_com_proxima_acao(self):
        self.assertIn("mostrarVazio", APP)
        self.assertIn("Nenhum recurso informado", APP)

    def test_erro_e_sucesso_nomeados(self):
        self.assertIn('"erro"', APP)
        self.assertIn('"sucesso"', APP)
        self.assertIn('id="resultado"', HTML)


if __name__ == "__main__":
    unittest.main()
