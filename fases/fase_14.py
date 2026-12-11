# -*- coding: utf-8 -*-
"""Fase 14: Dicionários e Chaves Nomeadas — Capítulo 14 da reconstrução."""
import ast


def _tem_dicionario(arvore):
    return any(isinstance(no, ast.Dict) for no in ast.walk(arvore))


def _tem_subscricao(arvore):
    return any(isinstance(no, ast.Subscript) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_dicionario(arvore):
        return "Crie um dicionário usando chaves {...} com pares chave: valor."
    if not any(isinstance(v, dict) for v in env.values()):
        return "Guarde o dicionário em uma variável (ex.: estacao = {...})."
    if not saida.strip():
        return "Exiba o dicionário ou um valor dele usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    dicionarios = [v for v in env.values() if isinstance(v, dict)]
    if not _tem_dicionario(arvore) or not dicionarios:
        return "Crie um dicionário com {...} e acesse uma chave usando colchetes (ex.: dados['nome'])."
    if not _tem_subscricao(arvore):
        return "Acesse um valor pela chave usando ['nome_da_chave'] e exiba com print(...)."
    if not saida.strip():
        return "Exiba o valor acessado pela chave usando print(...)."
    return None


FASE = {
    "numero": 14,
    "titulo": "Dicionários e Chaves Nomeadas",
    "boas_vindas_aria": (
        "Capítulo 14 — Fichas de Identificação: Nem sempre queremos lembrar a "
        "posição numérica de um dado. Com dicionários ({'chave': valor}), cada "
        "informação tem um nome claro!"
    ),
    "regras_ast": [
        ["Dicionário {...}", "Organiza dados em pares de chave e valor (ex.: {'setor': 'Zero'})."],
        ["Acesso por chave", "Use dict['chave'] para ler um campo específico."],
        ["Campos livres", "Crie as chaves e valores que fizerem sentido para o seu registro."],
    ],
    "missoes": [
        {
            "titulo": "Ficha Técnica da Estação",
            "objetivo": "Crie um dicionário com {...} representando uma estação e exiba com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 75,
            "sucesso": (
                "Ficha técnica registrada! Os dados da estação agora têm chaves "
                "claras e fáceis de entender. Energia atual: {energia}."
            ),
            "dicas": [
                'Escreva estacao = {"nome": "Alfa", "energia": 100} (ou os campos que preferir).',
                "Exiba o resultado com print(estacao).",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: Estruturando o Cadastro",
                    "paragrafos": [
                        "Cada estação precisa de uma ficha com nome e status sem depender da ordem em que os dados aparecem.",
                        "ARIA explica: 'Dicionários associam uma chave legível ao valor correspondente.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'unidade = {"codigo": "U1", "ativa": True}\nprint(unidade)',
                },
            ],
        },
        {
            "titulo": "Consultando um Campo do Dicionário",
            "objetivo": "Crie um dicionário, acesse uma chave com ['chave'] e exiba o valor com print(...).",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 80,
            "sucesso": (
                "Consulta por chave concluída! O sistema recuperou o valor direto "
                "pelo nome do campo. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie perfil = {"operador": "Giorge", "setor": 14}.',
                'Use print(perfil["operador"]) para mostrar o valor da chave.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Lendo Dados Sem Adivinhar Posição",
                    "paragrafos": [
                        "O painel de controle precisa ler apenas o campo principal da ficha sem imprimir o dicionário inteiro.",
                        "ARIA orienta: 'Coloque o nome da chave entre aspas dentro dos colchetes para buscar o valor exato.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'sensor = {"tipo": "luz", "valor": 88}\nprint(sensor["tipo"])',
                },
            ],
        },
    ],
}