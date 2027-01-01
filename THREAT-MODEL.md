# Modelo de ameaças: Gateway sem Vazamento MCP

## Superfícies

Vitrine estática no GitHub Pages, núcleo Python local e arquivos de dados do
recorte. Sem servidor próprio, sem conta, sem coleta de dado pessoal.

| Ameaça | Controle | Teste |
|---|---|---|
| Entrada maliciosa quebra a regra | Validação de tipo e faixa no núcleo, erro declarado | Testes unitários e fuzz de 3000 entradas |
| Dado externo injeta marcação na interface | Sem innerHTML; texto sempre por textContent | Gate de contrato e QA visual |
| Fonte vence e o número apodrece | Validade 2027-06-30 com gate que falha ao vencer | Workflow de frescor |
| Segredo vaza no repositório | Gitleaks, TruffleHog, secret scanning e push protection | Workflows de secret scan |
| Dependência vulnerável | Dependabot, pip-audit, dependency review e SBOM | CI de dependências |
| Cópia silenciosa do repositório | Canário de detecção plantado e conferido sem acesso | Workflow canary-trava |
| Console poluído esconde erro real | Console silencioso como gate | console-check e QA visual |

## N/A justificados

Autenticação, sessão e banco de dados: superfície inexistente nesta entrega
local e estática. ZAP contra servidor público próprio: inexistente; a
vitrine é estática e o SAST cobre o código. HIL físico: só onde o tipo pede,
com roteiro e ressalva no repositório.

Tripwire de detecção (nunca acessar): https://canarytokens.com/terms/dhwe9gi8288y3k38df3ao45wo/index.html

## Catálogo A57 a A64 aplicado a este gateway

| Item | Como vale aqui | Evidência |
|---|---|---|
| A57 travessia entre tenants | Listar, chamar e ler credencial do outro tenant nega com a chamada exata | `src/gateway_mcp.py`, `tests/test_core.py` |
| A58 credencial isolada | Credencial sintética por tenant, nunca compartilhada nem registrada em claro | bateria de travessia |
| A59 entrada hostil | Nome de recurso e tenant validados antes de autorizar | `tests/test_contract.py`, fuzz |
| A60 dependência vigiada | Zero dependência de execução; pip-audit, Dependabot e SBOM no CI | `requirements.txt`, CI |
| A61 erro declarado | Negação nomeia tenant, recurso e motivo, sem vazar existência alheia | `autorizar()` |
| A62 frescor da fonte | Advisories de 21 a 24/12/2026 com validade 2027-06-30 e gate de frescor | workflow frescor |
| A63 prova reproduzível | Bateria de travessia roda local e no CI com os mesmos casos | `tests/test_extra.py` |
| A64 cópia detectável | Canário A49 em https no README e neste modelo, conferido sem acesso | workflow canary-trava |

Matriz de camadas de teste e N/A por superfície em `docs/TESTES.md`.
