from flask import Flask
from app.controllers.user_controller import UserController

def create_app():
    app = Flask(__name__, template_folder='views/templates')
    app.secret_key = 'super-secret-key-for-flash' 

    controller = UserController()

    @app.route('/', methods=['GET'])
    def index():
        return controller.index()

    @app.route('/register', methods=['POST'])
    def register():
        return controller.register()

    @app.route('/login', methods=['POST'])
    def login():
        return controller.login()

    return app