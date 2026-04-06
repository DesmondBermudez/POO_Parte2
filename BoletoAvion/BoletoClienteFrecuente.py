from BoletoAvion.BoletoAvion import BoletoAvion
from Cliente.Cliente import Cliente
from BoletoAvion.Ciudad import Ciudad


class BoletoClienteFrecuente(BoletoAvion):
    def __init__(self,
                 valor_boleto: float,
                 impuesto_salida: float,
                 hora_salida: str,
                 hora_llegada: str,
                 cliente: Cliente,
                 ciudad_salida: Ciudad,
                 ciudad_destino: Ciudad,
                 descuento: float):

        super().__init__(valor_boleto, impuesto_salida,
                         hora_salida, hora_llegada,
                         cliente, ciudad_salida, ciudad_destino)

        self.descuento = descuento

    @property
    def descuento(self) -> float:
        return self.__descuento

    @descuento.setter
    def descuento(self, descuento: float):
        if not 0 <= descuento <= 1:
            raise ValueError("El descuento debe estar entre 0 y 1.")
        self.__descuento = descuento

    def descuento_valor(self) -> float:
        return self.__descuento * self.valor_boleto

    def precio_pagar(self) -> float:
        return self.subtotal_base() - self.descuento_valor()

    def __str__(self) -> str:
        return (f"=== Boleto Cliente Frecuente ===\n"
                f"{self.detalle_base()}\n"
                f"  Subtotal Base  : ${self.subtotal_base():.2f}\n"
                f"  Descuento ({self.__descuento * 100:.1f}%): -${self.descuento_valor():.2f}\n"
                f"  Precio Final   : ${self.precio_pagar():.2f}")
