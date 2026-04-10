import os

restaurantes = [{'nome':'Praça', 'categoria':'Japonesa', 'ativo':False},
                {'nome':'Pizza Suprema', 'categoria':'Pizza', 'ativo':True},
                {'nome':'Cantina', 'categoria':'Italiana', 'ativo':False}]

def exibir_nome_do_programa():
      '''Essa função é responsável por exibir o nome do programa na tela inicial'''
      print('''
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
      ''')
#print('Sabor Express\n')

def exibir_opcoes():
      '''Essa função é responsável por exibir o as opções/menu da tela inicial'''
      print('1. Cadastrar restaurante')
      print('2. Listar restaurantes')
      print('3. Alterar status do restaurante')
      print('4. Sair\n')

def finalizar_app():
    '''Essa função é responsável por finalizar o programa'''
    exibir_subtitulo('Finalizando o app')

def voltar_ao_menu_principal():
     input('\nDigite uma tecla para voltar ao menu principal ')
     main()

def opcao_invalida():
     '''Essa função é exibe uma mensagem dizendo que a opção escolhida foi inválida e solicita ao usuário voltar ao menu anterior para escolher uma nova opção no menu da tela inicial'''
     print('Opção inválida!\n')
     voltar_ao_menu_principal()

def exibir_subtitulo(texto):
     '''Essa função é responsável por exibir o subtitulo da opção escolhida no menu da tela inicial do programa'''
     os.system('cls')
     linha = '*' * (len(texto))
     print(linha)
     print(texto)
     print(linha)
     print()

def cadastrar_novo_restaurante():
     '''Essa função é responsável por cadastrar um novo restaurante
     
     Inputs:
     - Nome do restaurante
     - Categoria

     Output:
     - Adiciona um novo restaurate a lista de resuatrantes

     '''
     exibir_subtitulo('Cadastro de novos restaurantes')
     nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
     categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')
     dados_do_restaurante = {'nome':nome_do_restaurante, 'categoria':categoria, 'ativo':False}
     restaurantes.append(dados_do_restaurante)
     print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n')
     voltar_ao_menu_principal()

def listar_restaurantes():
     '''Essa função é responsável por exibir todos os restaurantes cadastrados
     
     Output:
     - Exibe uma lista com todos os restaurantes, onde cada um contém um nome, uma catagoria e o seu status ativo/desativado
     
     '''
     exibir_subtitulo('Listando restaurantes')

     print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | Status')
     for restaurante in restaurantes:
          nome_restaurante = restaurante['nome']
          categoria_restaurante = restaurante['categoria']
          status_restaurante = 'ativo' if restaurante['ativo'] else 'desativado'
          print(f'- {nome_restaurante.ljust(20)} | {categoria_restaurante.ljust(20)} | {status_restaurante}')
     
     voltar_ao_menu_principal()

def alternar_status_do_restaurante():
     '''Essa função é responsável por alterar o status de um restaurante ativo/desativado
     
     Input:
     - Nome do restaurante
     
     Output:
     - Altera o status do restaurante ativo/desativado
     
     '''
     exibir_subtitulo('Alterando status do restaurante')
     nome_do_restaurante = input('Digite o nome do restaurante que deseja alterar o status: ')
     restaurante_encontrado = False
     for restaurante in restaurantes:
          if nome_do_restaurante == restaurante['nome']:
               restaurante_encontrado = True
               restaurante['ativo'] = not restaurante['ativo']
               mensagem =f'O restaurante {nome_do_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_do_restaurante} foi desativado com sucesso'
               print(mensagem)
                         
     if not restaurante_encontrado:
          print(f'O restaurante {nome_do_restaurante} não foi encontrado\n')

     voltar_ao_menu_principal()

def escolher_opcao():
      '''Essa função é responsável por classificar as opções do menu em 1, 2, 3, 4... possibilitando o cliente escolher uma das opções
      
      Input:
      - Opção selecionada
      
      Output:
      - Exibe menu da opção selecionada
      
      '''
      try:
            opcao_escolhida = int(input('Escolha uma opção: '))
            #print('Você escolheu a opção', opcao_escolhida)
            #print(f'Você escolheu a opção {opcao_escolhida}')

            if opcao_escolhida == 1:
                  cadastrar_novo_restaurante()
            elif opcao_escolhida == 2:
                  listar_restaurantes()
            elif opcao_escolhida == 3:
                  alternar_status_do_restaurante()
            elif opcao_escolhida == 4:
                  finalizar_app()
            else:
                  opcao_invalida()
            #match opcao_escolhida:
            #    case 1:
            #        print('Adicionar restaurante')
            #    case 2:
            #        print('Listar restaurantes')
            #    case 3:
            #        print('Ativar restaurante')
            #    case 4:
            #        print('Finalizar app')
            #    case _:
            #        print('Opção inválida!')
      except:
           opcao_invalida()

def main():
    '''Essa função é responsável por sempre retornar ao menu inicial do programa'''
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()
