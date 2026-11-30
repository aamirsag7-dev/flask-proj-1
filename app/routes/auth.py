from flask import Blueprint,render_template,request, redirect,url_for,flash,session
from werkzeug.security import generate_password_hash, check_password_hash
from app.models import User
from app import db

auth_bp=Blueprint('auth',__name__)



@auth_bp.route('/login',methods=['POST','GET'])
def login():
    if request.method=='POST':
        usern=request.form.get('username')
        passw=request.form.get('password')

        user=User.query.filter_by(username=usern).first()

        if user and check_password_hash(user.password,passw):
            session['user']=usern
            return redirect(url_for('tasks.view_tasks'))

        flash('Invalid Credentials','error')

    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    session.pop('user')
    flash('logged out','info')
    return redirect(url_for('auth.login'))


@auth_bp.route('/register',methods=['POST','GET'])
def register():
    if request.method=='POST':
        usern=request.form.get('username')
        passw=request.form.get('password')

        if not usern or not passw:
            flash('username and password are required','error')
            return redirect(url_for('auth.register'))

        if User.query.filter_by(username=usern).first():
            flash('username already taken','error')
            return redirect(url_for('auth.register'))

        new_user=User(username=usern,password=generate_password_hash(passw))
        db.session.add(new_user)
        db.session.commit()

        flash('Account created, please login','success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')
