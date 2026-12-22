# Clientes que se cadastram sozinhos: CRM automático no WhatsApp

> Exemplo fictício. Nenhum cliente, telefone ou pedido real neste documento.
> Produto: [MindCreator](https://mindcreator.com.br) — vendas pelo WhatsApp com catálogo, Pix, leilões e splits.

## A dor

A loja vende no grupo e no privado, mas a lista de clientes mora na cabeça do dono e em conversas soltas. Quando chega a hora de cobrar, avisar uma reposição ou separar um envio, ninguém sabe quem comprou o quê.

## Como funciona no MindCreator

1. **Comprou, cadastrou.** Quem fecha um pedido entra automaticamente na base de Clientes da loja.
2. **Dedupe por telefone.** O mesmo número não vira dois cadastros: o telefone é a identidade do cliente, e compras novas se somam ao mesmo histórico.
3. **Histórico junto do pedido.** Pedidos, endereço confirmado e documento para etiqueta (validado e mascarado) ficam ligados ao cliente, não perdidos na conversa.
4. **Cobrança e envio sem caçar conversa.** A cobrança discriminada e a etiqueta usam o cadastro já conferido, com confirmação do dono antes de qualquer envio.

## Exemplo fictício

```text
Cliente fictícia: Maria Exemplo
Pedido 1: conjunto tamanho M, cor preta — pago via Pix da loja
Pedido 2 (semana seguinte, mesmo telefone): reposição tamanho M
Resultado: um único cadastro, dois pedidos no histórico, endereço já confirmado
```

## Limites honestos

- Cadastro automático não é lista para spam: campanha só para quem tem relação com a loja e com saída fácil.
- Dado de cliente é da loja, isolado por tenant; não é compartilhado entre lojas.
- O assistente de IA conectado pelo dono opera só a própria loja, com chave revogável e auditoria.

Planos reais: Starter R$ 147/mês, Pro R$ 199/mês, Premium R$ 497/mês.
Comece em https://mindcreator.com.br
