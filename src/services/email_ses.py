from interfaces import EmailServiceInterface

class EmailSESService(EmailServiceInterface):
    def send_email(self, to: str, subject: str, body: str) -> bool:
        # Implement AWS SES email sending logic here
        print(f"Sending email via AWS SES to {to} with subject '{subject}'")
        return True

