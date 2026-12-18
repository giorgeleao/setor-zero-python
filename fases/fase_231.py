# -*- coding: utf-8 -*-
"""Fase 231 — Montar dicionário combinando chaves e valores com dict(zip(...))."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "chaves": ["Norte", "Sul", "Leste"],
        "valores": [40, 75, 55],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie dict(zip(chaves, valores)) e exiba o dicionário com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "chaves": ["Norte", "Sul", "Leste"],
        "valores": [40, 75, 55],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Monte mapa = dict(zip(chaves, valores)) e exiba mapa['Sul'] com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 231,
    "titulo": "Mapa por Zip",
    "conceito_logica": "Construir dicionário pareando listas de chaves e valores com dict(zip())",
    "boas_vindas_aria": "Fase 231: dict(zip(chaves, valores)) une duas listas paralelas em um dicionário pronto para consulta.",
    "missoes": [
        {
            "titulo": "Criar dicionário com dict(zip(chaves, valores))",
            "objetivo": "Use print(dict(zip(chaves, valores))) para exibir o dicionário criado.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar zip(chaves, valores) dentro de dict(...) cria pares chave: valor na ordem das listas."]},
                {"titulo": "História e contexto", "paragrafos": ["Una chaves = [\"Norte\", \"Sul\", \"Leste\"] e valores = [40, 75, 55] em um dicionário."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["a", "b"]\nvs = [10, 20]\nprint(dict(zip(ks, vs)))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba dict(zip(chaves, valores)) usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Dicionário criado com dict(zip())! Energia atual: {energia}.",
            "dicas": ["Escreva print(dict(zip(chaves, valores)))."],
        },
        {
            "titulo": "Consultar mapa['Sul'] após criar dict(zip(chaves, valores))",
            "objetivo": "Crie mapa = dict(zip(chaves, valores)) e exiba print(mapa[\"Sul\"]).",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Depois de montar o dicionário, acessar mapa[\"Sul\"] lê o valor associado diretamente à chave \"Sul\"."]},
                {"titulo": "História e contexto", "paragrafos": ["Monte mapa com dict(zip(chaves, valores)) e exiba o valor de \"Sul\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ks = ["a", "b"]\nvs = [10, 20]\nm = dict(zip(ks, vs))\nprint(m["b"])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Crie mapa = dict(zip(chaves, valores)) e imprima mapa[\"Sul\"] com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Valor de 'Sul' consultado no mapa! Energia atual: {energia}.",
            "dicas": ["Faça mapa = dict(zip(chaves, valores)) e chame print(mapa[\"Sul\"])."],
        },
    ],
}
