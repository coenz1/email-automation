FROM apache/airflow:2.9.2

USER root
RUN apt-get update && apt-get install -y \
    libaio1 \
    wget \
    unzip \
    && rm -rf /var/lib/apt/lists/*

USER airflow

RUN pip install --no-cache-dir \
    oracledb \
    pandas \
    openpyxl \
    exchangelib \
    requests \
    msal