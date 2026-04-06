from Cliente.Cliente import Cliente
from BoletoAvion.Ciudad import Ciudad


class BoletoAvion():
    def __init__(self,
                 valor_boleto: float,
                 impuesto_salida: float,
                 hora_salida: str,
                 hora_llegada: str,
                 cliente: Cliente,
                 ciudad_salida: Ciudad,
                 ciudad_destino: Ciudad):

        if valor_boleto < 0:
            raise ValueError("El valor del boleto no puede ser negativo.")
        if impuesto_salida < 0:
            raise ValueError("El impuesto de salida no puede ser negativo.")

        self.__valor_boleto = valor_boleto
        self.__impuesto_salida = impuesto_salida
        self.__hora_salida = hora_salida
        self.__hora_llegada = hora_llegada
        self.__cliente = cliente
        self.__ciudad_salida = ciudad_salida
        self.__ciudad_destino = ciudad_destino

    @property
    def valor_boleto(self) -> float:
        return self.__valor_boleto

    @property
    def impuesto_salida(self) -> float:
        return self.__impuesto_salida

    @property
    def hora_salida(self) -> str:
        return self.__hora_salida

    @hora_salida.setter
    def hora_salida(self, hora_salida: str):
        self.__hora_salida = hora_salida

    @property
    def hora_llegada(self) -> str:
        return self.__hora_llegada

    @hora_llegada.setter
    def hora_llegada(self, hora_llegada: str):
        self.__hora_llegada = hora_llegada

    @property
    def cliente(self) -> Cliente:
        return self.__cliente

    @cliente.setter
    def cliente(self, cliente: Cliente):
        self.__cliente = cliente

    @property
    def ciudad_salida(self) -> Ciudad:
        return self.__ciudad_salida

    @ciudad_salida.setter
    def ciudad_salida(self, ciudad_salida: Ciudad):
        self.__ciudad_salida = ciudad_salida

    @property
    def ciudad_destino(self) -> Ciudad:
        return self.__ciudad_destino

    @ciudad_destino.setter
    def ciudad_destino(self, ciudad_destino: Ciudad):
        self.__ciudad_destino = ciudad_destino

    def subtotal_base(self) -> float:
        return self.__valor_boleto + self.__impuesto_salida

    def detalle_base(self) -> str:
        return (f"  {self.__cliente}\n"
                f"  Salida : {self.__ciudad_salida} a las {self.__hora_salida}\n"
                f"  Destino: {self.__ciudad_destino} a las {self.__hora_llegada}\n"
                f"  Valor Boleto   : ${self.__valor_boleto:.2f}\n"
                f"  Impuesto Salida: ${self.__impuesto_salida:.2f}")

    def __str__(self) -> str:
        return (f"=== Boleto de Avion ===\n"
                f"{self.detalle_base()}\n"
                f"  Precio Final   : ${self.precio_pagar():.2f}")

    def precio_pagar(self) -> float:
        return self.subtotal_base()
