# -*- coding: utf-8 -*-
"""Fase 18 — Criar blocos reutilizáveis com def e return."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Defina uma função com def, chame a função e exiba o resultado com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0)}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Crie uma função com parâmetro e return, chame-a e mostre o retorno com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 18,
    "titulo": "Módulo de Função",
    "conceito_logica": "Organizar lógica reaproveitável com def e return",
    "boas_vindas_aria": "Fase 18: funções agrupam passos em um bloco com nome para chamar quando quiser.",
    "missoes": [
        {
            "titulo": "Definir e chamar uma função simples",
            "objetivo": "Crie uma função com def ..., chame-a e exiba uma mensagem com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "A palavra def cria uma função. Só criar a função não executa o código interno: é preciso chamá-la depois.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "A ARIA quer encapsular a rotina de checagem do setor em uma função.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": 'def avisar():\n    print("Pronto")\n\navisar()',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Defina uma função com def, coloque print() dentro dela e chame a função.",
                    ],
                },
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Função executada com sucesso! Energia atual: {energia}.",
            "dicas": [
                "Use def nome_funcao(): com dois-pontos e indente o corpo.",
                "Chame nome_funcao() fora da indentação para rodar.",
            ],
        },
        {
            "titulo": "Usar parâmetro e return",
            "objetivo": "Crie uma função que receba um valor, use return e exiba o retorno com print().",
            "secoes": [
                {
                    "titulo": "O que você vai aprender",
                    "paragrafos": [
                        "Funções podem receber parâmetros entre parênteses e devolver um resultado com return.",
                    ],
                },
                {
                    "titulo": "História e contexto",
                    "paragrafos": [
                        "Agora precisamos de uma função que calcule e devolva um valor para ser exibido na tela.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "exemplo": "def triplo(x):\n    return x * 3\n\nprint(triplo(4))",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Defina uma função com parâmetro e return, chame-a e imprima o resultado com print().",
                    ],
                },
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Retorno de função exibido! Energia atual: {energia}.",
            "dicas": [
                "Use return dentro da função para devolver o resultado.",
                "Chame print(sua_funcao(valor)) para ver o valor devolvido.",
            ],
        },
    ],
}