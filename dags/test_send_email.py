from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
import os

sys.path.insert(0, '/opt/airflow/plugins')
from ms_graph_helper import MSGraphHelper

def send_test_email():
    helper = MSGraphHelper()
    
    subject = "✅ Test Email từ Airflow - Email Automation System"
    
    body = """
    <html>
    <body style="font-family: Arial, sans-serif; padding: 20px;">
        <h2 style="color: #0078d4;">🚀 Airflow Email Automation</h2>
        <p>Xin chào,</p>
        <p>Đây là email test từ hệ thống <strong>Airflow Email Automation</strong> 
        của MobiFone.</p>
        <hr/>
        <p>✅ Kết nối Microsoft Graph API: <strong>Thành công</strong></p>
        <p>✅ Airflow DAG: <strong>Hoạt động</strong></p>
        <hr/>
        <p style="color: gray; font-size: 12px;">
            Gửi lúc: {{ ds }} | Airflow Email System v1.0
        </p>
    </body>
    </html>
    """
    
    # Thay bằng email nhận test — có thể dùng chính email của bạn
    to_email = "quan.nguyenminh@mobifone.vn"
    
    send_test_email_func(subject, body, to_email)

def send_test_email_func(subject, body, to_email):
    helper = MSGraphHelper()
    helper.send_email(subject, body, to_email)

with DAG(
    dag_id='test_send_email',
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,  # Chạy thủ công
    catchup=False,
    tags=['test', 'email'],
    description='DAG test gửi email qua Microsoft Graph API'
) as dag:

    task_send_email = PythonOperator(
        task_id='send_test_email',
        python_callable=send_test_email,
    )

    task_send_email