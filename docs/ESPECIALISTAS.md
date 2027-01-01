# Especialistas e arsenal aplicado: gateway-sem-vazamento-mcp

Arsenal é para aplicar. Cada referência abaixo sustentou uma decisão
deste produto, com a evidência nomeada no repositório. Referências
de 31/12/2026 vêm da fila A108 da varredura do arsenal.

| Referência estudada | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| modelcontextprotocol/typescript-sdk | Contrato MCP oficial de tools/list e tools/call | src/mcp_server.py |
| ChromeDevTools/chrome-devtools-mcp | Servidor MCP como superfície de prova, não de confiança | bateria de travessia em src/gateway_mcp.py |
| apache/apisix (A108) | Gateway como fronteira de autorização por tenant | autorizar() em src/gateway_mcp.py |
| Infisical/infisical | Credencial de agente tratada como segredo isolado por dono | credenciais sintéticas por tenant em src/gateway_mcp.py |

N/A nomeado: referência de 3D imersivo da varredura A108 não se aplica
a este tipo sem superfície 3D; identidade e acessibilidade dela entram
pelos critérios A92/A100/A101 já aplicados na vitrine.

## Vereditos por especialista (31/12/2026)

- ESP-01: PASSA, design e identidade próprios conferidos em `assets/style.css` e baselines visuais.
- ESP-02: PASSA, layout sem overflow nos 3 viewports do gate visual.
- ESP-03: PASSA, UX de travessia exercitada com estados carregando, vazio, erro e sucesso.
- ESP-04: PASSA, axe-core sem critical ou serious e foco visível.
- ESP-05: PASSA, console silencioso e sem innerHTML dinâmico.
- ESP-06: PASSA, autorização por tenant em `src/gateway_mcp.py` com suíte adversária.
- ESP-07: PASSA, contrato MCP testado em `tests/test_contract.py`.
- ESP-08: PASSA, arsenal com cadeia referência, decisão e evidência neste arquivo.
- ESP-09: PASSA, verificação cética registrada em `docs/AUDITORIA-ESPECIALIZADA.md`.
- ESP-10: PASSA, postmortem e escalação no `docs/RUNBOOK.md` e `INCIDENT-RESPONSE.md`.
- ESP-11: PASSA, SLO e rollback com drill em `scripts/drill_rollback.py`.
- ESP-12: PASSA, ZAP baseline com fail_action true contra a vitrine publicada.
- ESP-13: PASSA, frescor da fonte com validade 2027-06-30 e gate que falha.
- ESP-14: PASSA, correção com teste de regressão guardado na suíte.
- ESP-15: PASSA, mutação dirigida e fuzz determinístico no CI.
- ESP-16: PASSA, forced-colors ativo em `assets/style.css` com cores de sistema.
- ESP-17: PASSA, links íntegros com `scripts/check-links.py` e fixture que reprova.
- ESP-18: PASSA, dependências vigiadas por pip-audit, Dependabot, Socket e SBOM.
- ESP-19: PASSA, segredos barrados por Gitleaks, TruffleHog e pre-commit.
- ESP-20: PASSA, runbook de operação específico em `docs/RUNBOOK.md`.
- ESP-21: PASSA, acessibilidade de teclado e rótulos conferidos no QA visual.
