from flask import Flask, render_template
from utils import db
import os
import json
from flask import flash, redirect
from flask_migrate import Migrate
from models import Usuario

app = Flask(__name__)

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')

db_usuario = os.getenv('DB_USERNAME')
db_senha = os.getenv('DB_PASSWORD')
db_database = os.getenv('DB_DATABASE')
db_host = os.getenv('DB_HOST')
db_port = os.getenv('DB_PORT')

app.config['SQLALCHEMY_DATABASE_URI'] = (f"mysql+pymysql://{db_usuario}:{db_senha}@{db_host}:{db_port}/{db_database}")
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app,db)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cardapio')
def cardapio():
    return render_template('cardapio.html')

@app.route('/faleconosco')
def faleconosco():
    return render_template('faleconosco.html')

@app.route('/avaliacoes')
def avaliacoes():
    return render_template('avaliacoes.html')

@app.route('/login')
def login():
    return render_template('login.html')


if __name__ == "__main__":
    app.run(debug=True)
    