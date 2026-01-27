from flask import Flask
from elasticsearch_utils import get_es_cli

app = Flask(__name__)


@app.route('/')
def health():
    es_cli = get_es_cli()

    return 'My Pokemon Service is UP!'
