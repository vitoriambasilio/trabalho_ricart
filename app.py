from flask import Flask, render_template
from loja_flask_crud.config import Config
from loja_flask_crud.database import db
from loja_flask_crud.routes.categoria_routes import bp_categoria
from loja_flask_crud.routes.produto_routes import bp_produto

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    app.register_blueprint(bp_categoria)
    app.register_blueprint(bp_produto)

    @app.route('/')
    def index():
        return render_template('base.html')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)