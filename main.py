from flask import Flask, render_template
from flask_sqlalchemy import SQLalchemy
from datetime import*
import json
import math
from flask_login import LoginManager, login_user, login_required, logout_user, current_user, UserMixin

app = Flask(__name__)

#4

@app.route('/')
def home():
    return render_template('index.html', posts = "posts", param = "param", prev = "prev", next = "next")

@app.route('/post')
def post():
    return render_template('post.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/login')
def login():
    return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)