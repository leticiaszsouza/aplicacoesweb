from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///banco.db'
db = SQLAlchemy()
db.init_app(app)

class Usuario(db.Model):
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(40), nullable=False)

    #Vai retornar a string
    def __repr__(self):
        return f"<{self.nome}>"


@app.route('/')
def index():
    return 'Olá Mundo'

if __name__ == '__main__':
#Obtendo um registro especifico
    with app.app_context():
        user = db.session.query(Usuario).filter_by(id=1).first()
        #Mudando dados
        '''user.nome="Letixia"'''

        #Excluir dados
        db.session.delete(user)
        db.session.commit()

#Adicionando dados
    '''with app.app_context():
        user = Usuario(nome='Letixia')
        db.session.add(user)
        db.session.commit()
        db.create_all'''

#Obtendo dados
'''    with app.app_context():
        usuarios = db.session.query(Usuario).all()
        for us in usuarios:
            print(f"Usuários:{us.nome}")'''


app.run()