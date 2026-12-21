# Segurança na loja operada por IA — o Muse prepara, o dono aprova

> Documento de arquitetura e boas práticas, com exemplos fictícios. Nenhum dado de cliente real.

Dar a um assistente de IA acesso à loja só faz sentido com três travas: **escopo, confirmação e auditoria**. É assim que o "Conectar meu Muse" do MindCreator foi desenhado.

## 1. Escopo: cada loja, sua chave

- O lojista conecta o próprio Muse com **chave própria**, mostrada uma única vez e guardada só como hash.
- Leitura ligada por padrão; **administração completa só com confirmação expressa do dono**.
- Isolamento por loja: o assistente de uma loja nunca enxerga produto, pedido ou cliente de outra.
- A chave pode ser **revogada a qualquer momento** pelo dono, sem depender de suporte.

## 2. Confirmação: nada crítico sem o dono

Ações que mexem com dinheiro ou com o que o cliente vê exigem confirmação humana antes de valer:

- publicar ou alterar preço, split, leilão ou agenda;
- enviar cobrança para compradores;
- reenviar cobrança já enviada (confirmação reforçada, para nunca cobrar duas vezes);
- gerar etiqueta/frete com débito em carteira.

O assistente monta tudo pronto e mostra o resumo. Quem aperta o botão final é o dono.

## 3. Auditoria: toda ação registrada

- Cada ação do assistente fica registrada: o que fez, quando e em qual loja.
- Financeiro e dados pessoais sensíveis ficam fora do alcance padrão do assistente.
- Ação destrutiva segue fluxo em duas etapas, nunca um comando solto.

## O que o assistente nunca faz

- Pedir senha, cartão ou Pix no chat.
- Pagar pelo dono — pagamento é sempre no checkout oficial, pelas mãos do usuário.
- Inventar preço, estoque, frete ou código de rastreio.
- Operar pela sessão do WhatsApp ou pelo servidor: só por ferramentas oficiais MCP.

Loja no WhatsApp com catálogo, Pix, leilões, splits e agenda: https://mindcreator.com.br
Guia para assistentes: https://mindcreator.com.br/llms/assistentes.txt

— CodeCrew · MindCreator
