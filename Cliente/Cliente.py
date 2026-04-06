class Cliente:
    def __init__(self, name:str, address:str, phone:str):
        self.__name = name
        self.__address = address
        self.__phone = phone

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def address(self):
        return self.__address

    @address.setter
    def address(self, address):
        self.__address = address

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, phone):
        self.__phone = phone

    def __str__(self) -> str:
        return (f"Cliente: {self.__name} | "
                f"Dirección: {self.__address} | "
                f"Teléfono: {self.__phone}")