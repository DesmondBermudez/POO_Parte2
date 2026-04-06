class Ciudad:
    def __init__(self, salida_destino, hora_actual):
        self.__salida_destino = salida_destino
        self.__hora_actual = hora_actual

    @property
    def salida_destino(self):
        return self.__salida_destino

    @salida_destino.setter
    def salida_destino(self, salida_destino):
        self.__salida_destino = salida_destino

    @property
    def hora_actual(self):
        return self.__hora_actual

    @hora_actual.setter
    def hora_actual(self, hora_actual):
        self.__hora_actual = hora_actual

    def __str__(self) -> str:
        return (f"Ciudad: {self.__salida_destino} | "
                f"Hora Actual: {self.__hora_actual}")