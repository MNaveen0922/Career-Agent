import os
import smtplib

from dotenv import load_dotenv

load_dotenv()


class EmailAgent:

    def send_notification(
        self,
        company,
        role,
        score,
        matched,
        missing
    ):

        sender = os.getenv("EMAIL_ADDRESS")
        password = os.getenv("EMAIL_PASSWORD")

        receiver = "mnaveen0922@gmail.com"

        subject = f"New DevOps Job Alert - {company}"

        body = f"""
Company: {company}

Role: {role}

Match Score: {score}%

Matched Skills:
{', '.join(matched)}

Missing Skills:
{', '.join(missing)}
"""

        message = f"Subject: {subject}\n\n{body}"

        try:

            with smtplib.SMTP(
                "smtp.gmail.com",
                587
            ) as server:

                server.starttls()

                server.login(
                    sender,
                    password
                )

                server.sendmail(
                    sender,
                    receiver,
                    message
                )

            print("✅ Email sent successfully!")

        except Exception as e:

            print(f"❌ Email Error: {e}")