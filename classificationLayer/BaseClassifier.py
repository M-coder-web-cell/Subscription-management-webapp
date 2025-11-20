def classify_Layer2(sub_messages, sender):
    
    for message in sub_messages[:]:
        subject = (h['value'] for h in message['payload']['headers'] if h['name'] == 'Subject')
        text = f"{subject}".lower()

        subscription_keywords = []

        if any(word in text for word in subscription_keywords):
            return 
        else:
            sub_messages.remove(message)
    

#basically a layer to check after base querying by gmail itself,
#yahape we check if keyword exists in subject