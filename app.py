from datetime import datetime
from flask import Flask, render_template, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail, Message

app = Flask(__name__)

app.config["SECRET_KEY"] = "myapplication123"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_SSL'] = True
# input your email and email host password here
app.config['MAIL_USERNAME'] = 'xxxxxxxxxxxx'
app.config['MAIL_PASSWORD'] = 'xxxxxxxxxx'

db = SQLAlchemy(app)
mail = Mail(app)

class Form(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(80))
    last_name = db.Column(db.String(80))
    email = db.Column(db.String(80))
    date = db.Column(db.Date)
    occupation = db.Column(db.String(80))

@app.route('/', methods=['GET', 'POST'])
def index():

    if request.method == 'POST':
        first_name = request.form['first name']
        last_name = request.form['last name']
        email = request.form['email']
        date = request.form['date']
        date_obj = datetime.strptime(date, '%Y-%m-%d')
        occupation = request.form['occupation']

        form = Form(first_name=first_name, last_name=last_name,
                    email=email, date=date_obj, occupation=occupation)
        db.session.add(form)
        db.session.commit()

        message_body = (f"Thank you for your message {first_name},\n"
                        f"Here is your data: {first_name}\n{last_name}\n{date}\n{occupation}\n"
                        f"Thank You muwahh")
        message = Message(subject='Thank you for your message',
                          sender=app.config['MAIL_USERNAME'],
                          recipients=[email],
                          body=message_body)
        mail.send(message)

        flash(f"{first_name}, your Form was submitted successfully!", "success")

    return render_template('index.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        app.run(debug=True, port=5001)
