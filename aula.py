class Carro:
    #Atributo de classe
    #Acesso Não precisa de criação de uma instância
    rodas = 4
    #Construtor
    def __init__(self, marca, ano):
    #Atributo de instância
    #Acesso Precisa da criação de uma instância
        self.marca = marca
        self.ano = ano
    #Método de Instância (usa self)
    #Acesso Precisa da criação de uma Instancia
    def ligar(self):
        print(f"O carro {self.marca} ({self.ano}) esta ligado.")
    #Método de classe (usa cis)
    # Acesso - Não precisa da criação de una instância
    @classmethod
    def mudar_numero_rodas(cls, novas_rodas):
        cls.rodas - novas_rodas
    print(f"Agora todos os carros têm (cls.rodas) rodas.")
    # Método estático (não usa self nem cis)
    #Acesso Não precisa da criação de uma instância
    #Escopo Não recebe o self e nem cis então não tem acesso.
    #Caso queira acessar os da classe poderá, porém terá que passar explicitamente
    @staticmethod
    def calcular_idade(ano_fabricacao, ano_atual):
        return ano_atual-ano_fabricacao