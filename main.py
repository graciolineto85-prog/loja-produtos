from produto import Produto
from log import registrar_log

def main(): 
    produto1 = Produto("Teclado Mecânico", 350.0, estoque=10)
    produto2 = Produto("Mouse Gamer", 150.0, estoque=20)

    print("Lista de produtos:")
    print(produto1)
    print(produto2)

    print("\nVendendo 2 teclados...")
    if produto1.vender(2):
        print("Venda realizada com sucesso!")
        registrar_log("Venda de '2' teclados realizada com sucesso.")
    else:
        print("Estoque insuficiente.")
        registrar_log("Falha ao vender '2' teclados: estoque insuficiente.")
    
    produto1.aplicar_desconto(10)

if __name__ == "__main__":
    main()
