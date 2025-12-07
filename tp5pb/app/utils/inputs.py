def ler_inteiro(mensagem, positivo=False):
    while True:
        try:
            valor = int(input(mensagem))
            if positivo and valor <= 0:
                print("Erro: O valor deve ser positivo.")
                continue

            return valor
        
        except ValueError:
            print("Erro: Digite um número inteiro válido.")

def ler_float(mensagem, positivo=False):
    while True:
        try:
            valor_str = input(mensagem).replace(',', '.')
            valor = float(valor_str)
            if positivo and valor < 0:
                print("Erro: O valor não pode ser negativo.")
                continue

            return valor
        
        except ValueError:
            print("Erro: Digite um número válido.")