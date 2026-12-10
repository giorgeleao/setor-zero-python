# -*- coding: utf-8 -*-
"""Fase 24 - Três Opções de Escolha."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif / else para somar no contador correspondente."
    if env.get("c1") != 1 or env.get("c2") != 2 or env.get("c3") != 1:
        return "Com escolha = 2, c2 deve ir para 2 mantendo c1 = 1 e c3 = 1."
    if saida.strip() != "1 2 1":
        return "Exibe c1, c2 e c3 com print(c1, c2, c3)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif / else para identificar a rota."
    if saida.strip() != "ROTA LESTE":
        return "Com rota = 3, a saída deve ser ROTA LESTE."
    return None


FASE = {
    "numero": 24,
    "titulo": "Rotas e Escolhas",
    "boas_vindas_aria": "Quando há três caminhos possíveis, if, elif e else organizam cada resposta sem confusão.",
    "missoes": [
        {
            "titulo": "Três Contadores",
            "objetivo": "Com c1 = 1, c2 = 1, c3 = 1 e escolha = 2: soma 1 em c1 se escolha == 1, elif escolha == 2 soma 1 em c2, else soma 1 em c3; exibe c1, c2, c3.",
            "secoes": [
                {
                    "titulo": "Encadeando if, elif e else",
                    "paragrafos": [
                        "Apenas o bloco cuja condição for verdadeira será executado.",
                    ],
                    "exemplo": "a = 0\nb = 0\nc = 0\nop = 1\nif op == 1:\n    a += 1\nelif op == 2:\n    b += 1\nelse:\n    c += 1\nprint(a, b, c)",
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "c1": 1, "c2": 1, "c3": 1, "escolha": 2},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Contadores das três opções atualizados! Energia atual: {energia}.",
            "dicas": [
                "Usa if escolha == 1: para c1 += 1.",
                "Usa elif escolha == 2: para c2 += 1 e else: para c3 += 1.",
                "Exibe print(c1, c2, c3) ao final.",
            ],
        },
        {
            "titulo": "Direção da Rota",
            "objetivo": 'Com rota = 3: se rota == 1 exibe "ROTA NORTE", elif rota == 2 exibe "ROTA SUL", else exibe "ROTA LESTE".',
            "secoes": [
                {
                    "titulo": "Mensagens por código",
                    "paragrafos": [
                        "Cada código numérico corresponde a uma direção diferente.",
                    ],
                    "exemplo": 'r = 2\nif r == 1:\n    print("A")\nelif r == 2:\n    print("B")\nelse:\n    print("C")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "rota": 3},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 40,
            "sucesso": "Rota definida no sistema viário! Energia atual: {energia}.",
            "dicas": [
                'Testa rota == 1 e rota == 2 com if e elif.',
                'No else:, exibe "ROTA LESTE".',
                "Confere a escrita exata de ROTA LESTE.",
            ],
        },
    ],
}