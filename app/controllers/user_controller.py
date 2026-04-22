from flask import render_template, request, redirect, url_for, flash

from app.models.user import UserModel

class UserController:
    def __init__(self):
        self.model = UserModel()

    def index(self):
        return render_template('users/index.html')

    def register(self):
        login = request.form.get('login')
        password = request.form.get('password')
        
        success = self.model.regUser(login, password)
        
        if success:
            flash(f"Пользователь {login} успешно создан!")
            return redirect(url_for('index'))
        else:
            flash("Ошибка регистрации. Возможно, логин занят.")
            return redirect(url_for('index'))

    def login(self):
        login = request.form.get('login')
        password = request.form.get('password')
        
        user = self.model.authUser(login, password)
        
        if user:
            flash(f"Добро пожаловать, {user.login}!")
            return redirect(url_for('index'))
        else:
            flash("Неверный логин или пароль.")
            return redirect(url_for('index'))