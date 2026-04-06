# POO Parte 2

<p align="center">
  <strong>Sistema de emisión de boletos de avión en Python con Flask</strong>
</p>

<p align="center">
  Proyecto académico orientado a Programación Orientada a Objetos, con soporte para boletos normales, boletos de cliente frecuente y boletos ejecutivos con alimentos extra.
</p>

---

## Descripción

Este proyecto implementa un pequeño sistema de emisión de boletos de avión usando Python y Flask.

El objetivo principal es aplicar conceptos de Programación Orientada a Objetos como:

- Encapsulamiento
- Herencia
- Composición
- Reutilización de clases

La aplicación permite emitir distintos tipos de boletos desde una interfaz web y visualizar la confirmación de emisión con un formato más profesional.

---

## Tipos de boleto

El sistema permite trabajar con los siguientes tipos:

- **Boleto normal**
  - Calcula el total usando el valor base del boleto más el impuesto de salida.

- **Boleto de cliente frecuente**
  - Aplica un descuento porcentual sobre el valor del boleto.

- **Boleto ejecutivo**
  - Permite agregar alimentos extra al costo final.
  - Se pueden añadir hasta 3 alimentos.

---

## Funcionalidades

- Registro de datos del cliente
- Registro de ciudad de salida y destino
- Selección de tipo de boleto
- Cálculo del precio final según el tipo de boleto
- Manejo de alimentos extra en boletos ejecutivos
- Vista visual de confirmación de emisión
- Opción para abrir una versión imprimible y descargar en PDF desde el navegador

---

## Estructura del proyecto

```text
POO_Parte2/
├── app.py
├── README.md
├── Cliente/
│   └── Cliente.py
├── BoletoAvion/
│   ├── AlimentoExtra.py
│   ├── BoletoAvion.py
│   ├── BoletoClienteFrecuente.py
│   ├── BoletoEjecutivo.py
│   └── Ciudad.py
└── Templates/
    ├── Pruebas.html
    └── boleto_pdf.html
```

---

## Tecnologías usadas

- **Python 3**
- **Flask**
- **HTML**
- **CSS**
- **JavaScript**

---

## Requisitos

Antes de ejecutar el proyecto, asegurarce de tener instalado:

- Python 3.10 o superior
- `pip`

---

## Cómo ejecutar el proyecto

### 1. Clonar o descargar el proyecto

Si lo subes a GitHub, luego podrás clonarlo con:

```bash
git clone https://github.com/DesmondBermudez/POO_Parte2.git
cd POO_Parte2
```

Si no, también se puede abrir directamente la carpeta del proyecto en el editor.

### 2. Crear un entorno virtual

En Windows:

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

En PowerShell:

```bash
.\.venv\Scripts\Activate.ps1
```

En CMD:

```bash
.\.venv\Scripts\activate.bat
```

### 4. Instalar Flask

```bash
pip install flask
```

### 5. Ejecutar la aplicación

```bash
python app.py
```

### 6. Abrir en el navegador

Luego abre esta dirección:

```text
http://127.0.0.1:5000/
```

---

## Flujo de uso

1. Ingresa la información del vuelo.(Con valores predeterminados para prueba rapida)
2. Selecciona el tipo de boleto.
3. Si eliges:
   - **Normal**: se calcula el total básico.
   - **Cliente frecuente**: se aplica el descuento.
   - **Ejecutivo**: puedes agregar hasta 3 alimentos.
4. Presiona **Emitir Boleto**.
5. Revisa la confirmación en pantalla.
6. Si deseas, usa el botón **Descargar PDF** para generar una versión imprimible.

---

## Validaciones incluidas

El proyecto ya contempla algunas validaciones básicas:

- El valor del boleto no puede ser negativo
- El impuesto de salida no puede ser negativo
- El precio de un alimento no puede ser negativo
- El descuento debe estar entre `0` y `1` internamente

---

## Propósito académico

Este proyecto fue desarrollado como práctica de Programación Orientada a Objetos, buscando representar de forma sencilla una situación real mediante clases relacionadas entre sí.

Más que un sistema comercial completo, el enfoque está en demostrar:

- diseño de clases
- especialización por herencia
- separación de responsabilidades

---

