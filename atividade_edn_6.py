# =================================
# ATIVIDADE PRÁTICA 06 - EDN
# =================================

import random
import string
import requests 
import json     

def gerar_senha_aleatoria():
    """
    1 - Gera uma senha aleatória com letras, números e caracteres especiais.
    O usuário informa o tamanho da senha desejada.
    """
    print("\n=== 1 - Gerador de Senha Aleatória ===")
    try:
        tamanho = int(input("Digite a quantidade de caracteres da senha: "))
        if tamanho <= 0:
            print("O tamanho da senha deve ser um número positivo.")
            return
    
        caracteres = string.ascii_letters + string.digits + string.punctuation
        senha_lista = random.choices(caracteres, k=tamanho)
        senha_final = "".join(senha_lista)
        print(f"Senha gerada: {senha_final}")

    except ValueError:
        print("Erro: Por favor, digite um número válido.")
    except Exception as e:
        print(f"Erro: {e}")

def gerar_perfil_usuario():
    """
    2 - Gera um perfil de usuário aleatório usando a API 'Random User Generator'.
    Exibe nome, email e país do usuário.
    """
    print("\n=== 2 - Gerador de Perfil de Usuário Aleatório ===")
    try:
        url = "https://api.randomuser.me/"
        resposta = requests.get(url)

        if resposta.status_code == 200:
            dados = resposta.json()
            usuario = dados['results'][0]
            nome_completo = f"{usuario['name']['first']} {usuario['name']['last']}"
            email = usuario['email']
            pais = usuario['location']['country']
            print(f"Nome: {nome_completo}")
            print(f"Email: {email}")
            print(f"País: {pais}")
        else:
            print(f"Erro ao consultar a API. Código de status: {resposta.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Erro de conexão: {e}")
    except Exception as e:
        print(f"Erro: {e}")

def consultar_cep():
    """
    3 - Consulta informações de endereço a partir de um CEP usando a API ViaCEP.
    Exibe logradouro, bairro, cidade e estado.
    """
    print("\n=== 3 - Consulta de Endereço por CEP ===")
    try:
        cep = input("Digite o CEP para consulta (apenas números): ")
        url = f"https://viacep.com.br/ws/{cep}/json/"
        resposta = requests.get(url)

        if resposta.status_code == 200:
            dados = resposta.json()

            if 'erro' in dados:
                print("CEP não encontrado ou inválido.")
            else:
                print(f"Logradouro: {dados.get('logradouro', 'N/A')}")
                print(f"Bairro: {dados.get('bairro', 'N/A')}")
                print(f"Cidade: {dados.get('localidade', 'N/A')}")
                print(f"Estado: {dados.get('uf', 'N/A')}")
        else:
            print(f"Erro ao consultar a API. Código de status: {resposta.status_code}")
            
    except requests.exceptions.RequestException as e:
        print(f"Erro de conexão: {e}")
    except Exception as e:
        print(f"Erro: {e}")

def consultar_cotacao_moeda():
    """
    4 - Consulta a cotação de uma moeda em relação ao Real (BRL) usando a AwesomeAPI.
    Exibe valor atual, máximo, mínimo e data da última atualização.
    """
    print("\n=== 4 - Consulta de Cotação de Moeda ===")
    try:
        moeda = input("Digite o código da moeda (ex: USD, EUR, GBP): ").upper()
        url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"
        resposta = requests.get(url)
        
        if resposta.status_code == 200:
            dados = resposta.json()
            chave_moeda = f"{moeda}BRL"

            if chave_moeda in dados:
                cotacao_info = dados[chave_moeda]
                print(f"--- Cotação de {cotacao_info['name']} ---")
                print(f"Valor atual (venda): R$ {float(cotacao_info['bid']):.4f}")
                print(f"Máximo do dia: R$ {float(cotacao_info['high']):.4f}")
                print(f"Mínimo do dia: R$ {float(cotacao_info['low']):.4f}")
                print(f"Última atualização: {cotacao_info['create_date']}")
            else:
                print("Não foi possível encontrar a cotação para a moeda informada.")
        else:
            print("Moeda não encontrada ou erro na API.")

    except requests.exceptions.RequestException as e:
        print(f"Erro de conexão: {e}")
    except KeyError:
        print("Erro ao processar a resposta da API. Verifique o código da moeda.")
    except Exception as e:
        print(f"Erro: {e}")

def menu_principal():
    """Função principal que exibe o menu e gerencia a navegação."""
    while True:
        print("\n" + "="*45)
        print("Opções - Atividade Prática 06:")
        print("1 - Gerador de Senha Aleatória")
        print("2 - Gerador de Perfil de Usuário Aleatório")
        print("3 - Consulta de Endereço por CEP")
        print("4 - Consulta de Cotação de Moeda")
        print("5 - Sair")
        print("="*45)

        try:
            opcao = int(input("Escolha uma opção (1-5): "))

            if opcao == 1:
                gerar_senha_aleatoria()
            elif opcao == 2:
                gerar_perfil_usuario()
            elif opcao == 3:
                consultar_cep()
            elif opcao == 4:
                consultar_cotacao_moeda()
            elif opcao == 5:
                print("Encerrando o programa.")
                break
            else:
                print("Opção inválida!")
        except ValueError:
            print("Digite uma opção numérica válida.")

if __name__ == "__main__":
    menu_principal()