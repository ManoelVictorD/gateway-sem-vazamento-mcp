import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src"))
from mcp_server import responder


class TestMcpServer(unittest.TestCase):
    def test_tools_list_so_do_tenant(self):
        r = responder({"id": 1, "method": "tools/list",
                       "params": {"tenant": "alfa"}})
        self.assertEqual(r["result"]["tools"], [{"name": "alfa-busca"}])

    def test_tools_call_travessia(self):
        r = responder({"id": 2, "method": "tools/call",
                       "params": {"tenant": "alfa", "recurso": "beta-busca",
                                  "dono": "beta"}})
        self.assertFalse(r["result"]["permitido"])

    def test_metodo_desconhecido(self):
        self.assertIn("erro", responder({"method": "x"})["result"])
