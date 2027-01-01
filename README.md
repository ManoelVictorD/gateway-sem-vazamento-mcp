# Gateway sem Vazamento MCP

Servidor e cliente MCP de prova de isolamento entre tenants: listar, chamar e ler credencial do outro tenant reprova com a chamada exata.

**Vitrine:** https://manoelvictord.github.io/gateway-sem-vazamento-mcp/
**Tipo:** MCP · **Licença:** MIT · **Custo:** zero

## A dor

Entre 21 e 24/12/2026, falhas de autorização em gateways MCP deixaram um tenant alcançar agente, credencial e ferramenta de outro.

## Fonte e recorte

Advisories de 21 a 24/12/2026 em gateways MCP citados na análise de 26/12/2026, com auditoria citada de 10 mil servidores MCP e fraqueza em 40% deles. Dados conferidos em 31/12/2026, com validade de revisão até
2027-06-30; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

Testes unitários e de contrato, cobertura com limiar, mutação dirigida, fuzz
determinístico, lint, tipos, orçamento de performance, QA visual em três
larguras com console silencioso, CodeQL, Semgrep, Gitleaks, TruffleHog, SBOM
e Scorecard no CI. Matriz de camadas e N/A justificados em `docs/TESTES.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção: https://canarytokens.com/terms/dhwe9gi8288y3k38df3ao45wo/index.html -->
