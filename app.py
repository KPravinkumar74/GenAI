from flask import Flask, render_template, request
from controller.config import config
from controller.database import db 
from controller.model import User, Role, UserRole

app = Flask(__name__)
app.config.from_object(config)
db.init_app(app)

with app.app_context():
    db.create_all()

    if Role.query.count() == 0:
        user = Role(name='User')
        admin = Role(name='Admin')
        teacher = Role(name='Teacher')
        db.session.add_all([user, admin, teacher])  
        db.session.commit()

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)