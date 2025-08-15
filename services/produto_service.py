from loja_flask_crud.repositories.produto_repository import ProdutoRepository
from loja_flask_crud.models.produto import Produto

class ProdutoService:
    @staticmethod
    def listar():
        return ProdutoRepository.get_all()

    @staticmethod
    def buscar(id):
        return ProdutoRepository.get_by_id(id)

    @staticmethod
    def criar(nome, preco, estoque, categoria_id):
        produto = Produto(nome=nome, preco=preco, estoque=estoque, categoria_id=categoria_id)
        ProdutoRepository.add(produto)

    @staticmethod
    def atualizar(id, nome, preco, estoque, categoria_id):
        produto = ProdutoRepository.get_by_id(id)
        if produto:
            produto.nome = nome
            produto.preco = preco
            produto.estoque = estoque
            produto.categoria_id = categoria_id
            ProdutoRepository.update()

    @staticmethod
    def deletar(id):
        produto = ProdutoRepository.get_by_id(id)
        if produto:
            ProdutoRepository.delete(produto)