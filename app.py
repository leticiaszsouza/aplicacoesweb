from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/email')
@app.route('/faleconosco')


@app.route('/contato')
def contato():
    dados={'nome': 'Leticia', 'email': 'maciel.leticia@escolar.ifrn.edu.br'}
    return render_template('contato.html', dados=dados)





@app.route('/usuario', defaults={'nome': 'Desconhecido', 'sobrenome': 'Desconhecido'})
@app.route('/usuario/<nome>/<sobrenome>')
def usuario(nome, sobrenome):
    info={'nome': nome, 'sobrenome': sobrenome}
    return render_template('usuario.html', info=info)


@app.route('/perfil/<usuario>', defaults={'usuario': 'fofinho'})
@app.route('/perfil/<usuario>')
def perfil(usuario):
    return render_template('perfil.html', usuario=usuario)


@app.route('/semestre/<int:x>')
def semestre(x):
    dados = {}
    dados['atual'] = x
    dados['anterior'] = x-1
    return render_template('semestre.html', dados=dados)

@app.route('/verificaridade/<int:idade>')
def verificaridade(idade):
    if idade >= 18:
        return 'Você é maior de idade'
    else:
        return 'Você é menor de idade'
    
@app.route('/verificaridade2/<int:idade>')
def verificaridade2(idade):
    return render_template('idade.html', idade=idade)

if __name__ == '__main__':
    app.run()