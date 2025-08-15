from loja_flask_crud.database import db

class Categoria(db.Model):
    __tablename__ = 'categorias'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    descricao = db.Column(db.String(200))
    status = db.Column(db.String(20), default='Ativo')

    produtos = db.relationship('Produto', backref='categoria', lazy=True)