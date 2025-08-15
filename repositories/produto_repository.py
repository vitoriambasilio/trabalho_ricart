from models.produto import Produto
from database import db

class ProdutoRepository:
    @staticmethod
    def get_all():
        return Produto.query.all()

    @staticmethod
    def get_by_id(id):
        return Produto.query.get(id)

    @staticmethod
    def add(produto):
        db.session.add(produto)
        db.session.commit()

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def delete(produto):
        db.session.delete(produto)
        db.session.commit()