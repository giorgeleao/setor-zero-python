# -*- coding: utf-8 -*-
"""Fase 27: Atualizando e Consultando Dicionários — Capítulo 27 da reconstrução."""
import ast


def _tem_dicionario(arvore):
    return any(isinstance(no, ast.Dict) for no in ast.walk(arvore))


def _tem_subscricao(arvore):
    return any(isinstance(no, ast.Subscript) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_dicionario(arvore):
        return "Crie um dicionário {...} para representar o registro da cidade."
    if not _tem_subscricao(arvore):
        return "Altere ou adicione uma chave usando colchetes (ex.: registro['status'] = 'ok')."
    if not saida.strip():
        return "Exiba o dicionário atualizado ou o campo alterado usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_dicionario(arvore):
        return "Crie um dicionário {...} com os dados do setor ou estação."
    if not _tem_subscricao(arvore):
        return "Consulte ou atualize um campo com ['chave'] e exiba com print(...)."
    if not saida.strip():
        return "Exiba a consulta ou atualização no terminal usando print(...)."
    return None


FASE = {
    "numero": 27,
    "titulo": "Atualizando e Consultando Dicionários",
    "boas_vindas_aria": (
        "Capítulo 27 — Fichas Vivas: Os dados da cidade mudam o tempo todo. "
        "Vamos atualizar valores existentes e adicionar novas chaves em "
        "dicionários sem perder o histórico!"
    ),
    "regras_ast": [
        ["Dicionário {...}", "Crie um dicionário com pares chave: valor."],
        ["Atualização por chave", "Use dict['chave'] = novo_valor para modificar ou incluir campos."],
        ["Chaves e valores livres", "Monte a ficha do seu jeito e mostre no terminal com print(...)."],
    ],
    "missoes": [
        {
            "titulo": "Atualizando o Status de uma Ficha",
            "objetivo": "Crie um dicionário, atualize ou adicione uma chave com ['chave'] e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 135,
            "sucesso": (
                "Ficha atualizada com sucesso! O dicionário refletiu a mudança "
                "de estado imediatamente. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie estacao = {"nome": "Alfa", "ativa": False}.',
                'Altere com estacao["ativa"] = True (ou adicione uma nova chave) e exiba com print(estacao).',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Mudando o Estado do Posto",
                    "paragrafos": [
                        "O posto de energia mudou de status após a vistoria e o cadastro precisa refletir isso.",
                        "ARIA explica: 'Em dicionários, atribuir a uma chave existente atualiza o valor; usar uma chave nova cria o campo.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'no_rede = {"id": "N1", "carga": 50}\nno_rede["carga"] = 85\nprint(no_rede)',
                },
            ],
        },
        {
            "titulo": "Enriquecendo o Registro do Setor",
            "objetivo": "Crie um dicionário, adicione ou consulte uma chave com ['chave'] e exiba no terminal.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 140,
            "sucesso": (
                "Registro enriquecido! O dicionário agora guarda informações mais "
                "completas para a central. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie setor_info = {"codigo": 27} e adicione algo como setor_info["setor"] = "Zero".',
                "Exiba o resultado com print(...).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Novos Campos na Central",
                    "paragrafos": [
                        "A central decidiu incluir novos campos nas fichas sem reescrever toda a estrutura.",
                        "ARIA diz: 'Dicionários são flexíveis e crescem conforme a necessidade do sistema.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'painel = {"nome": "Sul"}\npainel["operador"] = "ARIA"\nprint(painel["operador"])',
                },
            ],
        },
    ],
}