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
