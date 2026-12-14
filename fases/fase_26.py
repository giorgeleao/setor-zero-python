# -*- coding: utf-8 -*-
"""Fase 26 — Controlar o fluxo de laços com break e continue."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigos": ["A1", "B2", "PARAR", "C3"]}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Percorra codigos com for, use break ao encontrar 'PARAR' e imprima os itens lidos com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "valores": [10, -1, 20, -1, 30]}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Use continue para ignorar valores negativos em valores e imprima apenas os válidos com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 26,
    "titulo": "Controle de Fluxo",
    "conceito_logica": "Interromper laços com break e pular iterações com continue",
    "boas_vindas_aria": "Fase 26: break encerra o laço na hora; continue pula direto para o próximo item.",
    "missoes": [
        {
            "titulo": "Parar varredura com break",
            "objetivo": "Percorra codigos com for; se o item for \"PARAR\", use break; caso contrário, use print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O comando break encerra imediatamente o laço for ou while atual, sem processar os itens seguintes.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A lista codigos contém [\"A1\", \"B2\", \"PARAR\", \"C3\"]. Ao encontrar \"PARAR\", a leitura deve encerrar.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'fila = ["OK", "FIM", "EXTRA"]\nfor item in fila:\n    if item == "FIM":\n        break\n    print(item)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Percorra codigos, interrompa com break se encontrar \"PARAR\" e imprima os anteriores.",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Varredura interrompida no ponto certo! Energia atual: {energia}.",
            "dicas": [
                "Coloque o teste if c == \"PARAR\": break antes do print(c).",
            ],
        },
        {
            "titulo": "Ignorar ruídos (-1) com continue",
            "objetivo": "Percorra valores; se o valor for < 0, use continue; senão, imprima com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O comando continue pula o restante do bloco atual e avança para a próxima volta do laço.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O sensor enviou [10, -1, 20, -1, 30], onde -1 indica ruído de leitura que deve ser ignorado.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "nums = [5, 0, 8]\nfor n in nums:\n    if n == 0:\n        continue\n    print(n)",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use continue para pular os números negativos de valores e imprima os positivos com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ruídos filtrados com continue! Energia atual: {energia}.",
            "dicas": [
                "Teste if v < 0: continue antes do print(v).",
            ],
        },
    ],
}