from flask import Blueprint, render_template, request, redirect, url_url_for, flash
from models.base import db
from models.cliente import Cliente

cliente_blueprint = Blueprint('clientes', __name__)

@cliente_blueprint.route('/clientes', methods=['GET', 'POST'])
def listar_e_cadastrar_clientes():
    if request.method == 'POST':
        nome = request.form.get('nome')
        telefone = request.form.get('telefone')
        pontos = request.form.get('pontos_fidelidade', 0)
        
        novo_cliente = Cliente(nome=nome, telefone=telefone, pontos_fidelidade=int(pontos))
        db.session.add(novo_cliente)
        db.session.commit()
        return redirect('/clientes')
        
    lista_clientes = Cliente.query.all()
    return render_template('clientes.html', clientes=lista_clientes)
