# -*- coding: utf-8 -*-
"""Fase 65 — Classificar faixas de valores com if / elif / else."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "nivel": 75}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use if / elif / else para classificar nivel e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "nivel": 20}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use if / elif / else para avaliar nivel = 20 e exiba uma mensagem com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 65,
    "titulo": "Faixas de Operação",
    "conceito_logica": "Encadear múltiplas faixas exclusivas com if, elif e else",
    "boas_vindas_aria": "Fase 65: quando há três ou mais faixas, if / elif / else avalia uma após a outra.",
    "missoes": [
        {
            "titulo": "Classificar nível alto, médio ou baixo",
            "objetivo": "Use if, elif e else para testar nivel = 75 e imprima a classificação com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O elif só é testado se o if anterior for falso; o else roda quando nenhuma condição anterior foi atendida."]},
                {"titulo": "História e contexto", "paragrafos": ["O reservatório está em nivel = 75. Classifique-o em três faixas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'carga = 50\nif carga >= 80:\n    print("Alto")\nelif carga >= 40:\n    print("Medio")\nelse:\n    print("Baixo")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Escreva uma estrutura if / elif / else para nivel e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Faixa de nível classificada! Energia atual: {energia}.",
            "dicas": ["Coloque os limites do maior para o menor ou de forma bem definida com elif."],
        },
        {
            "titulo": "Testar faixa baixa com nivel = 20",
            "objetivo": "Use if / elif / else em nivel = 20 e exiba o status com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Testar a mesma lógica com valores diferentes confirma se cada ramo do if / elif / else funciona."]},
                {"titulo": "História e contexto", "paragrafos": ["Agora nivel está em 20. Avalie em qual faixa ele cai."]},
                {"titulo": "Exemplo neutro", "exemplo": 'carga = 15\nif carga >= 80:\n    print("Alto")\nelif carga >= 40:\n    print("Medio")\nelse:\n    print("Baixo")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Classifique nivel = 20 com if / elif / else e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Faixa baixa verificada! Energia atual: {energia}.",
            "dicas": ["Garanta que exista pelo menos um elif e um else no bloco."],
        },
    ],
}