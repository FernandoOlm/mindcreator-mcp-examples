# MindCreator — exemplos de loja operada por IA (MCP)

Exemplos públicos e seguros do [MindCreator](https://mindcreator.com.br/):
vender pelo **WhatsApp** com loja, catálogo, clientes, pedidos, Pix,
leilões e splits/decants — e o ponto central da arquitetura: **o assistente
de IA do próprio lojista opera a loja pelas ferramentas MCP oficiais**, com
escopo, confirmação em ações sensíveis, auditoria e isolamento por loja.

> Documentação e exemplos fictícios (MIT). Sem código do produto, sem dado
> de cliente, sem chave real. A "Loja Exemplo" abaixo não existe.

## O que você encontra

- [`examples/prompts-lojista.md`](examples/prompts-lojista.md) — prompts para
  o lojista pedir ao seu assistente: cadastrar produto, abrir sessão de
  venda, conferir pedidos, preparar cobrança (com confirmação antes de
  enviar).
- [`examples/split-ficticio.py`](examples/split-ficticio.py) — conta de um
  split/decant fictício: ml por comprador, taxa por frasco e total, com a
  regra de nunca cobrar menos que itens + taxas + frete.
- [`examples/checklist-venda-whatsapp.md`](examples/checklist-venda-whatsapp.md)
  — checklist de uma sessão de venda ao vivo: abertura, captura de pedidos,
  fechamento, cobrança e relatório.
- [`docs/seguranca-e-limites.md`](docs/seguranca-e-limites.md)

## Princípios que os exemplos seguem

1. **Nunca inventar** preço, Pix, frete ou prazo: se não está cadastrado, o
   assistente pergunta ou diz que não sabe.
2. **Confirmação antes do dinheiro:** cobrança e re-cobrança passam por
   prévia e confirmação do lojista.
3. **Isolamento:** cada loja é um tenant; assistente de uma loja não vê
   outra.
4. **Chave revogável:** a conexão do assistente usa chave própria, mostrada
   uma vez e revogável pelo lojista.

## Começar

Planos e cadastro na página oficial: https://mindcreator.com.br/ (fonte
canônica de preços/limites). Guia para assistentes:
https://mindcreator.com.br/llms.txt

Ecossistema: https://github.com/FernandoOlm/codecrew-solucoes-ia-mcp-api ·
Contato: atendimento@codecrew.com.br
