# Loja CRUD - Flask + SQLite

## Entidades

### Categoria
- **id**: Identificador único da categoria (inteiro, chave primária)
- **nome**: Nome da categoria (texto)
- **descricao**: Descrição da categoria (texto)
- **status**: Status da categoria (texto, ex: Ativo/Inativo)

### Produto
- **id**: Identificador único do produto (inteiro, chave primária)
- **nome**: Nome do produto (texto)
- **preco**: Preço do produto (float)
- **estoque**: Quantidade em estoque (inteiro)
- **categoria_id**: Referência à categoria do produto (inteiro, chave estrangeira)

## Relacionamento

- **Um Produto pertence a uma Categoria**
- **Uma Categoria pode ter vários Produtos**
- O relacionamento é feito via `categoria_id` na tabela de produtos.

## Como executar o projeto

1. **Pré-requisitos:**  
   - Python 3 instalado  
   - Pip instalado

2. **Instale as dependências:**  
   Abra o terminal na pasta do projeto e execute:
   ```
   python -m pip install -r requirements.txt
   ```

3. **Execute o projeto:**  
   ```
   python app.py
   ```

4. **Acesse no navegador:**  
   [http://localhost:5000](http://localhost:5000)

5. **Funcionalidades:**  
   - Cadastro, edição, listagem e exclusão de categorias
   - Cadastro, edição, listagem e exclusão de produtos
   - Associação de produtos a categorias

---

**Observação:**  
Se encontrar problemas de importação, verifique se está executando o comando na mesma pasta onde está o arquivo