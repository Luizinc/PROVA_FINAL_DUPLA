from flask import Flask,render_template
from datetime import datetime

app=Flask(__name__)

@app.context_processor
def atualizar_data():
    return {'anoAtual':datetime.now().year}

app.@route('/')
def home ():
    render_template('home.html')
    
if __name__ == '__main__':
    app.run(debug=True)