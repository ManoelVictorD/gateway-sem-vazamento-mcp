# Operação do Gateway sem Vazamento MCP

Produto de prova: núcleo Python que nega travessia entre tenants em
gateway MCP, servidor MCP de contrato em `src/mcp_server.py` e vitrine
estática que demonstra a negação no navegador. Não há servidor operado
com dado de usuário; operar é manter a prova verdadeira e a vitrine de
pé.

## Subida da prova e da vitrine

A prova sobe local com `python -m unittest discover -s tests` e o
contrato MCP roda de `src/mcp_server.py` sem dependência de execução,
só biblioteca padrão. A vitrine sobe pelo workflow de Pages a cada push
no `main`, montando `_site` com `index.html`, `assets/` e
`.well-known/security.txt`. Antes de publicar mudança de regra, a
bateria de travessia inteira precisa passar: listar, chamar e ler
credencial do outro tenant negando com a chamada exata.

## Saúde: sinais que importam

Uptime horário confere a vitrine e abre issue se o Pages cair. O sinal
de conteúdo é o frescor: advisories de 21 a 24/12/2026 com validade até
2027-06-30, e o workflow de frescor reprova depois disso para a dor não
apodrecer. Saúde da regra é a suíte: cobertura com fail_under 80,
mutação dirigida, fuzz de 3000 entradas e gate visual com axe e
baselines em desktop, tablet e mobile.

## Diagnóstico por sintoma

Travessia permitida: reproduza o caso exato em `tests/test_core.py`,
confira `autorizar()` em `src/gateway_mcp.py` e só então corrija; nunca
afrouxe a negação para o teste passar. Vitrine quebrada: compare com as
baselines em `tests/visual-baselines/` e rode
`node tests/visual-regression.mjs` com Chrome local. Link quebrado:
`python scripts/check-links.py` nomeia origem e alvo. Alerta de
dependência: pip-audit e Dependabot apontam o pacote; atualize a
ferramenta, nunca suprima o alerta sem correção.

## Rollback da regra e da página

Página volta republicando o commit anterior pelo Pages. Regra volta
revertendo o commit de `src/` e rodando a bateria completa, com o drill
em `scripts/drill_rollback.py` medindo o retorno no CI. Se o retorno foi
por fonte vencida, a validade só muda com advisory novo conferido e
data registrada, nunca esticando o prazo no escuro.

## Escalação e postmortem

Defeito comum vira issue com a chamada que reproduz, sem credencial de
verdade. Vulnerabilidade segue o relato privado do `SECURITY.md`, com
resposta em até 7 dias. Incidente relevante fechado ganha postmortem
neste repositório com impacto, linha do tempo e ação preventiva com
dono e prazo, no espírito do Google SRE Book, capítulo 15. O mantenedor
é o dono do repositório e quem declara a prova restaurada.
