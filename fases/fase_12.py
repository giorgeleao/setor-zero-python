# -*- coding: utf-8 -*-
"""Fase 12: Expansão da Rede — adicionar e remover itens em listas."""
import ast


def _ini_12_1(ctx):
    return {"energia_base": ctx["energia"], "setores": ["Norte", "Sul"]}


def _ver_12_1(arvore, saida, env, ini):
    tem_append = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Attribute)
        and no.func.attr == "append"
        for no in ast.walk(arvore)
    )
    if not tem_append:
        return "Use .append(...) na lista setores para adicionar um novo setor."
    if len(env.get("setores", [])) <= len(ini["setores"]):
        return "Adicione pelo menos um item novo à lista setores."
    if not saida.strip():
        return "Mostre a lista atualizada com print(setores)."
    return None


def _eng_12_1(env, ini, saida):
    return ini["energia_base"] + 30


def _ini_12_2(ctx):
    return {"energia_base": ctx["energia"], "setores": ["Norte", "Sul", "Leste"]}


def _ver_12_2(arvore, saida, env, ini):
    tem_remocao = any(
        isinstance(no, ast.Call)
        and isinstance(no.func, ast.Attribute)
        and no.func.attr in ("pop", "remove")
        for no in ast.walk(arvore)
    )
    if not tem_remocao:
        return "Use .pop() ou .remove(...) na lista setores para retirar um item."
    if len(env.get("setores", [])) >= len(ini["setores"]):
        return "A lista setores precisa ter menos itens após a remoção."
    if not saida.strip():
        return "Exiba setores com print(setores)."
    return None


def _eng_12_2(env, ini, saida):
    return ini["energia_base"] + 35


FASE = {
    "numero": 12,
    "titulo": "Expansão da Rede",
    "boas_vindas_aria": "A malha da cidade está crescendo e mudando. Vamos incluir e retirar bairros na lista de setores.",
    "missoes": [
        {
            "titulo": "Adicionar Novo Setor com append()",
            "objetivo": "Use setores.append(...) para incluir um novo nome e exiba com print(setores).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A lista setores começou com ['Norte', 'Sul'], mas uma nova região foi alcançada pelo sinal.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "append (do inglês 'anexar') adiciona um novo item no final da lista.",
                        "Escrevemos lista.append(valor) para alterar a própria lista.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Adicionando uma nova tarefa ao fim de uma lista:",
                    ],
                    "exemplo": 'tarefas = ["lavar louça", "varrer sala"]\ntaref_nova = "regar plantas"\ntarefas.append(aref_nova)\nprint(tarefas)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use setores.append(...) com um texto e mostre a lista com print(setores).",
                    ],
                },
            ],
            "inicial": _ini_12_1,
            "verificar": _ver_12_1,
            "energia_final": _eng_12_1,
            "sucesso": "Novo setor anexado à rede! Energia: {energia}.",
            "dicas": [
                'Escreva algo como setores.append("Oeste").',
                "Lembre-se de colocar aspas se o nome for um texto.",
                "Exiba o resultado com print(setores).",
            ],
        },
        {
            "titulo": "Remover Item com pop() ou remove()",
            "objetivo": "Remova um item da lista setores com .pop() ou .remove(...) e exiba com print(setores).",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "Um trecho da lista setores precisa sair de operação temporária para manutenção.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "pop() remove o último item da lista (ou o índice informado), enquanto remove(valor) retira o item que corresponde àquele valor.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Retirando o último item de uma pilha de livros:",
                    ],
                    "exemplo": 'livros = ["Livro A", "Livro B", "Livro C"]\nlivros.pop()\nprint(livros)',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use setores.pop() ou setores.remove(...) e mostre com print(setores).",
                    ],
                },
            ],
            "inicial": _ini_12_2,
            "verificar": _ver_12_2,
            "energia_final": _eng_12_2,
            "sucesso": "Lista de setores ajustada! Energia: {energia}.",
            "dicas": [
                "Use setores.pop() sem argumentos para tirar o último elemento.",
                'Ou use setores.remove("Leste") para remover pelo nome.',
                "Exiba a lista final com print(setores).",
            ],
        },
    ],
}