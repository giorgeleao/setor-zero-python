# -*- coding: utf-8 -*-
"""Fase 28 — Criar funções flexíveis com parâmetro padrão."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função com parâmetro padrão (ex.: def status(nivel=100):), chame-a e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m2(arvore, saida, env, ini):
    linhas = [ln for ln in saida.splitlines() if ln.strip()]
    if len(linhas) < 2:
        return "Chame sua função duas vezes (uma sem argumento e outra com argumento) exibindo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 28,
    "titulo": "Protocolo Configurável",
    "conceito_logica": "Definir valores padrão em parâmetros de função (def f(x=10):)",
    "boas_vindas_aria": "Fase 28: parâmetros padrão deixam suas funções prontas para rodar com ou sem argumentos.",
    "missoes": [
        {
            "titulo": "Criar função com valor padrão",
            "objetivo": "Crie uma função com parâmetro padrão (ex.: def pulso(intensidade=50):) e exiba o resultado com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Ao escrever def func(param=valor_padrao):, se quem chamar a função não passar nada, o Python usa o valor padrão.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "O emissor precisa de uma função que opere em potência padrão quando nenhum ajuste manual for enviado.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'def saudar(nome="Operador"):\n    return f"Ola, {nome}"\n\nprint(saudar())',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Defina uma função com parâmetro padrão, chame-a e imprima o resultado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Protocolo padrão testado! Energia atual: {energia}.",
            "dicas": [
                "Use = dentro dos parênteses do def para definir o valor padrão.",
                "Chame a função e exiba o retorno ou saída com print().",
            ],
        },
        {
            "titulo": "Chamar com valor padrão e com valor customizado",
            "objetivo": "Chame a função duas vezes — uma sem passar valor e outra passando um valor — exibindo com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "A mesma função pode ser chamada sem argumentos (usando o padrão) ou com um argumento novo (sobrescrevendo o padrão).",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Teste os dois modos de operação da função em sequência.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "def taxa(base=10):\n    return base * 2\n\nprint(taxa())\nprint(taxa(25))",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Defina uma função com parâmetro padrão e imprima duas chamadas diferentes com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Ambas as chamadas funcionaram! Energia atual: {energia}.",
            "dicas": [
                "Faça print(sua_funcao()) e na linha seguinte print(sua_funcao(novo_valor)).",
            ],
        },
    ],
}