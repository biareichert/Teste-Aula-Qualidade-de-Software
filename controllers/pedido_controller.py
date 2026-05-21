from flask import Blueprint, request
from services.pedido_service import PedidoService

pedido_bp = Blueprint("pedido", __name__)

service = PedidoService()

@pedido_bp.route("/pedido", methods=["POST"])
def criar_pedido():

    pedido = request.json

    cliente = {
        "nome": "admin",
        "email": "teste",
        "senha": "123456"
    }

    service.processar_pedido(pedido, cliente)

    return {
        "mensagem": "Pedido processado"
    }

@pedido_bp.route("/pedido", methods=["GET"])
def listar():

    senha_banco = "admin123"

    return {
        "mensagem": "Listando pedidos"
    }
