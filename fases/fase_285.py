# -*- coding: utf-8 -*-
"""Fase 285 — Filtrar e contar códigos por sufixo com .endswith()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "arquivos": ["log_ok.txt", "erro.log", "resumo.txt", "debug.log"],
        "sufixo": ".log",
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre [a for a in arquivos if a.endswith(sufixo)] e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "arquivos": ["log_ok.txt", "erro.log", "resumo.txt", "debug.log"],
        "sufixo": ".log",
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantos itens terminam com sufixo usando sum(1 for a in arquivos if a.endswith(sufixo)) e print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 285,
    "titulo": "Filtro por Sufixo",
    "conceito_logica": "Selecionar e contar strings terminadas em um sufixo com .endswith()",
    "boas_vindas_aria": "Fase 285: .endswith(sufixo) separa arquivos ou códigos pelo final do nome.",
    "missoes": [
        {
            "titulo": "Filtrar arquivos que terminam com sufixo ('.log')",
            "objetivo": "Use print([a for a in arquivos if a.endswith(sufixo)]) para exibir os arquivos.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O método .endswith(sufixo) retorna True quando a string termina com o sufixo especificado."]},
                {"titulo": "História e contexto", "paragrafos": ["Selecione de arquivos os itens que terminam com sufixo = \".log\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ns = ["a.csv", "b.json", "c.csv"]\nprint([n for n in ns if n.endswith(".csv")])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [a for a in arquivos if a.endswith(sufixo)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Arquivos filtrados por sufixo! Energia atual: {energia}.",
            "dicas": ["Escreva print([a for a in arquivos if a.endswith(sufixo)])."],
        },
        {
            "titulo": "Contar quantos arquivos terminam com sufixo ('.log')",
            "objetivo": "Use print(sum(1 for a in arquivos if a.endswith(sufixo))) para exibir a contagem.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada arquivo que satisfaz a.endswith(sufixo) contabiliza o total do tipo."]},
                {"titulo": "História e contexto", "paragrafos": ["Conte quantos arquivos terminam com \".log\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'ns = ["a.csv", "b.json", "c.csv"]\nprint(sum(1 for n in ns if n.endswith(".csv")))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(1 for a in arquivos if a.endswith(sufixo)) usando print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem por sufixo concluída! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for a in arquivos if a.endswith(sufixo)))."],
        },
    ],
}
