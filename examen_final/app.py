from flask import Flask, render_template, request, redirect, session
import json

app = Flask(__name__)
app.secret_key = "secret123"

ADMIN_USER = "nachotopa"
ADMIN_PASS = "1234"

def cargar_datos():
    with open("portafolio.json", "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_datos(data):
    with open("portafolio.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

@app.route("/")
def index():
    data = cargar_datos()
    return render_template("index.html", data=data)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["user"]
        password = request.form["password"]

        if user == ADMIN_USER and password == ADMIN_PASS:
            session["admin"] = True
            return redirect("/admin")

    return render_template("login.html")

@app.route("/admin")
def admin():
    if not session.get("admin"):
        return redirect("/login")

    data = cargar_datos()
    return render_template("admin.html", data=data)

@app.route("/agregar/<seccion>", methods=["POST"])
def agregar(seccion):
    if not session.get("admin"):
        return redirect("/")

    data = cargar_datos()

    if seccion == "experiencia":
        data["experiencia"].append({
            "nombre": request.form["nombre"],
            "periodo": request.form["periodo"],
            "puesto": request.form["puesto"]
        })

    elif seccion == "formacion":
        data["formacion"].append({
            "centro": request.form["centro"],
            "periodo": request.form["periodo"],
            "estudios": request.form["estudios"]
        })

    elif seccion == "hobbies":
        data["Hobbies"].append({
            "hobbie": request.form["hobbie"],
            "descripcion": request.form["descripcion"]
        })

    guardar_datos(data)
    return redirect("/admin")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/eliminar/<seccion>/<int:index>")
def eliminar(seccion, index):
    if not session.get("admin"):
        return redirect("/")

    data = cargar_datos()

    if seccion == "experiencia":
        data["experiencia"].pop(index)

    elif seccion == "formacion":
        data["formacion"].pop(index)

    elif seccion == "hobbies":
        data["Hobbies"].pop(index)

    guardar_datos(data)
    return redirect("/admin")

if __name__ == "__main__":
    app.run(debug=True)