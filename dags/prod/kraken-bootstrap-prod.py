from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='45 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:32275a4b8ac17becafd0cd9de39bb130571c9718'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/hatim381/kraken-bootstrap@sha256:4635d39f0a05fee7da2b6ccaa39f62446a1d4c2861046d112ab49730e3e0f6a9',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
