# -*- coding: utf-8 -*-
"""Fase 09: O Protocolo da ARIA — funções com def e return."""
import ast


def _ini_9_1(ctx):
    return {"energia_base": ctx["energia"], "bonus_nucleo": 20}


def _ver_9_1(arvore, saida, env, ini):
    tem_def = any(isinstance(no, ast.FunctionDef) for no in ast.walk(arvore))
    tem_call = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id not in ("print", "range")
        for no in ast.walk(arvore)
    )
    if not tem_def:
        return "Crie uma função usando def nome_da_funcao():"
    if not tem_call:
        return "Chame a função criada (ex.: minha_funcao()) para executá-la."
    if not saida.strip() and env.get("resultado") is None:
        return "Use print() ou return dentro da função."
    return None


def _eng_9_1(env, ini, saida):
    return ini["energia_base"] + ini["bonus_nucleo"]


def _ini_9_2(ctx):
    return {"energia_base": ctx["energia"], "bonus_nucleo": 25}


def _ver_9_2(arvore, saida, env, ini):
    tem_def = any(isinstance(no, ast.FunctionDef) for no in ast.walk(arvore))
    tem_return = any(isinstance(no, ast.Return) for no in ast.walk(arvore))
    tem_call = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Name)
        and no.func.id not in ("print", "range")
        for no in ast.walk(arvore)
    )
    if not tem_def:
        return "Defina uma função com def ...():"
    if not tem_return:
        return "Inclua return com um valor dentro da função."
    if not tem_call:
        return "Chame a função no código para que ela seja executada."
    return None


def _eng_9_2(env, ini, saida):
    res = env.get("resultado")
    if isinstance(res, (int, float)) and not isinstance(res, bool):
        return ini["energia_base"] + max(15, int(res))
    return ini["energia_base"] + ini["bonus_nucleo"]


FASE = {
    "numero": 9,
    "titulo": "O Protocolo da ARIA",
    "boas_vindas_aria": "A cidade já está ganhando forma. Em vez de repetir rotinas, vamos criar blocos reutilizáveis com funções.",
    "missoes": [
        {
            "titulo": "Criar e Chamar uma Função",
            "objetivo": "Defina uma função com def ...():, use print() dentro dela e chame a função.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A ARIA quer organizar as rotinas de diagnóstico do Setor Zero para reaproveitá-las sempre que precisar.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "def (abreviação de 'define', do inglês 'definir') cria uma função: um bloco com nome próprio que guarda instruções.",
                        "Definir cria a função; chamar nome() executa o que está dentro dela.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Criando uma função simples de saudação e chamando-a:",
                    ],
                    "exemplo": 'def dar_boas_vindas():\n    print("Olá, visitante!")\n\ndar_boas_vindas()',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Crie uma função com def, coloque print() dentro dela e chame a função fora da indentação.",
                    ],
                },
            ],
            "inicial": _ini_9_1,
            "verificar": _ver_9_1,
            "energia_final": _eng_9_1,
            "sucesso": "Função registrada e chamada com sucesso! Energia: {energia}.",
            "dicas": [
                "Escreva def nome_da_funcao(): com dois-pontos.",
                "Indente o print(...) dentro da função.",
                "Na linha sem recuo, chame nome_da_funcao().",
            ],
        },
        {
            "titulo": "Devolver Valor com return",
            "objetivo": "Crie uma função com def que use return com um valor e chame a função.",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Agora a rotina precisa devolver um valor de resposta quando for acionada.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "return (do inglês 'retornar') devolve um resultado de dentro da função para quem a chamou.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Uma função que devolve o dobro de um valor fixo:",
                    ],
                    "exemplo": "def calcular_pontos():\n    return 30\n\ncalcular_pontos()",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Defina uma função com return <valor> e chame a função no código.",
                    ],
                },
            ],
            "inicial": _ini_9_2,
            "verificar": _ver_9_2,
            "energia_final": _eng_9_2,
            "sucesso": "Retorno da função processado pela ARIA! Energia: {energia}.",
            "dicas": [
                "Dentro da sua função def, escreva return seguido de um número.",
                "Não esqueça de chamar a função no final do código.",
                "Verifique a indentação de cada linha.",
            ],
        },
    ],
}