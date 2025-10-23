# %% Import the required libraries
import requests
import json
import google.auth
from google.auth.transport.requests import Request
import os

# %% Define the table and dataset
PROJECT_ID = os.getenv('PROJECT_ID',"YOUR-PROJECT-ID")
DATASET_ID = os.getenv('DATASET_ID',"bq_demos")
TABLE_ID = os.getenv('TABLE_ID',"products")

# %% Define the BigQuery REST API endpoints

BIGQUERY_API_V2_ENDPOINT = f'https://bigquery.googleapis.com/bigquery/v2/projects/{PROJECT_ID}'
BIGQUERY_INSERT_ENDPOINT = f'{BIGQUERY_API_V2_ENDPOINT}/datasets/{DATASET_ID}/tables/{TABLE_ID}/insertAll'
BIGQUERY_QUERY_ENDPOINT = f'{BIGQUERY_API_V2_ENDPOINT}/queries'
# %% Use Application Default Credentials (ADC)
credentials, project = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])

#  Refresh the token
credentials.refresh(Request())
access_token = credentials.token

def run_query(query):
    """Executes a query in BigQuery and returns the response."""
    return requests.post(
        BIGQUERY_QUERY_ENDPOINT,
        headers={
            'Authorization': f'Bearer {credentials.token}',
            'Content-Type': 'application/json'
        },
        data=json.dumps({
            "query": query,
            "useLegacySql": False
        })
    )

def print_table_content():
    """Fetches and prints the content of the BigQuery table."""
    print("\n--- Current Table Content ---")
    query = f"SELECT sku, name, price FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}` ORDER BY sku"
    response = run_query(query)

    if response.status_code != 200:
        print(f"Error fetching table content: {response.text}")
        return

    result = response.json()
    rows = result.get('rows', [])

    if not rows:
        print("Table is empty.")
        return

    # Print header
    headers = [field['name'] for field in result['schema']['fields']]
    print(f"{headers[0]:<15} | {headers[1]:<20} | {headers[2]:>10}")
    print("-" * 50)

    # Print rows
    for row in rows:
        sku = row['f'][0]['v']
        name = row['f'][1]['v']
        price = float(row['f'][2]['v'])
        print(f"{sku:<15} | {name:<20} | {price:>10.2f}")
    print("-" * 50)

# %% Start the interactive menu loop
while True:
    #  Create a menu for the user
    print("\n--- BigQuery Product Inserter ---")
    print("Select an option:")
    print("  1. Insert a new product")
    print("  2. Delete a product by SKU") # Corrected indentation
    print("  3. List all products")
    print("  q. Quit the application")
    choice = input("Your choice: ")
 
    if choice.lower() == 'q':
        print("Exiting application.")
        break

    elif choice == '1':
        print("\nEnter the product details to insert into BigQuery.")
        sku = input("SKU: ")
        name = input("Name: ")
        price_str = input("Price: ")
 
        try:
            price = float(price_str)
        except ValueError:
            print("\nError: Price must be a valid number. Please try again.")
            continue

        # Use an INSERT DML statement via the query endpoint to avoid the streaming buffer
        insert_query = f"""
        INSERT INTO `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}` (sku, name, price)
        VALUES('{sku}', '{name}', {price})
        """
        
        response = run_query(insert_query)
 
        if response.status_code == 200:
            # A successful DML query may not return insertErrors, check for job completion
            if 'jobComplete' in response.json() and response.json()['jobComplete']:
                print('\nRow successfully inserted!')
                print_table_content()
            else:
                print(f'\nError inserting row: {response.text}')
        else:
            print(f'\nError inserting row: {response.text}')

    elif choice == '2':
        print("\nEnter the SKU of the product to delete.")
        sku_to_delete = input("SKU: ")

        if not sku_to_delete:
            print("\nError: SKU cannot be empty. Please try again.")
            continue

        # DML statements are executed via the query API
        delete_query = f"DELETE FROM `{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}` WHERE sku = '{sku_to_delete}'"
        
        response = run_query(delete_query)

        if response.status_code == 200:
            result = response.json()
            # A successful DML query returns job statistics, like numDmlAffectedRows
            if 'numDmlAffectedRows' in result:
                rows_deleted = int(result['numDmlAffectedRows'])
                if rows_deleted > 0:
                    print(f"\nSuccessfully deleted {rows_deleted} row(s) with SKU '{sku_to_delete}'.")
                else:
                    print(f"\nNo rows found with SKU '{sku_to_delete}'. Nothing was deleted.")
            else:
                 print(f"\nDelete operation completed, but couldn't verify affected rows.")
            print_table_content()
        else:
            print(f"\nError deleting row: {response.text}")

    elif choice == '3':
        print_table_content()

    else:
        print("\nInvalid choice. Please try again.")

# %%
