from app import app
from flask import render_template, request


@app.route('/')
def inicial():
    return render_template('index.html')

@app.route('/enviar', methods=['post'])
def menu():
    email = request.form['email']
    senha = request.form['senha']
    return render_template ('menu.html')

@app.route('/adicionar')
def adicionar():
    return render_template('adicionar.html')

@app.route('/visualizar')
def visualizar():
    return render_template('visualizar.html')


@app.route('/excluir')
def excluir():
    return render_template('excluir.html')