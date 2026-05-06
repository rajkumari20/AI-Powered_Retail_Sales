import pandas as pd
from sqlalchemy import create_engine
import os

def push_to_mysql(csv_path, db_name, user, password, host='localhost'):
    print(f"Connecting to MySQL and pushing data from {csv_path}...")
    df = pd.read_csv(csv_path)
    
    # Create engine
    # Adjust connection string as per your local setup
    engine = create_engine(f"mysql+mysqlconnector://{user}:{password}@{host}/{db_name}")
    
    # Push to MySQL
    try:
        df.columns = [col.lower().replace(' ', '_').replace('-', '_') for col in df.columns]
        df.to_sql('sales', con=engine, if_exists='replace', index=False)
        print("Successfully pushed data to MySQL table 'sales'.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    base_path = "/Users/rajkumariroselindevi/Downloads/AI-Retail-Analytics"
    input_file = os.path.join(base_path, "data/cleaned_superstore.csv")
    
    # These would typically come from environment variables or a config file
    DB_USER = 'root'
    DB_PASS = 'password' # USER: Replace with your MySQL password
    DB_NAME = 'retail_sales'
    
    if os.path.exists(input_file):
        # We wrap this in a comment/instruction because we don't know the user's DB credentials
        print("Note: To run this script, ensure MySQL is running and update credentials in notebooks/setup_database.py")
        # push_to_mysql(input_file, DB_NAME, DB_USER, DB_PASS)
    else:
        print(f"Error: {input_file} not found.")
