# -*- coding: utf-8 -*-
"""Fase 51 — Abertura da Cidade 02 e funções com múltiplos parâmetros."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "cidade": "Cidade 02", "fator_a": 15, "fator_b": 25}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função com dois parâmetros, chame-a com fator_a e fator_b e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "cidade": "Cidade 02", "setor_alvo": "Sul"}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função com dois parâmetros (cidade, setor) que retorne uma mensagem e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 51,
    "titulo": "Portal da Cidade 02",
    "conceito_logica": "Criar funções com dois ou mais parâmetros separados por vírgula",
    "boas_vindas_aria": "Fase 51: bem-vindo à Cidade 02! Vamos começar com funções que recebem mais de um parâmetro.",
    "missoes": [
        {
            "titulo": "Somar dois parâmetros em função",
            "objetivo": "Crie def somar_cargas(a, b): com return a + b, chame com fator_a e fator_b e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma função pode receber vários parâmetros separados por vírgula, como def calcular(x, y):."]},
                {"titulo": "História e contexto", "paragrafos": ["Na chegada à Cidade 02, precisamos combinar fator_a = 15 e fator_b = 25."]},
                {"titulo": "Exemplo neutro", "exemplo": "def somar(a, b):\n    return a + b\n\nprint(somar(7, 8))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina uma função com dois parâmetros, chame-a com fator_a e fator_b e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Cargas combinadas na Cidade 02! Energia atual: {energia}.",
            "dicas": ["Separe os parâmetros por vírgula dentro de def nome(p1, p2):."],
        },
        {
            "titulo": "Formatar despacho com cidade e setor",
            "objetivo": "Defina uma função que receba cidade e setor, monte uma frase e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Parâmetros em funções podem receber textos e números para montar respostas personalizadas."]},
                {"titulo": "História e contexto", "paragrafos": ["A central precisa registrar o despacho para cidade = \"Cidade 02\" e setor_alvo = \"Sul\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def rota(regiao, ponto):\n    return f"{regiao} -> {ponto}"\n\nprint(rota("Norte", "Base 1"))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie a função com dois parâmetros, passe cidade e setor_alvo e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Despacho registrado! Energia atual: {energia}.",
            "dicas": ["Use f-string dentro do return e chame print(funcao(cidade, setor_alvo))."],
        },
    ],
}