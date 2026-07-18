from reportlab.pdfgen import canvas
from datetime import datetime
import os



def generar_pdf(productos):

    # Crear nombre único para el PDF
    fecha_archivo = datetime.now().strftime("%d-%m-%Y_%H-%M")

    nombre_archivo = f"Informe_{fecha_archivo}.pdf"



    # Carpeta donde se guardarán los PDF
    carpeta_pdf = "pdf_generados"


    # Crear carpeta si no existe
    if not os.path.exists(carpeta_pdf):

        os.makedirs(carpeta_pdf)



    # Crear ruta completa del archivo
    ruta_pdf = os.path.join(carpeta_pdf, nombre_archivo)



    pdf = canvas.Canvas(ruta_pdf)



    fecha = datetime.now().strftime("%d/%m/%Y")



    pdf.setFont("Helvetica-Bold", 16)

    pdf.drawString(100, 750, "Informe de Productos")



    pdf.setFont("Helvetica", 12)

    pdf.drawString(100, 720, f"Fecha: {fecha}")



    y = 680



    pdf.drawString(100, y, "Producto")

    pdf.drawString(250, y, "Cantidad")

    pdf.drawString(350, y, "Precio")

    pdf.drawString(450, y, "Subtotal")



    y -= 30



    total_general = 0



    for producto in productos:


        pdf.drawString(
            100,
            y,
            producto["nombre"]
        )


        pdf.drawString(
            250,
            y,
            str(producto["cantidad"])
        )


        pdf.drawString(
            350,
            y,
            f"${producto['precio']:.2f}"
        )


        pdf.drawString(
            450,
            y,
            f"${producto['subtotal']:.2f}"
        )



        total_general += producto["subtotal"]


        y -= 25




    y -= 20



    pdf.drawString(
        350,
        y,
        f"TOTAL: ${total_general:.2f}"
    )



    pdf.save()



    # Devuelve la ruta completa del PDF
    return ruta_pdf