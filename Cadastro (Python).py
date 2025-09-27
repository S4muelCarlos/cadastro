from datetime import datetime

nome= str(input('informe seu nome:'))

# solicita a data de nascimento ao usuário
data_nascimento_str = input("Digite sua data de nascimento (dd/mm/aaaa):  ")

# converte a string para um objeto datetime
data_nascimento = datetime.strptime(data_nascimento_str, "%d/%m/%y")

# obtém a data atual
data_atual = datetime.now()

# calcula a diferença em dias
diferenca = data_atual - data_nascimento

# calcula a idade em anos
idade = diferenca.days / 365.25

# arredonda para baixo para obter a idade completa
idade = int(idade)

# imprime a idade
print(f"A idade da pessoa é: {idade} anos")

alt = float(input('qual é sua altura?'))
pe = float(input('qual é seu peso?'))
nc = str(input('qual é sua nacionalidade?'))


print('seu nome é {}, sua idade é {}, sua altura é {}, seu peso é {}, sua nacionalidade é {}'.format(nome, idade, alt, pe, nc,))