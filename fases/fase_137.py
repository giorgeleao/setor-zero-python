# -*- coding: utf-8 -*-
"""Fase 137 — Filtrar identificadores por prefixo e sufixo com strings."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "codigos": ["N_01", "S_02", "N_03", "L_04"],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os códigos que começam com 'N_' usando .startswith('N_') e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "arquivos": ["log_01.txt", "mapa.json", "resumo_02.txt"],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre os itens que terminam com '.txt' usando .endswith('.txt') e exiba com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 137,
    "titulo": "Padrão de Prefixos",
    "conceito_logica": "Verificar início e fim de textos com .startswith() e .endswith()",
    "boas_vindas_aria": "Fase 137: .startswith() e .endswith() filtram códigos e arquivos pelo começo ou fim do texto.",
    "missoes": [
        {
            "titulo": "Filtrar códigos iniciados por 'N_'",
            "objetivo": "Use [c for c in codigos if c.startswith(\"N_\")] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método texto.startswith(prefixo) retorna True apenas quando o texto começa com prefixo."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione os códigos da zona Norte que começam com \"N_\" em codigos."]},
                {"titulo": "Exemplo neutro", "exemplo": 'tags = ["A_1", "B_2", "A_3"]\nprint([t for t in tags if t.startswith("A_")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre c.startswith(\"N_\") em codigos e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Códigos filtrados por prefixo! Energia atual: {energia}.",
            "dicas": ["Use [c for c in codigos if c.startswith(\"N_\")] dentro de print()."],
        },
        {
            "titulo": "Filtrar arquivos terminados em '.txt'",
            "objetivo": "Use [a for a in arquivos if a.endswith(\".txt\")] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método texto.endswith(sufixo) retorna True quando o texto termina com sufixo."]},
                {"titulo": "História e contexto", "paragrafos": ["Separe em arquivos apenas os que terminam com \".txt\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'nomes = ["a.csv", "b.txt"]\nprint([n for n in nomes if n.endswith(".txt")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre a.endswith(\".txt\") em arquivos e imprima com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Arquivos filtrados por sufixo! Energia atual: {energia}.",
            "dicas": ["Use [a for a in arquivos if a.endswith(\".txt\")] dentro de print()."],
        },
    ],
}