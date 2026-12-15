# -*- coding: utf-8 -*-
"""Fase 75 — Validar valores logo no início de uma função com return antecipado."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "potencia": -15}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função que retorne mensagem de erro se valor < 0 e calcule caso contrário; exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "potencia": 45}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Teste sua função de validação com potencia = 45 e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 75,
    "titulo": "Guarda de Entrada",
    "conceito_logica": "Usar guard clause (if invalido: return ...) no início de funções",
    "boas_vindas_aria": "Fase 75: testar valores inválidos logo no começo da função deixa o código mais limpo.",
    "missoes": [
        {
            "titulo": "Bloquear valor negativo com return antecipado",
            "objetivo": "Defina uma função que retorne \"Invalido\" se p < 0, chame com potencia e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Retornar cedo quando um dado é inválido (guard clause) evita aninhar vários if/else desnecessários."]},
                {"titulo": "História e contexto", "paragrafos": ["Recebemos potencia = -15. A função deve barrar valores negativos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def dobrar_positivo(x):\n    if x < 0:\n        return "Negativo"\n    return x * 2\n\nprint(dobrar_positivo(-5))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie a função com validação para < 0, chame com potencia e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Valor negativo bloqueado! Energia atual: {energia}.",
            "dicas": ["Use if p < 0: return ... logo nas primeiras linhas da função."],
        },
        {
            "titulo": "Processar valor válido (potencia = 45)",
            "objetivo": "Chame sua função com potencia = 45 e exiba o retorno calculado com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Quando a condição inválida falha, a execução segue naturalmente para o cálculo principal da função."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora potencia vale 45. Passe-a para a função e veja o resultado válido."]},
                {"titulo": "Exemplo neutro", "exemplo": 'def dobrar_positivo(x):\n    if x < 0:\n        return "Negativo"\n    return x * 2\n\nprint(dobrar_positivo(8))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Chame a função com potencia = 45 e imprima o resultado com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valor válido processado! Energia atual: {energia}.",
            "dicas": ["Chame print(sua_funcao(potencia)) com potencia = 45."],
        },
    ],
}