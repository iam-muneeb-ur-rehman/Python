"""Build an email with an attachment (this program does not send it)."""

from email.message import EmailMessage

message = EmailMessage()
message["From"] = "ali@example.com"
message["To"] = "sara@example.com"
message["Subject"] = "Weekly report"
message.set_content("Hi Sara,\nthe report is attached.\n")
message.add_attachment("day,sales\nMon,20\n", filename="report.csv")

print(message["Subject"], "|", message.get_content_type())
print("Attachments:", [part.get_filename() for part in message.iter_attachments()])
