class AlimentoExtra:
    def __init__(self, codigo: str, descripcion: str, precio: float):
        self.__codigo = codigo
        self.__descripcion = descripcion
        if precio < 0:
            raise ValueError("El precio del alimento no puede ser negativo.")
        self.__precio = precio


    @property
    def codigo(self):
        return self.__codigo

    @codigo.setter
    def codigo(self, codigo):
        self.__codigo = codigo

    @property
    def descripcion(self):
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, descripcion):
        self.__descripcion = descripcion

    @property
    def precio(self):
        return self.__precio

    @precio.setter
    def precio(self, precio):
        if precio < 0:
            raise ValueError("El precio del alimento no puede ser negativo.")
        self.__precio = precio


    def __str__(self) -> str:
        return (f"Código: {self.__codigo} | "
                f"Descripción: {self.__descripcion} | "
                f"Precio: ${self.__precio:.2f}")
