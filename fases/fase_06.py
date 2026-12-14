# -*- coding: utf-8 -*-
"""Fase 06 — Montar mensagens com textos e f-strings."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Setor Zero"}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Use print() com uma f-string (f\"...\") para exibir uma mensagem com a variável setor."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "setor": "Setor Zero", "canal": 7}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Use print() com f-string combinando setor e canal na mesma frase."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 6,
    "titulo": "Relatório da Torre",
    "conceito_logica": "Combinar textos e variáveis com f-strings",
    "boas_vindas_aria": "Fase 6: vamos montar mensagens dinâmicas usando f-strings em Python.",
    "missoes": [
        {
            "titulo": "Inserir variável dentro de f-string",
            "objetivo": "Use print(f\"... {setor} ...\") para mostrar uma frase com setor.",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Você aprende a usar f-strings (f\"...\") para colocar variáveis dentro de chaves {} direto no texto.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A variável setor contém \"Setor Zero\". Precisamos gerar uma mensagem clara para o painel.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'base = "Alfa"\nprint(f"Base {base} ativa")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um print() usando f\"...\" e {setor} para exibir o status.",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Mensagem formatada exibida! Energia atual: {energia}.",
            "dicas": [
                "Coloque a letra f antes das aspas e escreva {setor} onde o valor deve entrar.",
                "Exemplo: print(f\"Conectado ao {setor}\").",
            ],
        },
        {
            "titulo": "Combinar duas variáveis na mesma frase",
            "objetivo": "Use uma f-string com {setor} e {canal} dentro de print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Dentro de uma única f-string você pode inserir quantas variáveis precisar usando chaves {}.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Agora o relatório precisa informar o setor e o canal (canal = 7) na mesma linha.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'zona = "Sul"\nporta = 3\nprint(f"Zona {zona} na porta {porta}")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Exiba uma frase com f-string contendo {setor} e {canal}.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Relatório completo enviado! Energia atual: {energia}.",
            "dicas": [
                "Use {setor} e {canal} dentro de f\"...\".",
                "Não esqueça de chamar print(...) para mostrar o resultado.",
            ],
        },
    ],
}