"""Servidor MCP mínimo por stdio (JSON-RPC), com prova de isolamento."""
from __future__ import annotations

import json
import sys

from gateway_mcp import TENANTS, autorizar


def responder(pedido: dict) -> dict:
    metodo = pedido.get("method", "")
    params = pedido.get("params") or {}
    resultado: dict
    if metodo == "tools/list":
        tenant = str(params.get("tenant", ""))
        ferramentas = TENANTS.get(tenant, {}).get("ferramentas", [])
        resultado = {"tools": [{"name": f} for f in ferramentas]}
    elif metodo == "tools/call":
        r = autorizar(str(params.get("tenant")), str(params.get("recurso")),
                      str(params.get("dono")))
        resultado = {"permitido": r["permitido"], "motivo": r["motivo"]}
    else:
        resultado = {"erro": "Método fora do recorte de prova."}
    return {"jsonrpc": "2.0", "id": pedido.get("id"), "result": resultado}


if __name__ == "__main__":
    for linha in sys.stdin:
        if linha.strip():
            print(json.dumps(responder(json.loads(linha)), ensure_ascii=False),
                  flush=True)
