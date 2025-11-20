from GmailAuth import gmailClient
from googleapiclient.errors import HttpError

def main():

    # Gmail API
    try:
        service = gmailClient()
        results = service.users().labels().list(userId="me").execute()
        labels = results.get("labels", [])

        if not labels:
            print("No labels found.")
            return

        print("Labels:")
        for label in labels:
            print(label["name"])

    except HttpError as error:
        print(f"An error occurred: {error}")

if __name__ == "__main__":
    main()
