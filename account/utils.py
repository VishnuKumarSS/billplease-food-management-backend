import random

from django.conf import settings
from django.core.mail import send_mail

# The code printed on a bill, in the website's colours. Mail apps need inline styles and hex colours.
OTP_EMAIL = """\
<!DOCTYPE html>
<html lang="en">
<body style="margin: 0; background: #ffe8dc;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background: #ffe8dc;">
<tr><td align="center" style="padding: 40px 16px;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width: 440px; background: #ffffff; border: 2px solid #1f1f23; color: #1f1f23; font-family: Manrope, Helvetica, Arial, sans-serif; font-size: 16px; line-height: 1.45;">
<tr><td style="padding: 24px 28px 18px; font-family: Sentient, Georgia, serif; font-size: 28px; line-height: 1.2; color: #d2764a;">BillPlease</td></tr>
<tr><td style="padding: 0 28px;"><div style="border-top: 1px dashed #1f1f23; font-size: 0; line-height: 0;">&nbsp;</div></td></tr>
<tr><td style="padding: 18px 28px 0;">Your code</td></tr>
<tr><td style="padding: 4px 28px 14px; font-size: 36px; line-height: 1.2; font-weight: 500; letter-spacing: 4px;">{otp}</td></tr>
<tr><td style="padding: 0 28px 26px;">It expires in 5 minutes.</td></tr>
</table>
</td></tr>
</table>
</body>
</html>
"""


def generate_otp(length=6):
    """
    Generates 6 digit OTP
    """
    return ''.join(random.choices('0123456789', k=length))


def send_otp_email(email, otp):
    """
    Utility function that sends OTP to the specified email address.
    """
    subject = 'Your BillPlease code'
    message = f"Your BillPlease code is {otp}. It expires in 5 minutes."
    html_message = OTP_EMAIL.format(otp=otp)
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [email]

    send_mail(
        subject,
        message,
        from_email,
        recipient_list,
        fail_silently=False,
        html_message=html_message
    )
