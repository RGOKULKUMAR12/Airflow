 # Airflow Project

This project contains workflows (DAGs) built with Apache Airflow.

## Requirements

- Python
- Apache Airflow

## Run locally

1. Install Apache Airflow using the [official installation guide](https://airflow.apache.org/docs/apache-airflow/stable/installation/index.html).
2. Start Airflow:

	```bash
	airflow standalone
	```

3. Open [http://localhost:8080](http://localhost:8080) and sign in with the credentials shown in the terminal.

Place workflow files in the `dags/` directory.
