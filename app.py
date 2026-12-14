from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)

@app.context_processor
def atualizar_data():
    return {'anoAtual': datetime.now().year }

@app.route('/')
def index():
    return render_template('index.html')
@app.route('/servicos')
def servicos():
    return render_template('servicos.html')
@app.route('/sobre')
def sobre():
    return render_template('sobre-nos.html')
@app.route('/parceiros')
def parceiros():
    return render_template('nossos-parceiros.html')


if __name__ =='__main__':
    app.run(debug=True)