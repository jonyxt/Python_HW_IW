import email
import smtplib
import imaplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


class Email:
    def __init__(self, login, password):
        self.login = login
        self.password = password

    def send(self, recipients, subject, message, smtp):
        msg = MIMEMultipart()
        msg['From'] = self.login
        msg['To'] = ', '.join(recipients)
        msg['Subject'] = subject
        msg.attach(MIMEText(message))
        ms = smtplib.SMTP(smtp, 587)
        ms.ehlo()
        ms.starttls()
        ms.ehlo()
        ms.login(self.login, self.password)
        ms.sendmail(self.login, ms, msg.as_string())
        ms.quit()

    def receive(self, header, imap):
        mail = imaplib.IMAP4_SSL(imap)
        mail.login(self.login, self.password)
        mail.list()
        mail.select("inbox")
        criterion = '(HEADER Subject "%s")' % header if header else 'ALL'
        result, data = mail.uid('search', None, criterion)
        assert data[0], 'There are no letters with current header'
        latest_email_uid = data[0].split()[-1]
        result, data = mail.uid('fetch', latest_email_uid, '(RFC822)')
        raw_email = data[0][1]
        email_message = email.message_from_string(raw_email)
        mail.logout()
        return email_message


if __name__ == '__main__':
    GMAIL_SMTP = "smtp.gmail.com"
    GMAIL_IMAP = "imap.gmail.com"
    user_login = 'login@gmail.com'
    user_password = 'qwerty'
    mail_subject = 'Subject'
    mail_recipients = ['vasya@email.com', 'petya@email.com']
    mail_message = 'Message'
    mail_header = None

    email_user = Email(user_login, user_password)
    email_user.send(mail_recipients, mail_subject, mail_message, GMAIL_SMTP)
    email_user.receive(mail_header, GMAIL_IMAP)