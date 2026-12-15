# -*- coding: utf-8 -*-
"""Fase 118 — Filtrar mensagens de log que contêm um termo específico."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "logs": [
            "INFO: turbo iniciado",
            "ALERTA: tensao alta",
            "INFO: leitura ok",
            "ALERTA: carga baixa",
        ],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Filtre as linhas de logs que contêm 'ALERTA' (com 'ALERTA' in msg) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "logs": [
            "INFO: turbo iniciado",
            "ALERTA: tensao alta",
            "INFO: leitura ok",
            "ALERTA: carga baixa",
        ],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Conte quantas mensagens de logs contêm 'ALERTA' e exiba o número com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 118,
    "titulo": "Filtro de Logs",
    "conceito_logica": "Localizar substrings dentro de strings com operador in e list comprehension",
    "boas_vindas_aria": "Fase 118: usar 'ALERTA' in linha separa avisos importantes no meio de vários registros.",
    "missoes": [
        {
            "titulo": "Separar mensagens que contêm 'ALERTA'",
            "objetivo": "Use [m for m in logs if \"ALERTA\" in m] e exiba a lista filtrada com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["O operador in em strings verifica se um trecho aparece dentro de uma mensagem maior."]},
                {"titulo": "História e contexto", "paragrafos": ["A lista logs mistura mensagens INFO e ALERTA. Separe apenas os alertas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'linhas = ["OK: tudo bem", "ERRO: falha"]\nprint([l for l in linhas if "ERRO" in l])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Filtre as mensagens de logs com \"ALERTA\" in m e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Alertas filtrados com sucesso! Energia atual: {energia}.",
            "dicas": ["Use [m for m in logs if \"ALERTA\" in m] dentro de print()."],
        },
        {
            "titulo": "Contar quantos alertas apareceram em logs",
            "objetivo": "Use print(sum(1 for m in logs if \"ALERTA\" in m)) para exibir o total de alertas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Somar 1 para cada mensagem que atende à condição conta ocorrências filtradas sem precisar criar lista extra."]},
                {"titulo": "História e contexto", "paragrafos": ["Informe quantas mensagens em logs contêm \"ALERTA\"."]},
                {"titulo": "Exemplo neutro", "exemplo": 'linhas = ["OK: 1", "ERRO: 2", "ERRO: 3"]\nprint(sum(1 for l in linhas if "ERRO" in l))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Conte e exiba quantas mensagens de logs contêm \"ALERTA\" com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Total de alertas contabilizado! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(1 for m in logs if \"ALERTA\" in m))."],
        },
    ],
}