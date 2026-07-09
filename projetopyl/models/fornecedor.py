from models.base import db, BaseModel

class Fornecedor(BaseModel):
    """Modelo para a tabela de fornecedores."""
    __tablename__ = 'tabela_fornecedor'
    
    nome_empresa = db.Column(db.String(100), nullable=False)
    cnpj = db.Column(db.String(18), nullable=False, unique=True)
    produto_fornecido = db.Column(db.String(100), nullable=False)
