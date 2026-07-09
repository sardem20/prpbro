from flask import Flask, render_template
from models.base import db
from controllers.cliente_controller import cliente_blueprint
from controllers.fornecedor_controller import fornecedor_blueprint
import os

def create_app():
    """Fábrica de Aplicativos (Application Factory)"""
    app = Flask(__name__)
    
   
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(BASE_DIR, 'lanchonete.db')}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'chave_secreta_lanchonete_dry'

   
    db.init_app(app)

 
    app.register_blueprint(cliente_blueprint)
    app.register_blueprint(fornecedor_blueprint)

 
    @app.route('/')
    def index():
        return render_template('index.html')


    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
