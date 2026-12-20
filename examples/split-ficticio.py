"""Conta de split/decant fictício (exemplo didático, sem dados reais).

Regra de ouro demonstrada: total cobrado nunca é menor que
itens + taxas + frete.
"""
from dataclasses import dataclass

@dataclass
class PedidoFicticio:
    comprador: str
    ml: int
    preco_ml: float
    taxa_frasco: float
    frete: float

    @property
    def total(self) -> float:
        return round(self.ml * self.preco_ml + self.taxa_frasco + self.frete, 2)

if __name__ == "__main__":
    pedidos = [
        PedidoFicticio("Compradora Exemplo A", ml=10, preco_ml=3.00, taxa_frasco=8.00, frete=15.00),
        PedidoFicticio("Comprador Exemplo B", ml=5, preco_ml=3.00, taxa_frasco=8.00, frete=0.00),  # retirada
    ]
    for p in pedidos:
        itens = p.ml * p.preco_ml
        assert p.total >= itens + p.taxa_frasco + p.frete
        print(f"{p.comprador}: {p.ml}ml x R$ {p.preco_ml:.2f} + taxa R$ {p.taxa_frasco:.2f}"
              f" + frete R$ {p.frete:.2f} = R$ {p.total:.2f}")
