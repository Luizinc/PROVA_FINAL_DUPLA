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


if __name__ == '__main__':
    app.run(debug=True)