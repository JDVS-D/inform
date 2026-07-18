from flask import Flask, render_template, request, send_file
from pdf import generar_pdf


app = Flask(__name__)


productos = []


@app.route("/")
def inicio():

    return render_template("index.html", productos=productos)



@app.route("/agregar", methods=["POST"])
def agregar():

    nombre = request.form["nombre"].strip()


    try:

        cantidad = int(request.form["cantidad"])

        precio = float(request.form["precio"])


    except ValueError:

        return "Error: Los datos ingresados no son válidos"


    # Seguridad extra por si alguien evita el HTML

    if cantidad <= 0:

        return "Error: La cantidad debe ser mayor a cero"


    if precio <= 0:

        return "Error: El precio debe ser mayor a cero"



    subtotal = cantidad * precio


    producto = {

        "nombre": nombre,

        "cantidad": cantidad,

        "precio": precio,

        "subtotal": subtotal

    }


    productos.append(producto)


    return render_template("index.html", productos=productos)




# RUTA PARA GENERAR PDF

@app.route("/generar_pdf")
def crear_pdf():

    archivo = generar_pdf(productos)


    return send_file(

        archivo,

        as_attachment=True

    )




@app.route("/limpiar")
def limpiar():

    productos.clear()


    return render_template("index.html", productos=productos)




if __name__ == "__main__":

    app.run(debug=True)