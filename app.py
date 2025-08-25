from flask import Flask

# Inicializa o app do Flask
app = Flask(__name__)

# Importa todas as rotas
from rotas import *

if __name__ == '__main__':
    app.run(debug=True)