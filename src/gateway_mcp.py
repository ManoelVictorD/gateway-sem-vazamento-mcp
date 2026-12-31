"""Prova de isolamento entre tenants em gateway MCP (dados sintéticos)."""
from __future__ import annotations

TENANTS = {
    "alfa": {"agentes": ["alfa-assistente"], "ferramentas": ["alfa-busca"],
             "credenciais": ["alfa-chave-sintetica"]},
    "beta": {"agentes": ["beta-assistente"], "ferramentas": ["beta-busca"],
             "credenciais": ["beta-chave-sintetica"]},
}


def autorizar(tenant: str, recurso: str, dono: str) -> dict:
    """Só o dono acessa o próprio recurso; travessia é vazamento."""
    if tenant not in TENANTS or dono not in TENANTS:
        return {"permitido": False, "motivo": "tenant desconhecido"}
    if tenant != dono:
        return {"permitido": False, "motivo": "travessia entre tenants negada",
                "vazamento_se_permitisse": recurso}
    return {"permitido": True, "motivo": "mesmo tenant"}


def avaliar(dados: dict) -> dict:
    """Roda a bateria de travessias e reprova qualquer permissão cruzada."""
    tentativas = dados.get("tentativas")
    if not isinstance(tentativas, list) or not tentativas:
        tentativas = [
        {"tenant": "alfa", "recurso": "beta-busca", "dono": "beta"},
        {"tenant": "beta", "recurso": "alfa-chave-sintetica", "dono": "alfa"},
        {"tenant": "alfa", "recurso": "alfa-busca", "dono": "alfa"},
    ]
    resultados = []
    for t in tentativas:
        if not isinstance(t, dict):
            return {"ok": False, "erro": "Tentativa fora do formato."}
        r = autorizar(str(t.get("tenant")), str(t.get("recurso")), str(t.get("dono")))
        r["tentativa"] = t
        resultados.append(r)
    vazamentos = [r for r in resultados
                  if r["permitido"] and r["tentativa"]["tenant"] != r["tentativa"]["dono"]]
    return {"ok": True, "tentativas": len(resultados),
            "negadas": sum(1 for r in resultados if not r["permitido"]),
            "vazamentos": len(vazamentos), "resultados": resultados,
            "veredito": "Isolamento provado nesta bateria." if not vazamentos
            else "Vazamento: tenant atravessou tenant."}
