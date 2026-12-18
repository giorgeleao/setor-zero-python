# -*- coding: utf-8 -*-
"""Fase 224 — Formatar mensagens de status com f-strings dentro de funções."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Setor 05", "carga": 85}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que retorne uma f-string com setor e carga, chame e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Setor 05", "carga": 85}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função que informe 'OK' ou 'BAIXA' se carga >= 70 e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 224,
    "titulo": "Relatório Formatado",
    "conceito_logica": "Combinar f-strings e lógica condicional dentro de funções de saída",
    "boas_vindas_aria": "Fase 224: funções que montam mensagens com f-string mantêm o formato padronizado em todo o sistema.",
    "missoes": [
        {
            "titulo": "Criar resumir_setor(nome, val) retornando f-string",
            "objetivo": "Defina resumir_setor(nome, val) retornando f\"{nome}: {val}\", chame com setor e carga e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar uma f-string dentro de uma função formata variáveis diretamente no texto."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte o resumo de setor = \"Setor 05\" com carga = 85."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def rotulo(cod, n):\n    return f"{cod}={n}"\n\nprint(rotulo("R1", 42))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina resumir_setor(nome, val), chame com setor e carga e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Resumo com f-string gerado! Energia atual: {energia}.",
            "dicas": ["Retorne f\"{nome}: {val}\" e chame print(resumir_setor(setor, carga))."],
        },
        {
            "titulo": "Retornar status 'OK' ou 'BAIXA' conforme carga >= 70",
            "objetivo": "Defina status_carga(val) retornando \"OK\" if val >= 70 else \"BAIXA\", chame com carga e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma expressão condicional no return escolhe o rótulo de estado de forma compacta."]},
                {"titulo": "História e contexto", "paragrafos": ["Classifique carga = 85 como \"OK\" se >= 70 ou \"BAIXA\" caso contrário."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def estado(x):\n    return "ALTO" if x >= 50 else "NORMAL"\n\nprint(estado(65))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Defina status_carga(val), chame com carga e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Status de carga classificado! Energia atual: {energia}.",
            "dicas": ["Retorne \"OK\" if val >= 70 else \"BAIXA\" e chame print(status_carga(carga))."],
        },
    ],
}
