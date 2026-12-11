# -*- coding: utf-8 -*-
"""Fase 05: Eco nos Postes de Luz — repetições com for e range."""
import ast


def _ini_5_1(ctx):
    return {"energia_base": ctx["energia"]}


def _ver_5_1(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if not tem_for:
        return "Use um laço for com range(...) para repetir o envio."
    if len(linhas) < 3:
        return "Faça o laço exibir pelo menos 3 linhas com print()."
    return None


def _eng_5_1(env, ini, saida):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    return ini["energia_base"] + len(linhas) * 8


def _ini_5_2(ctx):
    return {"energia_base": ctx["energia"], "pulsos": 4}


def _ver_5_2(arvore, saida, env, ini):
    tem_for = any(isinstance(no, ast.For) for no in ast.walk(arvore))
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if not tem_for:
        return "Use um laço for usando a variável pulsos dentro de range(pulsos)."
    if len(linhas) < ini["pulsos"]:
        return f"Exiba {ini['pulsos']} linhas dentro do laço usando range(pulsos)."
    return None


def _eng_5_2(env, ini, saida):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    return ini["energia_base"] + len(linhas) * 10


FASE = {
    "numero": 5,
    "titulo": "Eco nos Postes de Luz",
    "boas_vindas_aria": "Os postes da quadra precisam acender em sequência. Em vez de copiar e colar comandos, vamos usar repetições.",
    "missoes": [
        {
            "titulo": "Sequência Fixa com for e range",
            "objetivo": "Use for com range(3) (ou maior) e print() indentado para gerar ao menos 3 linhas.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "O primeiro trecho da rua tem postes alinhados que precisam receber o sinal um após o outro.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "for (do inglês 'para') repete um bloco de código várias vezes.",
                        "range (do inglês 'alcance' ou 'intervalo') gera uma sequência de números para o laço percorrer.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Veja como contar 3 flexões simples sem repetir print três vezes:",
                    ],
                    "exemplo": 'for volta in range(3):\n    print("Volta:", volta)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Escreva um for com range(...) e um print() indentado dentro dele.",
                    ],
                },
            ],
            "inicial": _ini_5_1,
            "verificar": _ver_5_1,
            "energia_final": _eng_5_1,
            "sucesso": "Postes respondendo em sequência! Energia: {energia}.",
            "dicas": [
                "Escreva for i in range(3): com dois-pontos no final.",
                "Deixe o print(...) recuado dentro do bloco do for.",
                "Verifique se há pelo menos 3 linhas exibidas na saída.",
            ],
        },
        {
            "titulo": "Repetição Guiada por Variável",
            "objetivo": "Use for com range(pulsos) e print() para gerar 4 linhas de sinal.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A central definiu pulsos = 4 para alcançar o fim da quadra.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Dentro de range(...), você pode passar uma variável numérica em vez de um número fixo.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Se uma receita pede 2 colheres de açúcar em uma variável:",
                    ],
                    "exemplo": 'colheres = 2\nfor n in range(colheres):\n    print("Adicionando açúcar", n)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use for com range(pulsos) e exiba uma mensagem com print() dentro do laço.",
                    ],
                },
            ],
            "inicial": _ini_5_2,
            "verificar": _ver_5_2,
            "energia_final": _eng_5_2,
            "sucesso": "Todos os pulsos chegaram ao fim da quadra! Energia: {energia}.",
            "dicas": [
                "Use range(pulsos) dentro do seu laço for.",
                "Mantenha o print(...) indentado dentro do for.",
                "A variável pulsos já está disponível com valor 4.",
            ],
        },
    ],
}