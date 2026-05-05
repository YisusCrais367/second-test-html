from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        premio = float(request.form['premio'])
        num1 = int(request.form['n1'])
        num2 = int(request.form['n2'])
        num3 = int(request.form['n3'])

        ganador = random.randint(1, 100)
        
        if num1 == ganador:
            pago = premio
            mensaje = f" LE ATINAAAAAAAAASTEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE Ganaste ${pago}. Tu numero era el ganador, felicidadesw krik"
        elif num2 == ganador:
            pago = premio * 0.5
            mensaje = f" LE ATINAAAAAAAAASTEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE Ganaste ${pago}.... por cierto el numero era {ganador} pero nos diste lastima"
        elif num3 == ganador:
            pago = premio * 0.1
            mensaje = f" LE ATINAAAAAAAAASTEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE Ganaste ${pago}.... por cierto el numero era {ganador} pero nos diste lastima"
        else:
            mensaje = f"LE ATINAAAAAAAAASTEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE Ganaste $0.... porque el numero era {ganador}."

        return render_template('index.html', mensaje=mensaje)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)