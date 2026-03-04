from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
SERVICE_ACCOUNT_FILE = 'credentials.json'


def fetch_google_docs():

    creds = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )

    service = build('drive', 'v3', credentials=creds)

    results = service.files().list(
        q="mimeType='application/vnd.google-apps.document'",
        fields="files(id, name)"
    ).execute()

    items = results.get('files', [])

    documents = []

    for item in items:
        file_id = item['id']
        file_name = item['name']

        request = service.files().export_media(
            fileId=file_id,
            mimeType='text/plain'
        )

        content = request.execute().decode("utf-8")

        documents.append({
            "content": content,
            "source": file_name
        })

    return documents