from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:419182058d6e513b44e8204eca802dfe579ce0d7'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/hatim381/kraken-bootstrap@sha256:c92babb59f7b1b678253b9ab80e5ba6e3e72536ef7f70e792ac6747e15ce7895',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
