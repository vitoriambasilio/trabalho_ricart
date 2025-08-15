from loja_flask_crud.models.categoria import Categoria
from loja_flask_crud.database import db

class CategoriaRepository:
    @staticmethod
    def get_all():
        return Categoria.query.all()

    @staticmethod
    def get_by_id(id):
        return Categoria.query.get(id)

    @staticmethod
    def add(categoria):
        db.session.add(categoria)
        db.session.commit()

    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def delete(categoria):
        db.session.delete(categoria)
        db.session.commit()