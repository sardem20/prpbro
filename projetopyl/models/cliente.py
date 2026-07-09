from models.base import db, BaseModel

class Cliente(BaseModel):
    """Modelo para a tabela de clientes."""
    __tablename__ = 'tabela_cliente'
    
    nome = db.Column(db.String(100), nullable=False)
    telefone = db.Column(db.String(20), nullable=False)
    pontos_fidelidade = db.Column(db.Integer, default=0, nullable=False)
