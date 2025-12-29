"""
Example DAG demonstrating Trino integration with Airflow.
This DAG connects to Trino running on localhost:8060.
"""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.trino.operators.trino import TrinoOperator
from airflow.providers.trino.hooks.trino import TrinoHook

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='trino_example',
    default_args=default_args,
    description='Example DAG for Trino integration',
    schedule=timedelta(days=1),
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['trino', 'example'],
) as dag:

    # Trino connection ID - use 'trino_default' or set via environment variable
    trino_conn_id = 'trino_default'
    
    # Example 1: Simple query execution
    show_catalogs = TrinoOperator(
        task_id='show_catalogs',
        trino_conn_id=trino_conn_id,
        sql='SHOW CATALOGS',
    )
    
    # Example 2: Query with results
    show_schemas = TrinoOperator(
        task_id='show_schemas',
        trino_conn_id=trino_conn_id,
        sql='SHOW SCHEMAS',
    )
    
    # Example 3: Custom query (modify as needed)
    custom_query = TrinoOperator(
        task_id='custom_query',
        trino_conn_id=trino_conn_id,
        sql='SELECT 1 as test_column',
    )
    
    # Set task dependencies
    show_catalogs >> show_schemas >> custom_query

