from flask import Flask, render_template
from config import Config
from database import db
from routes.categoria_routes import bp_categoria
from routes.produto_routes import bp_produto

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