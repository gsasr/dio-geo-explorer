# Geo-Explorer

Projeto de portfólio para o desafio **Construindo Seu Primeiro Produto com um Agente de IA**, da DIO. O Geo-Explorer consulta planos de estudo em Python, JavaScript e SQL, seleciona exercícios de código conforme o nível e emite certificados fictícios após declaração de conclusão.

## Executar

O projeto requer Python 3.11 ou superior. Na pasta do projeto, crie um ambiente virtual e instale o pacote com o extra do servidor MCP.

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[mcp]"
.\.venv\Scripts\python.exe -m geo_explorer --help
```

**Linux e macOS**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[mcp]"
.venv/bin/python -m geo_explorer --help
```

A instalação do extra baixa o SDK MCP. Os três comandos consultam dados locais e funcionam também sem instalar dependências. Nesse caso, execute `python -m geo_explorer` a partir da raiz do projeto.

## Usar os comandos

Use o Python do ambiente virtual no lugar de `python` se ele estiver desativado.

| Comando | O que entrega |
| --- | --- |
| `python -m geo_explorer trilha Python` | Os módulos e a carga horária de todos os níveis de Python |
| `python -m geo_explorer trilha JavaScript --nivel intermediário` | O plano de estudos de um nível específico |
| `python -m geo_explorer desafio SQL avançado` | Um enunciado de código com critérios de aceitação |
| `python -m geo_explorer certificado Python iniciante --nome "Ana Exemplo" --concluido` | Os dados de um certificado fictício no terminal |
| `python -m geo_explorer certificado Python iniciante --nome "Ana Exemplo" --concluido --saida certificado.html` | Um certificado HTML que pode ser aberto, impresso ou salvo como PDF no navegador |

Os níveis são iniciante, intermediário e avançado. Tecnologia e nível aceitam variações de maiúsculas e acentos. O certificado exige `--concluido` como autodeclaração. O código de emissão identifica a execução e o certificado tem finalidade educacional. Para gerar HTML, escolha um arquivo novo em uma pasta existente.

## Testar

```bash
python -m unittest discover -s tests -v
```

A suíte cobre os dados, os três comandos pela CLI, erros de entrada, a exportação HTML e a comunicação por MCP. A verificação MCP usa o SDK para abrir o servidor como subprocesso, descobrir as ferramentas e chamar cada uma. Instale o extra `mcp` para incluir esse teste.

## Usar com o IBM Bob

O [guia de integração com o IBM Bob](docs/ibm-bob.md) mostra a configuração do servidor, exemplos para testar as ferramentas no chat e prompts para pedir ao agente uma revisão do código e dos testes.

## Organização

| Caminho | Responsabilidade |
| --- | --- |
| `geo_explorer/dados/trilhas.json` | Catálogo fictício de tecnologias, módulos e desafios |
| `geo_explorer/comandos.py` | Regras compartilhadas pela CLI e pelo MCP |
| `geo_explorer/cli.py` | Argumentos, apresentação dos resultados e gravação do HTML |
| `geo_explorer/servidor_mcp.py` | Três ferramentas MCP locais pelo transporte stdio |
| `tests/` | Testes automatizados |
| `docs/` | Integração e roteiro de revisão com o IBM Bob |

## Melhorias implementadas

- Nove combinações de tecnologia e nível, cada uma com exercício e critérios de aceitação.
- Certificado HTML para impressão, com nome, carga horária e código de emissão.
- Aceitação de acentos na CLI e mensagens que listam as tecnologias ou níveis disponíveis.

## Aprendizados do desafio

- Reutilizar as regras de negócio entre CLI e MCP mantém as respostas consistentes e permite testar as duas interfaces com a mesma base.
- Separar o catálogo JSON das regras permite adicionar trilhas e exercícios editando os dados.
- Testar um cliente MCP real valida a descoberta das ferramentas, o formato das respostas e o tratamento de erros durante a comunicação com o servidor.
