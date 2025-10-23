import requests
import json
from flask import Blueprint, render_template, request, redirect, url_for
from google.auth.transport.requests import Request
from .config import Config
import logging
# Configs
PROJECT_ID = Config.PROJECT_ID
DATASET_ID = Config.DATASET_ID
TABLE_ID = Config.TABLE_ID
BIGQUERY_INSERT_ENDPOINT = f'https://bigquery.googleapis.com/bigquery/v2/projects/{PROJECT_ID}/datasets/{DATASET_ID}/tables/{TABLE_ID}/insertAll'

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
# og the project details
logger.info(f"Using Project ID: {PROJECT_ID}, Dataset ID: {DATASET_ID}, Table ID: {TABLE_ID}")

## Google Auth
def get_access_token():
    import google.auth
    credentials, project = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    credentials.refresh(Request())
    return credentials.token

## Define the Blueprint
bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/submit', methods=['POST'])
def submit():
    sku = request.form['sku']
    name = request.form['name']
    price = request.form['price']
    
    # Get the access token
    access_token = get_access_token()

    response = requests.post(
        BIGQUERY_INSERT_ENDPOINT,
        headers={
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'

            },
            data=json.dumps({
                'rows': [
                    {
                        'json': {
                            'sku': sku,
                            'name': name,
                            'price': price
                        }
                    }
                ]
            })
    )

    # Check the response
    if response.status_code == 200:
        print('Rows successfully inserted')
        return redirect(url_for('main.index'))
    else:
        print(f'Error inserting rows: {response.text}')
        return f'Error inserting rows: {response.text}', 500
