from BoletoAvion.BoletoAvion import BoletoAvion
from BoletoAvion.AlimentoExtra import AlimentoExtra
from Cliente.Cliente import Cliente
from BoletoAvion.Ciudad import Ciudad


class BoletoEjecutivo(BoletoAvion):
    def __init__(self,
                 valor_boleto: float,
                 impuesto_salida: float,
                 hora_salida: str,
                 hora_llegada: str,
                 cliente: Cliente,
                 ciudad_salida: Ciudad,
                 ciudad_destino: Ciudad):

        super().__init__(valor_boleto, impuesto_salida,
                         hora_salida, hora_llegada,
                         cliente, ciudad_salida, ciudad_destino)
        self.__alimentos: list[AlimentoExtra] = []

    @property
    def alimentos(self) -> list[AlimentoExtra]:
        return self.__alimentos

    def agregar_alimento(self, alimento: AlimentoExtra):
        self.__alimentos.append(alimento)

    def total_alimentos(self) -> float:
        return sum(a.precio for a in self.__alimentos)

    def precio_pagar(self) -> float:
        return self.subtotal_base() + self.total_alimentos()

    def __str__(self) -> str:
        alimentos_str = "\n".join(f"    - {a}" for a in self.__alimentos)
        if not alimentos_str:
            alimentos_str = "    (sin alimentos extras)"

        return (f"=== Boleto Ejecutivo ===\n"
                f"{self.detalle_base()}\n"
                f"  Subtotal Base  : ${self.subtotal_base():.2f}\n"
                f"  Alimentos Extras:\n{alimentos_str}\n"
                f"  Total Alimentos: ${self.total_alimentos():.2f}\n"
                f"  Precio Final   : ${self.precio_pagar():.2f}")
