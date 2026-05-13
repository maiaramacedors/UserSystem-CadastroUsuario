# Matar porta: identificar porta sendo usada:lsof -i : 5000 --> pega ID e usa kill -9 ID da porta exemplo : kill -9 7723 (-9 para forçar, sem ele ainda funciona)
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

clientes = [

]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":

        nome = request.form.get("nome")
        email = request.form.get("email")
        telefone = request.form.get("telefone")
        endereco = request.form.get("endereco")
        senha= request.form.get("senha")

        #verifica se o e-mail informado já existe
        for cliente in clientes:
            if cliente["email"] == email:
                return "E-mail já cadastrado! Tente entrar com outro e-mail."

        #Validação da senha, len (tamanho) da senha
        if len(senha) < 8:
            return "A senha deve ter no mínimo 8 caracteres."

        #isalpha verifica se o texto possui somente letras
        if senha.isalpha():
            return "A senha deve possuir pelo menos um número."

        novo_cliente = {
            "nome": nome,
            "email":email,
            "telefone": telefone,
            "endereco": endereco
        }

        clientes.append(novo_cliente)

        return redirect(url_for("listar"))

    return render_template("cadastro.html")

@app.route("/lista")
def listar():
    return render_template("lista.html", clientes=clientes)

if __name__ == "__main__":
    app.run(debug=True)
