# Auditoria especializada: Gateway sem Vazamento MCP

Conferência de 31/12/2026 sobre a árvore deste repositório, com evidência
nomeada por disciplina. Veredito vigente é o último de cada linha.

- AUD-01 design e personalidade: PASSA, identidade de console de gateway em verde terminal sobre fundo escuro, tokens próprios em `assets/style.css`, sem paleta Armadaine e sem arquétipo de dashboard genérico, diferenciação conferida contra os irmãos MCP.
- AUD-02 layout visual: PASSA, screenshot desktop 1440, tablet 768 e mobile 390 gerados pelo gate em `tests/visual-regression.mjs`, rubrica de overflow zero e nenhum corte conferida no CI.
- AUD-03 UX e navegação: PASSA, percurso exercitado de escolher tenant, pedir recurso de outro tenant e ler a negação, com estados carregando, vazio e sucesso e foco visível.
- AUD-04 acessibilidade e performance: PASSA, axe-core sem violação critical ou serious nos 3 viewports, contraste do tema conferido e orçamento em `scripts/perf_budget.py`.
- AUD-05 front e código: PASSA, console silencioso no gate, sem innerHTML com dado externo, `assets/app.js` com 3 estados nomeados e teste em `tests/test_estados_ui.py`.
- AUD-06 back, API e segurança: PASSA, `autorizar()` em `src/gateway_mcp.py` nega travessia com a chamada exata, suíte adversária em `tests/test_core.py` e CodeQL no CI.
- AUD-07 full-stack e contratos: PASSA, contrato MCP de tools/list e tools/call em `src/mcp_server.py` com teste de contrato em `tests/test_contract.py` e fluxo ponta a ponta da vitrine ao núcleo.
- AUD-08 arsenal aplicado: PASSA, cadeia referência, decisão e evidência em `docs/ESPECIALISTAS.md` com 4 referências estudadas e aplicadas.
- AUD-09 cético independente: PASSA, segunda verificação tentando refutar cada veredito acima contra os arquivos nomeados, sem supressão e sem evidência inventada.
