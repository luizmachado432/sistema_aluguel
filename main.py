

from models import Usuario, Imovel, Reserva, Avaliacao
import database
from datetime import datetime

# variável principal `dados` armazena todas as informações enquanto o programa
# está rodando. Ela é um DICIONÁRIO cujos valores são OUTROS DICIONÁRIOS.
dados = {
    "usuarios": {},
    "imoveis": {},
    "reservas": {},
    "avaliacoes": {}
}

# 
def carregar_sistema():
    #carrega os dados dos arquivos JSON para a memória.
    dados_carregados = database.carregar_dados()
    
    for u_dict in dados_carregados.get("usuarios", []):
        usuario = Usuario(u_dict['nome'], u_dict['email'], u_dict['senha'], u_dict['tipo'])
        usuario.id = u_dict['id']
        dados["usuarios"][usuario.id] = usuario

    for i_dict in dados_carregados.get("imoveis", []):
        imovel = Imovel(i_dict['locador_id'], 
        i_dict['titulo'], 
        i_dict['descricao'], 
        i_dict['endereco'], 
        i_dict['valor_diaria'])
        
        imovel.id = i_dict['id']
        dados["imoveis"][imovel.id] = imovel
    
    for r_dict in dados_carregados.get("reservas", []):
        reserva = Reserva(r_dict['locatario_id'], 
        r_dict['imovel_id'], 
        r_dict['data_inicio'], 
        r_dict['data_fim'])
        
        reserva.id = r_dict['id']
        reserva.status = r_dict['status']
        dados["reservas"][reserva.id] = reserva

    for a_dict in dados_carregados.get("avaliacoes", []):
        avaliacao = Avaliacao(a_dict['locatario_id'], a_dict['imovel_id'], a_dict['nota'], a_dict['comentario'])
        avaliacao.id = a_dict['id']
        dados["avaliacoes"][avaliacao.id] = avaliacao
    
    print("Sistema carregado")


def salvar_e_sair():
    #prepara os dados para serem salvos e encerra o programa.
    dados_para_salvar = {
        "usuarios": [u.to_dict() for u in dados["usuarios"].values()],
        "imoveis": [i.to_dict() for i in dados["imoveis"].values()],
        "reservas": [r.to_dict() for r in dados["reservas"].values()],
        "avaliacoes": [a.to_dict() for a in dados["avaliacoes"].values()],
    }
    database.salvar_dados(dados_para_salvar)
    print("Dados salvos")
    exit()

# funções Auxiliares 
def encontrar_usuario_por_email(email):
    for usuario in dados["usuarios"].values():
        if usuario.email == email:
            return usuario
    return None

def validar_sobreposicao_reserva(imovel_id, nova_data_inicio, nova_data_fim):
    for reserva in dados["reservas"].values():
        if reserva.imovel_id == imovel_id and reserva.status == "aprovada":
            if max(reserva.data_inicio, nova_data_inicio) < min(reserva.data_fim, nova_data_fim):
                return False
    return True

#  funções do Menu Principal 
def cadastrar_usuario():
    print("\n--- Cadastro de Novo Usuário ---")
    nome = input("Nome completo: ")
    email = input("E-mail: ")
    senha = input("Senha: ")
    
    if encontrar_usuario_por_email(email):
        print("Erro: Este e-mail já sendo usado.")
        return

    while True:
        tipo = input("Você é um 'locador' ou 'locatario'? ").lower()
        if tipo in ["locador", "locatario"]:
            break
        print("opçao invalida. Digite 'locador' ou 'locatario'.")

    try:
        novo_usuario = Usuario(nome, email, senha, tipo)
        dados["usuarios"][novo_usuario.id] = novo_usuario
        print(f"Usuario {nome} cadastrado com sucesso como {tipo}")
    except ValueError as e:
        print(f"Erro no cadastro: {e}")

def login():
    print("\n--- Login ---")
    email = input("E-mail: ")
    senha = input("Senha: ")

    usuario = encontrar_usuario_por_email(email)

    if usuario and usuario.senha == senha:
        print(f"logado {usuario.nome}")
        if usuario.tipo == 'locador':
            menu_locador(usuario)
        else:
            menu_locatario(usuario)
    else:
        print("E-mail ou senha invalidos")


# --- Menus Específicos por Tipo de Usuário ---

def menu_locador(usuario):
    while True:
        print("\n--- Menu do Locador ---")
        print("1. Cadastrar Imovel")
        print("2. Meus imoveis")
        print("3. Gerenciar Solicitaçoes de Reserva")
        print("4. Ver Avaliações dos Meus imoveis") 
        print("5. Voltar ao Menu Principal")          
        opcao = input("Escolha uma opçao: ")

        if opcao == '1':
            cadastrar_imovel(usuario)
        elif opcao == '2':
            listar_meus_imoveis(usuario)
        elif opcao == '3':
            gerenciar_reservas(usuario)
        elif opcao == '4':                          
            ver_avaliacoes_imoveis(usuario)
        elif opcao == '5':                          
            break
        else:
            print("opçao invalida.")

def menu_locatario(usuario):
    while True:
        print("\n--- Menu do Locatário ---")
        print("1. Buscar imoveis")
        print("2. Minhas Reservas")
        print("3. Finalizar Estadia")
        print("4. Avaliar Estadia Concluída")
        print("5. Voltar ao Menu Principal")
        opcao = input("Escolha uma opçao: ")
        
        if opcao == '1':
            buscar_imoveis(usuario)
        elif opcao == '2':
            listar_minhas_reservas(usuario)
        elif opcao == '3':
            finalizar_estadia(usuario)
        elif opcao == '4':
            avaliar_estadia(usuario)
        elif opcao == '5':
            break
        else:
            print("opçao invalida")

# --- Funcionalidades do Locador ---

def cadastrar_imovel(locador):
    print("\n--- Cadastro de Imóvel ---")
    titulo = input("Título do anúncio: ")
    descricao = input("Descrição do imóvel: ")
    cidade = input("Cidade: ")
    bairro = input("Bairro: ")
    valor_diaria = float(input("Valor da diária (R$): "))
    
    endereco = {"cidade": cidade, "bairro": bairro}
    novo_imovel = Imovel(locador.id, titulo, descricao, endereco, valor_diaria)
    dados["imoveis"][novo_imovel.id] = novo_imovel
    print(f"Imóvel '{titulo}' cadastrado")

def listar_meus_imoveis(locador):
    print("\n--- Meus imoveis Cadastrados ---")
    meus_imoveis = [imovel for imovel in dados["imoveis"].values() if imovel.locador_id == locador.id]
    if not meus_imoveis:
        print("Você ainda nao cadastrou nenhum imóvel.")
        return
    
    for i, imovel in enumerate(meus_imoveis):
        print(f"{i+1}. {imovel.titulo} - {imovel.endereco['cidade']} (R$ {imovel.valor_diaria}/dia)")

def gerenciar_reservas(locador):
    print("\n--- Solicitações de Reserva para Seus imoveis ---")
    meus_imoveis_ids = [imovel.id for imovel in dados["imoveis"].values() if imovel.locador_id == locador.id]
    reservas_pendentes = [r for r in dados["reservas"].values() if r.imovel_id in meus_imoveis_ids and r.status == 'pendente']
    
    if not reservas_pendentes:
        print("Nenhuma solicitação de reserva")
        return

    for i, reserva in enumerate(reservas_pendentes):
        imovel = dados["imoveis"][reserva.imovel_id]
        locatario = dados["usuarios"][reserva.locatario_id]
        print(f"{i+1}. Imóvel: {imovel.titulo} | Solicitante: {locatario.nome} | Período: {reserva.data_inicio.strftime('%d/%m/%Y')} a {reserva.data_fim.strftime('%d/%m/%Y')}")
    
    try:
        escolha = int(input("Escolha o número da reserva para gerenciar (ou 0 para sair): "))
        if escolha == 0:
            return
        reserva_selecionada = reservas_pendentes[escolha - 1]
        
        print("\n1. Aprovar Reserva")
        print("2. Recusar Reserva")
        acao = input("Escolha uma ação: ")
        
        if acao == '1':
            reserva_selecionada.status = 'aprovada'
            print("Reserva aprovada")
        elif acao == '2':
            reserva_selecionada.status = 'recusada'
            print("Reserva recusada")
        else:
            print("Ação invalida")
    except (ValueError, IndexError):
        print("Seleção invalida")


def ver_avaliacoes_imoveis(locador):
    print("\n--- Avaliações Recebidas ---")
    
    # pegamos os dss de todos os imoveis que pertencem ao locador 
    meus_imoveis_ids = {
        imovel.id for imovel in dados["imoveis"].values() 
        if imovel.locador_id == locador.id
    }
    
    #  o selocador nao tem imoveis
    if not meus_imoveis_ids:
        print("Você nao tem imoveis cadastrados para receber avaliações.")
        return

    # se tiver pegamos as avaliaçoes
    avaliacoes_recebidas = [
        a for a in dados["avaliacoes"].values() 
        if a.imovel_id in meus_imoveis_ids
    ]
    
    if not avaliacoes_recebidas:
        print("Nenhuma avaliaçao foi recebida em seus imoveis ainda.")
        return
        
    # exibiçao das avaliaçoes
    for avaliacao in avaliacoes_recebidas:
        imovel = dados["imoveis"][avaliacao.imovel_id]
        locatario = dados["usuarios"][avaliacao.locatario_id]
        
        # estrelas pra a nota
        estrelas = '★' * avaliacao.nota + '☆' * (5 - avaliacao.nota)
        
        print("---------------")
        print(f"Imovel: {imovel.titulo}")
        print(f"Avaliador: {locatario.nome}")
        print(f"Nota: {estrelas} ({avaliacao.nota}/5)")
        print(f"comentario: {avaliacao.comentario}")
    print("---------------")


#  funcionalidades do Locatario

def buscar_imoveis(locatario):
    print("\n--- Buscar Imoveis Disponiveis ---")
    cidade = input("Digite a cidade (ou deixe em branco para todas): ").lower()
    preco_max = input("Digite o valor da diária (ou deixe em branco): ")
    data_inicio_str = input("Data de entrada (DD/MM/AAAA): ")
    data_fim_str = input("Data de saída (DD/MM/AAAA): ")

    try:
        data_inicio = datetime.strptime(data_inicio_str, '%d/%m/%Y')
        data_fim = datetime.strptime(data_fim_str, '%d/%m/%Y')
    except ValueError:
        print("Formato de data inválido, use DD/MM/AAAA.")
        return

    resultados = []
    for imovel in dados["imoveis"].values():
        if cidade and cidade not in imovel.endereco['cidade'].lower():
            continue
        if preco_max and imovel.valor_diaria > float(preco_max):
            continue
        if not validar_sobreposicao_reserva(imovel.id, data_inicio, data_fim):
            continue
        resultados.append(imovel)
        
    if not resultados:
        print("Nenhum imóvel encontrado ")
        return
        
    print("\n--- imoveis Encontrados ---")
    for i, imovel in enumerate(resultados):
        print(f"{i+1}. {imovel.titulo} - {imovel.endereco['cidade']} (R$ {imovel.valor_diaria}/dia)")
        
    try:
        escolha = int(input("\nEscolha o número do imóvel para fazer uma reserva (ou 0 para voltar): "))
        if escolha > 0 and escolha <= len(resultados):
            imovel_escolhido = resultados[escolha - 1]
            fazer_reserva(locatario, imovel_escolhido, data_inicio_str, data_fim_str)
    except (ValueError, IndexError):
        print("Seleção invalida.")

def fazer_reserva(locatario, imovel, data_inicio, data_fim):
    try:
        nova_reserva = Reserva(locatario.id, imovel.id, data_inicio, data_fim)
        dados["reservas"][nova_reserva.id] = nova_reserva
        print(f"Solicitação de reserva para '{imovel.titulo}' enviada Aguarde o locador .")
    except ValueError as e:
        print(f"Erro ao criar reserva: {e}")

def listar_minhas_reservas(locatario):
    print("\n--- Minhas Reservas ---")
    minhas_reservas = [r for r in dados["reservas"].values() if r.locatario_id == locatario.id]
    
    if not minhas_reservas:
        print("Você nao possui nenhuma reserva")
        return
        
    for reserva in minhas_reservas:
        imovel = dados["imoveis"][reserva.imovel_id]
        data_inicio_str = reserva.data_inicio.strftime('%d/%m/%Y')
        data_fim_str = reserva.data_fim.strftime('%d/%m/%Y')
        print(f"- Imovel: {imovel.titulo} | Período: {data_inicio_str} a {data_fim_str} | Status: {reserva.status}")

def finalizar_estadia(locatario):
    print("\n--- Finalizar uma Estadia ---")
    hoje = datetime.now()
    
    reservas_finalizaveis = [
        r for r in dados["reservas"].values() 
        if r.locatario_id == locatario.id 
        and r.status == 'aprovada' 
        and hoje > r.data_fim
    ]

    if not reservas_finalizaveis:
        print("Você nao tem estadias aprovadas")
        return

    print("Selecione a estadia que deseja marcar como finalizada:")
    for i, reserva in enumerate(reservas_finalizaveis):
        imovel = dados["imoveis"][reserva.imovel_id]
        print(f"{i+1}. {imovel.titulo} (estadia terminou em {reserva.data_fim.strftime('%d/%m/%Y')})")
    
    try:
        escolha = int(input("Escolha uma opçao (ou 0 para voltar): "))
        if escolha == 0: return
        
        reserva_selecionada = reservas_finalizaveis[escolha - 1]
        reserva_selecionada.status = 'concluida'
        print("Estadia finalizada com sucesso")
    except (ValueError, IndexError):
        print("Seleçao invalida")

def avaliar_estadia(locatario):
    print("\n--- Avaliar uma Estadia Concluida ---")
    
    reservas_para_avaliar = [
        r for r in dados["reservas"].values() 
        if r.locatario_id == locatario.id and r.status == 'concluida'
    ]
    
    if not reservas_para_avaliar:
        print("Você nao tem estadias concluidas para avaliar")
        return
        
    print("Selecione a estadia que deseja avaliar:")
    for i, reserva in enumerate(reservas_para_avaliar):
        imovel = dados["imoveis"][reserva.imovel_id]
        print(f"{i+1}. {imovel.titulo} (estadia em {reserva.data_fim.strftime('%d/%m/%Y')})")
        
    try:
        escolha = int(input("Escolha o número da estadia (ou 0 para voltar): "))
        if escolha == 0: return

        reserva_para_avaliar = reservas_para_avaliar[escolha - 1]
        
        nota = int(input("Dê uma nota de 1 a 5: "))
        comentario = input("Deixe seu comentario: ")
        
        nova_avaliacao = Avaliacao(locatario.id, reserva_para_avaliar.imovel_id, nota, comentario)
        dados["avaliacoes"][nova_avaliacao.id] = nova_avaliacao
        
        reserva_para_avaliar.status = 'avaliada'
        
        print("avaliaçao registrada")
        
    except ValueError:
        print("Erro: A nota deve ser um número inteiro")
    except IndexError:
        print("Seleção invalida")


#  loop Principal 
if __name__ == "__main__":
    carregar_sistema()
    
    while True:
        print("\n===== Sistema de Aluguel de Temporada =====")
        print("1. Cadastrar Usuário")
        print("2. Fazer Login")
        print("3. Sair")
        opcao = input("Escolha uma opçao: ")

        if opcao == '1':
            cadastrar_usuario()
        elif opcao == '2':
            login()
        elif opcao == '3':
            salvar_e_sair()
        else:
            print("Opçao invalida")

