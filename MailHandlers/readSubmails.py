from GmailAuth import gmailClient

#instance of the gmail service jo hum use karrhe hai
service = gmailClient()

def search_messages_id(service, query):
    results = service.users().messages().list(
        userId="me",
        q=query
    ).execute()

    messages = results.get("messages", [])
    return messages


seen = set()
sub_messages = []

def getMessagesByQuery(query):
    service = gmailClient()
    messages = search_messages_id(service, query)
    for message in messages:
        messageId = message["id"]
        msg = service.users().messages().get(
            userId="me",
            id=messageId,
            format="metadata",
            metadataHeaders=["From", "Subject", "Date"]
        ).execute()


        sender = (h['value'] for h in msg['payload']['headers'] if h['name'] == 'From')
        subject = (h["value"] for h in msg['payload']['headers'] if h['name']== 'Subject')

        emailst = sender.find("<")
        emailend = sender.find(">")
        senderEmail = sender[emailst+1 : emailend]
        if sender not in seen:
            seen.add(sender)
            sub_messages.append({"message_id": messageId,"message_sender": sender, "subject": subject})


if __name__ == "__main__":
    query = "subject: Renew OR subscription"
    getMessagesByQuery(query)