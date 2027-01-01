# Resposta a incidente: Gateway sem Vazamento MCP

Este produto é prova local de isolamento entre tenants em gateway MCP:
núcleo Python em `src/`, vitrine estática no Pages e nenhum servidor
operado com dado de usuário. Incidente aqui é, quase sempre, uma de
três coisas: travessia entre tenants que deveria negar e permitiu,
credencial sintética tratada como real ou vitrine publicada errada.

## Severidade e primeiro passo

Travessia permitida é o incidente grave: pare a divulgação do resultado,
preserve a chamada exata que atravessou (tenant que chamou, recurso
pedido, tenant dono) e reproduza com `python -m unittest discover -s
tests` antes de corrigir, porque a bateria de travessia é a prova.
Vitrine fora do ar ou desatualizada é incidente comum: confira o deploy
do Pages e o workflow de uptime. Suspeita de segredo no repositório
segue o rito de segredo: rotacionar primeiro, investigar depois.

## Contenção e correção

Contenha revertendo o commit que afrouxou `autorizar()` em
`src/gateway_mcp.py` ou desativando o workflow afetado. Corrija na mesma
passada com teste que reproduz a travessia exata em `tests/`, nunca só
com ajuste de documentação. Credencial de verdade nunca entra neste
repositório: se uma aparecer, trate como comprometida, rotacione na
origem e limpe o histórico com o mantenedor.

## Comunicação e registro

Relato de vulnerabilidade chega pelo canal privado do `SECURITY.md` e
responde em até 7 dias. Incidente relevante fechado ganha postmortem
com impacto, linha do tempo, causas contribuintes e ações preventivas
com dono e prazo, sem culpar pessoa, e registro no CHANGELOG ligado ao
commit da correção. O mantenedor é o dono do repositório e quem declara
o incidente encerrado, depois de CI verde no HEAD e bateria de
travessia completa passando.
