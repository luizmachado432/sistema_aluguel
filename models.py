
import uuid
from datetime import datetime

class Usuario:
    #Classe base para os usuários do sistema.
    def __init__(self, nome, email, senha, tipo):
        if nome.lower() in senha.lower():
            raise ValueError("A senha não pode ser  seu nome.")
        self.id = str(uuid.uuid4())
        self.nome = nome
        self.email = email
        self.senha = senha
        self.tipo = tipo

    def to_dict(self):
        #Converte o objeto para um dicionário para salvar em JSON.
        return {"id": self.id, "nome": self.nome, "email": self.email, "senha": self.senha, "tipo": self.tipo}

class Imovel:
    #classe que representa um imóvel no sistema.
    def __init__(self, locador_id, titulo, descricao, endereco, valor_diaria):
        self.id = str(uuid.uuid4())
        self.locador_id = locador_id
        self.titulo = titulo
        self.descricao = descricao
        self.endereco = endereco
        self.valor_diaria = float(valor_diaria)
        

    def to_dict(self):
        #converte o objeto para um dicionário.
        return {"id": self.id, 
                "locador_id": self.locador_id, 
                "titulo": self.titulo, 
                "descricao": self.descricao, 
                "endereco": self.endereco, 
                "valor_diaria": self.valor_diaria, 
                }

class Reserva:
    #Classe que representa uma reserva de um imóvel.
    def __init__(self, locatario_id, imovel_id, data_inicio_str, data_fim_str):
        try:
            self.data_inicio = datetime.strptime(data_inicio_str, '%d/%m/%Y')
            self.data_fim = datetime.strptime(data_fim_str, '%d/%m/%Y')
        except ValueError:
            raise ValueError("Formato de data invalido. Use DD/MM/AAAA.")
        if self.data_inicio >= self.data_fim:
            raise ValueError("A data de inicio deve ser antes à data de fim.")
        self.id = str(uuid.uuid4())
        self.locatario_id = locatario_id
        self.imovel_id = imovel_id
        self.status = "pendente"

    def to_dict(self):
        #Converte o objeto para um dicionário.
        return {"reserva_id": self.id, "locatario_id": self.locatario_id, "imovel_id": self.imovel_id, "data_inicio": self.data_inicio.strftime('%d/%m/%Y'), "data_fim": self.data_fim.strftime('%d/%m/%Y'), "status": self.status}

class Avaliacao:
    #Classe para avaliações feitas por locatários sobre um imóvel.
    def __init__(self, locatario_id, imovel_id, nota, comentario):
        if not 1 <= nota <= 5:
            raise ValueError("A nota deve ser um valor inteiro entre 1 e 5.")
        self.id = str(uuid.uuid4())
        self.locatario_id = locatario_id
        self.imovel_id = imovel_id
        self.nota = nota
        self.comentario = comentario

    def to_dict(self):
        #Converte o objeto para um dicionário.
        return {"id": self.id, "locatario_id": self.locatario_id, "imovel_id": self.imovel_id, "nota": self.nota, "comentario": self.comentario}