from flask import Flask, render_template, request
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

USERNAME = "admin"
PASSWORD = "admin123"

attempts = 0
locked = False


def send_email():
    sender = "omkarbachche8022@gmail.com"
    receiver = "omkarbachche8022@gmail.com"

    msg = EmailMessage()
    msg["Subject"] = "EC2 Login Alert - Account Locked"
    msg["From"] = sender
    msg["To"] = receiver

    msg.set_content("Account locked after 4 failed login attempts on EC2 Flask App.")

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10) as smtp:
            smtp.login(sender, "paar qvnw vaeq shps")
            smtp.send_message(msg)
        print("Email Sent ✅")
    except Exception as e:
        print("Email Failed ❌", e)


@app.route("/", methods=["GET", "POST"])
def login():
    global attempts, locked

    message = ""

    if request.method == "POST":

        if locked:
            return render_template("login.html", message="Account is LOCKED ❌")

        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            attempts = 0
            return render_template("login.html", message="LOGIN SUCCESSFUL ✅")

        else:
            attempts += 1

            if attempts >= 4:
                locked = True
                send_email()
                return render_template("login.html",
                                       message="ACCOUNT LOCKED + EMAIL SENT 📩")

            return render_template("login.html",
                                   message=f"Wrong Password! Attempt {attempts}/3")

    return render_template("login.html", message=message)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
