# -*- coding: utf-8 -*-
"""Fase 16 — Repetir enquanto uma condição for verdadeira com while."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "ciclos": 0}


def _ver_m1(arvore, saida, env, ini):
    if env.get("ciclos", 0) <= ini.get("ciclos", 0) and not saida.strip():
        return "Use um laço while aumentando ciclos (ex.: ciclos += 1) e mostre com print()."
    if not saida.strip():
        return "Exiba alguma mensagem ou valor com print() dentro ou após o while."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "contagem": 3}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Use while com contagem > 0 diminuindo contagem -= 1 e exibindo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 16,
    "titulo": "Contagem Regressiva",
    "conceito_logica": "Controlar repetições com laço while e atualização da condição",
    "boas_vindas_aria": "Fase 16: vamos usar while e atualizar a variável para o laço não virar infinito.",
    "missoes": [
        {
            "titulo": "Avançar ciclos com while",
            "objetivo": "Use while ciclos < 3: incrementando ciclos += 1 e exibindo com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "O laço while repete um bloco enquanto uma condição for verdadeira. É essencial atualizar a variável da condição para o laço terminar.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O compressor começa em ciclos = 0 e precisa rodar até atingir 3 ciclos.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "passo = 0\nwhile passo < 3:\n    print(passo)\n    passo += 1",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um while com ciclos < 3, atualize ciclos += 1 e exiba com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Ciclos executados com while! Energia atual: {energia}.",
            "dicas": [
                "Não esqueça ciclos += 1 dentro do while para evitar loop infinito.",
                "Indente as linhas que pertencem ao while.",
            ],
        },
        {
            "titulo": "Contar até zero com while",
            "objetivo": "Use while contagem > 0: diminuindo contagem -= 1 e imprimindo com print(contagem).",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Em contagens regressivas com while, diminuímos o valor (com -= 1) até a condição ficar falsa.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A turbina inicia contagem = 3 antes de liberar a chave principal.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "n = 3\nwhile n > 0:\n    print(n)\n    n -= 1",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use while contagem > 0:, imprima contagem e faça contagem -= 1.",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Contagem regressiva concluída! Energia atual: {energia}.",
            "dicas": [
                "Dentro do while, chame print(contagem) e depois contagem -= 1.",
                "Quando contagem chega a 0, contagem > 0 vira False e o laço encerra.",
            ],
        },
    ],
}