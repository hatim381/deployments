from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:c320a182afabda2b60b8a8b7314d90895f036890'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/hatim381/kraken-bootstrap:c320a182afabda2b60b8a8b7314d90895f036890',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
