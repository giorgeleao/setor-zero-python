# -*- coding: utf-8 -*-
"""Fase 479 — Selecionar elementos em índices pares com enumerate()."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": ["A", "B", "C", "D", "E"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba [v for i, v in enumerate(sinais) if i % 2 == 0] com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "sinais": ["A", "B", "C", "D", "E"]}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba len([v for i, v in enumerate(sinais) if i % 2 == 0]) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 479,
    "titulo": "Amostragem Par",
    "conceito_logica": "Filtrar índices pares com i % 2 == 0 em enumerate()",
    "boas_vindas_aria": "Fase 479: amostrar posições pares reduz o volume de leitura mantendo a cadência.",
    "missoes": [
        {
            "titulo": "Extrair sinais nos índices pares (i % 2 == 0)",
            "objetivo": "Use print([v for i, v in enumerate(sinais) if i % 2 == 0]) para exibir os sinais.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["A condição i % 2 == 0 seleciona apenas os elementos em posições pares."]},
                {"titulo": "História e contexto", "paragrafos": ["Colete os sinais em índices pares de sinais."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["P0", "P1", "P2"]\nprint([v for i, v in enumerate(xs) if i % 2 == 0])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [v for i, v in enumerate(sinais) if i % 2 == 0] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Amostragem par concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print([v for i, v in enumerate(sinais) if i % 2 == 0])."],
        },
        {
            "titulo": "Contar quantos sinais estão em índices pares",
            "objetivo": "Use print(len([v for i, v in enumerate(sinais) if i % 2 == 0])) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar len() na amostragem mede quantos pontos entraram no subconjunto."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantos sinais ocupam índices pares."]},
                {"titulo": "Exemplo neutro", "exemplo": 'xs = ["P0", "P1", "P2"]\nprint(len([v for i, v in enumerate(xs) if i % 2 == 0]))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba len([v for i, v in enumerate(sinais) if i % 2 == 0]) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem da amostragem exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(len([v for i, v in enumerate(sinais) if i % 2 == 0]))."],
        },
    ],
}
