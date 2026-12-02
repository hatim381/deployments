from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:d031a86d67a19c47fdc9d16c0ec47f830f92f5c0'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/hatim381/kraken-bootstrap@sha256:5efa50843a0f56145e39caef8dc009b8b1dd747795615d7b0b3bbdd4b06451b9',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
