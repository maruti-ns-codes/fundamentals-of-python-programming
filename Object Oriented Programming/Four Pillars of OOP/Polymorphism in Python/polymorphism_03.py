class Notification:

    def send(self):
        pass


class Email(Notification):

    def send(self):
        print("Sending notification through Email")


class SMS(Notification):

    def send(self):
        print("Sending notification through SMS")


class WhatsApp(Notification):

    def send(self):
        print("Sending notification through WhatsApp")


# Creating objects
notifications = [Email(), SMS(), WhatsApp()]

for notification in notifications:
    notification.send()
