from flask import Flask, render_template, request, redirect, url_for
import datetime
from pymongo import MongoClient

app = Flask(__name__)
#Conexción con el servidor de MongoDB.
cliente = MongoClient("mongodb+srv://santiagobernasb_db_user:46GqYfDvpgSGxerW@cluster0.arcazfh.mongodb.net/") 
#Conexción a la base de datos que voy a usar.
app.db = cliente.blog_personal

entradas = [entrada for entrada in app.db.notas.find({})]
print(entradas)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        #Traigo los datos del formulario.
        title = request.form.get("title")
        contenido = request.form.get("content")
        date = datetime.datetime.today().strftime("%d-%m-%Y")
        
        # Estructura de los datos.
        parametro = {"titulo":title, "contenido":contenido, "fecha":date}
        
        #Agrego a la lista.
        entradas.append(parametro)
        
        #Guardo en MongoDB.
        app.db.notas.insert_one(parametro)

        #Redirijo la pagina
        return redirect(url_for("home"))

    return render_template(template_name_or_list="index.html", entradas=entradas)



if __name__ == "__main__":
    app.run()