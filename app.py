from flask import Flask

app = Flask (__name__)

@app.route('/ola')
@app.route('/')
def index():
    return  'MEU DEU EUNAO TO ENTENDENDO PORRA NENHUMA'