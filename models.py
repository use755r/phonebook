from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    middle_name = db.Column(db.String(100), default='')
    phone = db.Column(db.String(50), default='')
    company = db.Column(db.String(200), default='')
    occupation = db.Column(db.String(200), default='')
    notes = db.Column(db.Text, default='')

    def __repr__(self):
        return f"<Contact {self.first_name} {self.last_name}>"
