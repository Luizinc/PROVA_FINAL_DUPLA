from flask import Flask,render_template
from datetime import datetime

#carrega as funcionalidades do flask no app
app=Flask(__name__)

#atualiza as datas
@app.context_processor
def atualizar_data():
    return {'anoAtual':datetime.now().year}

#carrega a pagina index
@app.route('/')
def home():
    return render_template('home.html')
@app.route('/contato')
def contato():
    return render_template('contato.html')
@app.route('/equipe')
def equipe():
    return render_template('equipe.html')
@app.route('/portifolio')
def portifolio():
    return render_template('portifolio.html')
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')
@app.route('/servicos')
def servicos():
    return render_template('servicos.html')


if __name__ == '__main__':
    app.run(debug=True)