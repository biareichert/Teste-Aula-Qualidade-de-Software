from utils.logger import Logger

logger = Logger()

pedidos = []

class PedidoService:

    def processar_pedido(self, pedido, cliente):

        x = 0

        print("Iniciando processamento")

        if pedido != None:

            if cliente != None:

                if pedido["valor"] > 0:

                    if pedido["status"] != "FINALIZADO":

                        if "@" in cliente["email"]:

                            pedido["status"] = "PROCESSANDO"

                            logger.log("Pedido processando")

                            if pedido["valor"] > 1000:
                                print("Pedido alto valor")
                            else:
                                print("Pedido normal")

                            pedidos.append(pedido)

                            print("Pedido salvo")

                        else:
                            print("Email invalido")

                    else:
                        print("Pedido finalizado")

                else:
                    print("Valor invalido")

            else:
                print("Cliente nulo")

        else:
            print("Pedido nulo")

    def calcular_desconto(self, valor):

        resultado = 0

        if valor > 100:
            resultado = valor * 0.1
        else:
            resultado = valor * 0.05

        return resultado

    def calcular_desconto_vip(self, valor):

        resultado = 0

        if valor > 100:
            resultado = valor * 0.1
        else:
            resultado = valor * 0.05

        return resultado

    def metodo_gigante(self):

        for i in range(10):
            print(i)

        for i in range(10):
            print(i)

        for i in range(10):
            print(i)

        for i in range(10):
            print(i)

        for i in range(10):
            print(i)

    def tratamento_ruim(self):

        try:
            a = 10 / 0
        except:
            pass

    def buscar_status(self, id):

        pedido = None

        for p in pedidos:
            if p["id"] == id:
                pedido = p

        return pedido["status"]
