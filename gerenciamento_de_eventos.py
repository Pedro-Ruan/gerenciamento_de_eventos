print("Bem vindo ao Sistema de Gerenciamento de Eventos")

eventos = {
    "feira cultural": {"data": "15/07/2025", "descricao": "Exposição de experimentos dos alunos", "nro_participantes": 80}
}

inscricoes = {}


while True: 

        #Menu do sistema
        print("\n=== GERENCIAMENTO DE EVENTOS ===")
        print("Funcionalidades do sistema: \n")

        print("1 - Cadastrar Evento")  
        print("2 - Atualizar Evento")
        print("3 - Visualizar Eventos")
        print("4 - Inscrever Aluno")
        print("5 - Visualizar Inscritos")
        print("6 - Excluir Evento")
        print("7 - Sair do Sistema")
        resposta = input("\nDigite o número de ação desejada: ")
        
        #Primeira Função - Cadastrar Evento
        if resposta == '1':
            print("\nEventos cadastrados: \n")

            if not eventos:
               print("\nNenhum evento cadastrado no momento.")
            else:
               for evento, info in eventos.items():
                print(f"Evento: {evento.title()} | Data: {info['data']} | Descrição: {info['descricao']} | Vagas: {info['nro_participantes']}")
        
            adicionar_evento = input("\nDigite o nome do evento para adicionar: ").strip().lower()
            if adicionar_evento in eventos:
                 print(f"\n{adicionar_evento.title()} já cadastrado.")
            else:
                 data_evento = input("\nDigite a data do evento: ")
                 descricao_evento = input("Adicione uma descrição para o evento: ")
                 qtd_participantes = int(input("Vagas disponíveis de participantes: "))

                 eventos[adicionar_evento] = {"data": data_evento, "descricao": descricao_evento, "nro_participantes": qtd_participantes }
                 print(f"\n{adicionar_evento.title()} cadastrado com sucesso!\n")

        #Segunda Função - Atualizar Evento
        elif resposta == '2':
             print("\nEventos Cadastrados:")

             for evento, info in eventos.items():
                print(f"\nEvento: {evento.title()} | Data: {info['data']} | Descrição: {info['descricao']} | Vagas: {info['nro_participantes']}\n")

             nome_atual = input("\nDigite o nome do evento que deseja atualizar: ").strip().lower()
                
             if nome_atual in eventos:
                     evento_info = eventos[nome_atual]
                     print(f"\nEvento atual: {nome_atual.title()}")
                     print(f"Data: {eventos[nome_atual]['data']}")
                     print(f"Descrição: {eventos[nome_atual]['descricao']}")
                     print(f"Participantes: {eventos[nome_atual]['nro_participantes']}")

                     novo_nome = input("\nDigite o novo nome do evento (Ou pressione ENTER para manter o mesmo): ").strip().lower()
                     if novo_nome == "":
                          novo_nome = nome_atual

                     if novo_nome != nome_atual and novo_nome in eventos:
                          print(f"\nJá existe um evento cadastrado com o nome {novo_nome.title()}. Atualização cancelada.")
                     else:
                          nova_data = input("Digite a data do evento: ")
                          nova_descricao = input("Atualize a descrição do evento: ")
                          qtd_participantes_nova = int(input("Vagas disponíveis de participantes: "))

                          if novo_nome != nome_atual:
                               eventos[novo_nome] = eventos.pop(nome_atual)

                          eventos[novo_nome]['data'] = nova_data
                          eventos[novo_nome]['descricao'] = nova_descricao
                          eventos[novo_nome]['nro_participantes'] = qtd_participantes_nova

                          print(f"\nEvento {nome_atual.title()} atualizado para {novo_nome.title()}")
             else:
                     print(f"\nEvento {nome_atual.title()} não cadastrado.\n")

        #Terceira Função - Visualizar Eventos
        elif resposta == '3':
             print("\nEventos Cadastrados:")
             if not eventos:
               print("\nNenhum evento cadastrado no momento.")
               continue

             for evento, info in eventos.items():
                print(f"\nEvento: {evento.title()} | Data: {info['data']} | Descrição: {info['descricao']} | Vagas: {info['nro_participantes']}\n")

        #Quarta Função - Inscrever Aluno
        elif resposta == '4':
             if not eventos:
               print("\nNenhum evento cadastrado no momento.")
               continue
             
             print("\n=== Eventos disponíveis para inscrição ===\n")
             for evento, info in eventos.items():
                  print(f"Evento: {evento.title()} | Data: {info['data']} | Descrição: {info['descricao']} | Vagas: {info['nro_participantes']}")

             nome_aluno = input("\nDigite seu nome completo para inscrição: ").strip().lower()
             
             if nome_aluno == "":
                  print("\nNome inválido. Tente novamente.")
                  continue
             evento_escolhido = input("\nDigite o nome do evento que deseja se inscrever: ").strip().lower()

             if evento_escolhido not in eventos:
                  print("\nEste evento não está cadastrado.")
                  continue
             else:
               if evento_escolhido in eventos:
                evento = eventos[evento_escolhido]

                if int(evento['nro_participantes']) > 0:
                     if evento_escolhido not in inscricoes: 
                          inscricoes[evento_escolhido] = []

                     if nome_aluno in inscricoes[evento_escolhido]:
                          print(f"\n{nome_aluno.title()} já cadastrado no evento: {evento_escolhido.title()}")
                     else:
                          inscricoes[evento_escolhido].append(nome_aluno)
                          eventos[evento_escolhido]['nro_participantes'] = str(int(eventos[evento_escolhido]['nro_participantes']) - 1)
                          print(f"\n{nome_aluno.title()} foi inscrito com sucesso no evento: {evento_escolhido.title()}")
                else:
                    print("\nNão há mais vagas disponíveis para esse evento.")

        #Quinta Função - Visualizar Inscritos
        elif resposta == '5':
               if not inscricoes:
                    print("\nAinda não há alunos inscritos em nenhum evento.")
               else:
                    print("\n=== Lista de Inscritos por Evento ===")
                    for evento, lista_alunos in inscricoes.items():
                         print(f"\nEvento: {evento.title()}")
                         if lista_alunos:
                              for aluno in lista_alunos:
                                   print(f"- {aluno.title()}")
                         else:
                              print("Nenhum aluno inscrito ainda.")

        #Sexta Função - Excluir Evento
        elif resposta == '6':
             for evento, info in eventos.items():
                print(f"\nEvento: {evento.title()} | Data: {info['data']} | Descrição: {info['descricao']} | Vagas: {info['nro_participantes']}\n")

             deletar_evento = input("\nDigite o evento que deseja deletar: ").strip().lower()

             if deletar_evento in eventos:
                 confirmacao = input(f"\nDeseja realmente deletar {deletar_evento.title()}? [s/n]: ").strip().lower()

                 if confirmacao == 's':
                      eventos.pop(deletar_evento)
                      if deletar_evento in inscricoes:
                           del inscricoes[deletar_evento]
                      print(f"\n{deletar_evento.title()} deletado com sucesso!")
                 else:
                      print("\nAção cancelada.")
             else:
                     print(f"\nEvento {deletar_evento.title()} não cadastrado.\n")

        #Sétima Função - Sair do Sistema  
        elif resposta == '7':
             print("Encerrando o sistema...")
             break
              
        else:
          print("\nOpção inválida. Tente novamente.")


