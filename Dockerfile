FROM apache/airflow:2.9.3

USER root
# install git system package
RUN apt-get update && apt-get install -y git && rm -rf /var/lib/apt/lists/*

USER airflow
# install dbt under airflow user
RUN pip install --no-cache-dir "dbt-core==1.9.0" "dbt-postgres==1.9.0" "requests" "pandas"
