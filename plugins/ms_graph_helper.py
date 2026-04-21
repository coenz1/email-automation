import requests
import json
import os
import msal

class MSGraphHelper:
    def __init__(self):
        self.client_id = os.getenv('AZURE_CLIENT_ID')
        self.tenant_id = os.getenv('AZURE_TENANT_ID')
        self.token_path = "/opt/airflow/plugins/token.json"
        self.scopes = ["https://graph.microsoft.com/Mail.Send"]

    def get_access_token(self):
        """Đọc token từ file, tự refresh nếu hết hạn"""
        with open(self.token_path, "r") as f:
            token_data = json.load(f)

        app = msal.PublicClientApplication(
            self.client_id,
            authority=f"https://login.microsoftonline.com/{self.tenant_id}"
        )

        result = app.acquire_token_by_refresh_token(
            token_data["refresh_token"],
            scopes=self.scopes
        )

        if "access_token" in result:
            with open(self.token_path, "w") as f:
                json.dump(result, f, indent=2)
            return result["access_token"]
        else:
            raise Exception(f"Không lấy được token: {result.get('error_description')}")

    def send_email(self, subject, body, to_email):
        try:
            token = self.get_access_token()
            headers = {
                'Authorization': f'Bearer {token}',
                'Content-Type': 'application/json'
            }
            email_data = {
                "message": {
                    "subject": subject,
                    "body": {
                        "contentType": "HTML",
                        "content": body
                    },
                    "toRecipients": [
                        {"emailAddress": {"address": to_email}}
                    ]
                }
            }
            # Dùng /me/sendMail thay vì /users/{email}/sendMail
            url = "https://graph.microsoft.com/v1.0/me/sendMail"
            response = requests.post(url, headers=headers, json=email_data)

            if response.status_code == 202:
                print(f"✅ Email sent successfully to {to_email}!")
            else:
                print(f"❌ Failed: {response.text}")
                response.raise_for_status()

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            raise e