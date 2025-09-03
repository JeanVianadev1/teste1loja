
from flask import Flask, render_template, request
import requests

app = Flask(__name__)

MELI_API = "https://api.mercadolibre.com/sites/MLB/search"

@app.route('/')
def index():
    query = request.args.get('q', 'eletronicos')
    response = requests.get(MELI_API, params={'q': query, 'limit': 10})
    produtos = response.json().get('results', [])
    return render_template('index.html', produtos=produtos, query=query)

if __name__ == "__main__":
    app.run(debug=True)
