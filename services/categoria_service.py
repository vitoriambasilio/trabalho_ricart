from loja_flask_crud.repositories.categoria_repository import CategoriaRepository
from loja_flask_crud.models.categoria import Categoria

class CategoriaService:
    @staticmethod
    def listar():
        return CategoriaRepository.get_all()

    @staticmethod
    def buscar(id):
        return CategoriaRepository.get_by_id(id)

    @staticmethod
    def criar(nome, descricao, status):
        categoria = Categoria(nome=nome, descricao=descricao, status=status)
        CategoriaRepository.add(categoria)

    @staticmethod
    def atualizar(id, nome, descricao, status):
        categoria = CategoriaRepository.get_by_id(id)
        if categoria:
            categoria.nome = nome
            categoria.descricao = descricao
            categoria.status = status
            CategoriaRepository.update()

    @staticmethod
    def deletar(id):
        categoria = CategoriaRepository.get_by_id(id)
        if categoria:
            CategoriaRepository.delete(categoria)