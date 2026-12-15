# -*- coding: utf-8 -*-
"""Fase 85 — Combinar regras lógicas com and, or e not."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "tensao": 220, "chave_fechada": True}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine tensao e chave_fechada com 'and' em um if e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "alerta_temp": False, "alerta_carga": True}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Combine alerta_temp e alerta_carga com 'or' em um if e exiba o resultado com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 85,
    "titulo": "Porta Lógica Composta",
    "conceito_logica": "Avaliar múltiplas condições em uma expressão com and e or",
    "boas_vindas_aria": "Fase 85: and exige todas as condições verdadeiras; or basta uma delas ser verdadeira.",
    "missoes": [
        {
            "titulo": "Validar linha energizada com and",
            "objetivo": "Use if tensao > 0 and chave_fechada: e exiba uma mensagem com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador and só resulta True quando ambos os lados da condição são verdadeiros."]},
                {"titulo": "História e contexto", "paragrafos": ["A linha só opera com segurança se tensao > 0 e chave_fechada for True."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ok = True\nnivel = 10\nif nivel > 5 and ok:\n    print("Liberado")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use and no if testando tensao e chave_fechada e exiba com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Condição com and verificada! Energia atual: {energia}.",
            "dicas": ["Escreva tensao > 0 and chave_fechada na mesma condição do if."],
        },
        {
            "titulo": "Disparar atenção com or",
            "objetivo": "Use if alerta_temp or alerta_carga: e exiba um aviso com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador or retorna True se pelo menos uma das condições for verdadeira."]},
                {"titulo": "História e contexto", "paragrafos": ["Basta alerta_temp ou alerta_carga estar ativo para acionar o aviso."]},
                {"titulo": "Exemplo neutro", "exemplo": 'f1 = False\nf2 = True\nif f1 or f2:\n    print("Atencao")'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use or no if com alerta_temp e alerta_carga e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Condição com or avaliada! Energia atual: {energia}.",
            "dicas": ["Use or entre alerta_temp e alerta_carga dentro do if."],
        },
    ],
}