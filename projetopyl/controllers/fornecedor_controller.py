from flask import Blueprint, render_template, request, redirect
from models.base import db
from models.fornecedor import Fornecedor

fornecedor_blueprint = Blueprint('fornecedores', __name__)

@fornecedor_blueprint.route('/fornecedores', methods=['GET', 'POST'])
def listar_e_cadastrar_fornecedores():
    if request.method == 'POST':
        nome_empresa = request.form.get('nome_empresa')
        cnpj = request.form.get('cnpj')
        produto_fornecido = request.form.get('produto_fornecido')
        
        novo_fornecedor = Fornecedor(nome_empresa=nome_empresa, cnpj=cnpj, produto_fornecido=produto_fornecido)
        db.session.add(novo_fornecedor)
        db.session.commit()
        return redirect('/fornecedores')
        
    lista_fornecedores = Fornecedor.query.all()
    return render_template('fornecedores.html', fornecedores=lista_fornecedores)
