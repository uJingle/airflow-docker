# Note: sqlmesh.schedulers.airflow module is not available in sqlmesh 0.228.1
# This module may have been removed or changed in newer versions of sqlmesh.
# Please check sqlmesh documentation for the correct way to integrate with Airflow.

# Temporary workaround: Using BashOperator to run sqlmesh CLI commands
from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="example_sqlmesh_incremental",
    start_date=datetime(2025, 12, 25),
    schedule="@daily",
    catchup=True,
    description="SQLMesh DAG using CLI commands",
) as dag:
    
    sqlmesh_run = BashOperator(
        task_id="sqlmesh_run",
        bash_command="cd /opt/sqlmesh && sqlmesh run --select-model any_incremental_model",
        cwd="/opt/sqlmesh",
    )
    
    sqlmesh_run
