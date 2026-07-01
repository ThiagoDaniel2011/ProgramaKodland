import random
import time
login = 'admin'
#Pergunte ao usuário sobre o login e compare-o com o seu login
user_login = input('Seu login: ')
if user_login == login:
    print('Bem-vindo, criador! O que você quer mudar?')
if user_login != login:
    print('Bem-vindo,', user_login +'!')
    while True:
        command = input('Qual comando você escolhe? Jogo de texto, quiz, sorteio ou dados? ')
        #Adicione uma condição para iniciar o comando e um resultado diferente se nenhum comando estiver disponível
        if command == 'text game':
            print('O jogo de texto foi lançado!')
            doors = int(input('Há 3 portas na sua frente, escreva o número da porta: '))
            if doors == 1:
                print('Você abriu 1 porta e há um grande dragão na sua frente')
                print('Ele te comeu')
            if doors == 2:
                print('Você abriu a porta 2 e encontrou muito dinheiro, legal!')
            if doors == 3:
                print('Você abriu a porta 3 e realizou seu sonho, você é um sortudo!')
            if doors == 4:
                print('Você abriu a porta 4 e explodiu!')
        
        elif command == 'quiz':
            point = 0
            #Escreva seu quiz!
            q1 = input('Qual é a palavra-chave usada para condições?')
            if q1 == 'if':
                print('Correto!')
                point += 1
                print('Seus pontos:', point)
            else:
                print('Errado, a resposta correta é - if')
            
            q2 = input('Qual é a palavra-chave usada para condições?')
            if q2 == 'if':
                print('Correto!')
                point += 1
                print('Seus pontos:', point)
            else:
                print('Errado, a resposta correta é - if')
                
            
            q3 = input('Qual é a palavra-chave usada para condições?')
            if q3 == 'if':
                print('Correto!')
                point += 1
                print('Seus pontos:', point)
            else:
                print('Errado, a resposta correta é - if')
            
            print('Parabéns, você passou no quiz!')
            print('Seus pontos:', point)
        elif command == 'sorteio':
            comp_number = random.randint(1, 10)
            user_number = int(input('Escolha um número de 1 a 10: '))
            time.sleep(2)
            print('Voce escolheu: ', user_number)
            time.sleep(2)
            print('Computador escolheu: ', comp_number)
            if user_number == comp_number:
                print('uau')
            else:
                print(':(')
        elif command == 'dados':
            dados = str(random.randint(1,6))
            print('Você gira o dado...')
            time.sleep(2)
            print('Você tirou', dados + '!')
        else:
            print('Não existe tal comando')