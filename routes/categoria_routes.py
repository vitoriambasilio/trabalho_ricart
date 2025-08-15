from flask import Blueprint, render_template, request, redirect, url_for
from loja_flask_crud.services.categoria_service import CategoriaService

bp_categoria = Blueprint('categoria', __name__, url_prefix='/categorias')

@bp_categoria.route('/')
def listar():
    categorias = CategoriaService.listar()
    return render_template('categoria/listar.html', categorias=categorias)

@bp_categoria.route('/criar', methods=['GET', 'POST'])
def criar():
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        status = request.form['status']
        CategoriaService.criar(nome, descricao, status)
        return redirect(url_for('categoria.listar'))
    return render_template('categoria/criar.html')

@bp_categoria.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    categoria = CategoriaService.buscar(id)
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        status = request.form['status']
        CategoriaService.atualizar(id, nome, descricao, status)
        return redirect(url_for('categoria.listar'))
    return render_template('categoria/editar.html', categoria=categoria)

@bp_categoria.route('/deletar/<int:id>', methods=['GET', 'POST'])
def deletar(id):
    categoria = CategoriaService.buscar(id)
    if request.method == 'POST':
        CategoriaService.deletar(id)
        return redirect(url_for('categoria.listar'))
    return render_template('categoria/deletar.html', categoria=categoria)