from mimetypes import MimeTypes
from email.message import EmailMessage
import smtplib
import os


def generate_email(subject, sender, recipient, body, attachment=None):
    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = recipient
    message.set_content(body)

    if attachment:
        attachment_filename = os.path.basename(attachment)
        mime_type = MimeTypes.guess_type(attachment)[0]
        mime_subtype = mime_type.split("/", 1)

        with open(attachment) as file:
            message.add_attachment(file.read(), maintype=mime_type, subtype=mime_subtype,
                                   filename=attachment_filename)

    return message


def send_email(message):
    mail_server = smtplib.SMTP("localhost")
    mail_server.send_message(message)
    mail_server.quit()
