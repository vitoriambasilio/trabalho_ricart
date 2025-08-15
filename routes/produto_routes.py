from flask import Blueprint, render_template, request, redirect, url_for
from loja_flask_crud.services.produto_service import ProdutoService
from loja_flask_crud.services.categoria_service import CategoriaService

bp_produto = Blueprint('produto', __name__, url_prefix='/produtos')

@bp_produto.route('/')
def listar():
    produtos = ProdutoService.listar()
    return render_template('produto/listar.html', produtos=produtos)

@bp_produto.route('/criar', methods=['GET', 'POST'])
def criar():
    categorias = CategoriaService.listar()
    if request.method == 'POST':
        nome = request.form['nome']
        preco = float(request.form['preco'])
        estoque = int(request.form['estoque'])
        categoria_id = int(request.form['categoria_id'])
        ProdutoService.criar(nome, preco, estoque, categoria_id)
        return redirect(url_for('produto.listar'))
    return render_template('produto/criar.html', categorias=categorias)

@bp_produto.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    produto = ProdutoService.buscar(id)
    categorias = CategoriaService.listar()
    if request.method == 'POST':
        nome = request.form['nome']
        preco = float(request.form['preco'])
        estoque = int(request.form['estoque'])
        categoria_id = int(request.form['categoria_id'])
        ProdutoService.atualizar(id, nome, preco, estoque, categoria_id)
        return redirect(url_for('produto.listar'))
    return render_template('produto/editar.html', produto=produto, categorias=categorias)

@bp_produto.route('/deletar/<int:id>', methods=['GET', 'POST'])
def deletar(id):
    produto = ProdutoService.buscar(id)
    if request.method == 'POST':
        ProdutoService.deletar(id)
        return redirect(url_for('produto.listar'))
    return render_template('produto/deletar.html', produto=produto)