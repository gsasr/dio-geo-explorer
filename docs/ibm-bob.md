# Geo-Explorer no IBM Bob

1. Abra a pasta do projeto no Bob IDE e instale `.[mcp]` no ambiente virtual, conforme o README.
2. Na aba MCP das configurações do Bob, abra a configuração de projeto `.bob/mcp.json`. Use [.bob/mcp.exemplo.json](../.bob/mcp.exemplo.json) como referência. Se já houver outros servidores, adicione somente a entrada `geo-explorer` ao objeto `mcpServers`.
3. Substitua `command` pelo caminho absoluto do Python do ambiente virtual. No Windows, você pode usar barras normais como no exemplo. Em Linux ou macOS, o executável fica em `.venv/bin/python`.
4. Salve e confira na aba MCP se o servidor Geo-Explorer fica disponível com as ferramentas `trilha`, `desafio` e `certificado`. O Bob inicia o subprocesso local por stdio. O servidor não exige chave de API.
5. Teste com as mensagens abaixo, confirmando a chamada da ferramenta no Bob quando solicitado.

| Mensagem para o Bob | Resultado esperado |
| --- | --- |
| Liste os módulos e a carga horária da trilha de Python iniciante usando o Geo-Explorer. | Plano de Python iniciante com 8 horas. |
| Use o Geo-Explorer para apresentar o desafio de SQL avançado com os critérios de aceitação. | Exercício de ranking mensal com CTE e DENSE_RANK. |
| Confirmo a conclusão da trilha de Python iniciante. Emita um certificado fictício para Ana Exemplo. | Dados do certificado com tecnologia, nível, carga horária e código de emissão. |

## Revisar o projeto com o agente

Peça ao Bob para conferir a implementação, rodar a suíte e descrever o que observou. Você pode usar este prompt como ponto de partida.

> Revise como os comandos de trilha, desafio e certificado compartilham as regras entre a CLI e o MCP. Execute os testes com o Python da .venv e explique o que o teste de integração confirma. Proponha uma melhoria pequena e aguarde minha revisão antes de editar.

Ao adaptar o README para sua entrega, registre as sugestões do Bob que você avaliou, as mudanças que aceitou e o resultado que observou na aba MCP.

[Configuração MCP no IBM Bob](https://bob.ibm.com/pt/docs/ide/configuration/mcp/mcp-in-bob)
