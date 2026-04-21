from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

carrito = []

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/agregar', methods=['POST'])
def agregar():
    nombre = request.form['nombre']
    precio = float(request.form['precio'])

    producto = {
        'nombre': nombre,
        'precio': precio
    }

    carrito.append(producto)

    return redirect(url_for('ver_carrito'))

@app.route('/carrito')
def ver_carrito():
    total = sum(p['precio'] for p in carrito)
    return render_template('carrito.html', carrito=carrito, total=total)

@app.route('/eliminar/<int:pos>')
def eliminar(pos):
    if pos < len(carrito):
        carrito.pop(pos)
    return redirect(url_for('ver_carrito'))

if __name__ == '__main__':
    app.run(debug=True)