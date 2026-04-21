from airflow.hooks.base import BaseHook
from ms_graph_helper import MSGraphHelper

class MSGraphHook(BaseHook):
    def __init__(self, conn_id=None):
        super().__init__()
        self.helper = MSGraphHelper()

    def send_mail(self, subject, body, to_email):
        """Wrapper gọi sang helper"""
        return self.helper.send_email(subject, body, to_email)