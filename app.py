from flask import Flask, render_template, request, session
import sys
import os

# Añadir la ruta base para poder importar los módulos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from Cliente.Cliente import Cliente
from BoletoAvion.BoletoAvion import BoletoAvion
from BoletoAvion.Ciudad import Ciudad
from BoletoAvion.AlimentoExtra import AlimentoExtra
from BoletoAvion.BoletoClienteFrecuente import BoletoClienteFrecuente
from BoletoAvion.BoletoEjecutivo import BoletoEjecutivo

app = Flask(__name__, template_folder='Templates')
app.secret_key = 'poo_parte2_boleto_secret'


@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    pdf_disponible = False

    if request.method == 'POST':
        try:
            cliente = Cliente(
                request.form['nombre'],
                request.form['direccion'],
                request.form['telefono']
            )

            ciudad_salida = Ciudad(
                request.form['ciudad_salida_nombre'],
                request.form['ciudad_salida_hora']
            )
            ciudad_destino = Ciudad(
                request.form['ciudad_destino_nombre'],
                request.form['ciudad_destino_hora']
            )

            valor_boleto = float(request.form['valor_boleto'])
            impuesto_salida = float(request.form['impuesto_salida'])
            hora_salida = request.form['hora_salida']
            hora_llegada = request.form['hora_llegada']
            tipo_boleto = request.form['tipo_boleto']

            if tipo_boleto == 'normal':
                boleto = BoletoAvion(
                    valor_boleto, impuesto_salida, hora_salida, hora_llegada,
                    cliente, ciudad_salida, ciudad_destino
                )
            elif tipo_boleto == 'frecuente':
                descuento = float(request.form['descuento']) / 100.0
                boleto = BoletoClienteFrecuente(
                    valor_boleto, impuesto_salida, hora_salida, hora_llegada,
                    cliente, ciudad_salida, ciudad_destino, descuento
                )
            else:
                boleto = BoletoEjecutivo(
                    valor_boleto, impuesto_salida, hora_salida, hora_llegada,
                    cliente, ciudad_salida, ciudad_destino
                )
                for i in range(1, 4):
                    codigo = request.form.get(f'alimento_codigo_{i}', '').strip()
                    desc = request.form.get(f'alimento_desc_{i}', '').strip()
                    precio_texto = request.form.get(f'alimento_precio_{i}', '').strip()
                    if codigo and desc and precio_texto:
                        precio = float(precio_texto)
                        alimento = AlimentoExtra(codigo, desc, precio)
                        boleto.agregar_alimento(alimento)

            boleto_texto = str(boleto)
            resultado = boleto_texto.replace('\n', '<br>')
            session['boleto_pdf_lineas'] = [
                linea.strip() for linea in boleto_texto.split('\n') if linea.strip()
            ]
            pdf_disponible = True
        except Exception as e:
            resultado = f"<div class='error'>Error al emitir el boleto: {str(e)}</div>"
            session.pop('boleto_pdf_lineas', None)
    elif session.get('boleto_pdf_lineas'):
        pdf_disponible = True

    return render_template(
        'Pruebas.html',
        resultado=resultado,
        pdf_disponible=pdf_disponible
    )


@app.route('/boleto/pdf')
def boleto_pdf():
    lineas = session.get('boleto_pdf_lineas', [])
    return render_template('boleto_pdf.html', lineas=lineas, disponible=bool(lineas))


if __name__ == '__main__':
    app.run(debug=True)
