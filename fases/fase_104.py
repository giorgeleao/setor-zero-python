# -*- coding: utf-8 -*-
"""Fase 104 — Agrupar registros em listas por categoria usando dicionário."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sensores": [
            {"id": "S1", "tipo": "temp"},
            {"id": "S2", "tipo": "volt"},
            {"id": "S3", "tipo": "temp"},
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Agrupe os 'id's por 'tipo' em um dicionário de listas e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "sensores": [
            {"id": "S1", "tipo": "temp"},
            {"id": "S2", "tipo": "volt"},
            {"id": "S3", "tipo": "temp"},
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Após agrupar por 'tipo', exiba apenas a lista de sensores do tipo 'temp' com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 104,
    "titulo": "Agrupador de Sensores",
    "conceito_logica": "Agrupar itens em listas por chave usando .setdefault(chave, []).append()",
    "boas_vindas_aria": "Fase 104: .setdefault(chave, []) cria a lista automaticamente se a chave ainda não existir.",
    "missoes": [
        {
            "titulo": "Agrupar IDs de sensores por tipo",
            "objetivo": "Crie grupos = {}, percorra sensores usando grupos.setdefault(s[\"tipo\"], []).append(s[\"id\"]) e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O padrão dic.setdefault(chave, []).append(valor) organiza itens em listas agrupadas por categoria."]},
                {"titulo": "História e contexto", "paragrafos": ["Organize os sensores \"S1\", \"S2\" e \"S3\" de acordo com seu \"tipo\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"cat": "A", "cod": 1}, {"cat": "A", "cod": 2}]\nmapa = {}\nfor i in itens:\n    mapa.setdefault(i["cat"], []).append(i["cod"])\nprint(mapa)'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Agrupe os \"id\"s por \"tipo\" em sensores e imprima o dicionário com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Sensores agrupados por tipo! Energia atual: {energia}.",
            "dicas": ["Use grupos.setdefault(s[\"tipo\"], []).append(s[\"id\"]) dentro do for."],
        },
        {
            "titulo": "Consultar lista agrupada de sensores 'temp'",
            "objetivo": "Após agrupar sensores por \"tipo\", exiba grupos[\"temp\"] usando print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Uma vez agrupados, acessar grupos[\"temp\"] devolve diretamente todos os IDs daquela categoria."]},
                {"titulo": "História e contexto", "paragrafos": ["Liste apenas os sensores pertencentes ao grupo \"temp\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'itens = [{"cat": "A", "cod": 1}, {"cat": "A", "cod": 2}]\nmapa = {}\nfor i in itens:\n    mapa.setdefault(i["cat"], []).append(i["cod"])\nprint(mapa["A"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Agrupe sensores e imprima grupos[\"temp\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista do grupo 'temp' exibida! Energia atual: {energia}.",
            "dicas": ["Chame print(grupos[\"temp\"]) após o término do laço for."],
        },
    ],
}