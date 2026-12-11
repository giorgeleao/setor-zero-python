# -*- coding: utf-8 -*-
"""Fase 22: Busca e Verificação com in — Capítulo 22 da reconstrução."""
import ast


def _tem_operador_in(arvore):
    return any(
        isinstance(no, ast.Compare) and any(isinstance(op, ast.In) for op in no.ops)
        for no in ast.walk(arvore)
    )


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_operador_in(arvore):
        return "Use o operador 'in' (ex.: item in lista) para verificar se algo está presente."
    if not saida.strip():
        return "Exiba o resultado da verificação usando print(...)."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_operador_in(arvore) or not _tem_if(arvore):
        return "Combine 'if' com o operador 'in' para reagir quando um item for encontrado ou não."
    if not saida.strip():
        return "Exiba uma mensagem no terminal informando o resultado da busca."
    return None


FASE = {
    "numero": 22,
    "titulo": "Busca e Verificação com in",
    "boas_vindas_aria": (
        "Capítulo 22 — Localizando Recursos: Em vez de escrever vários 'or' "
        "comparando um por um, o operador 'in' verifica de forma direta se um "
        "item pertence a uma lista ou se uma chave existe em um dicionário!"
    ),
    "regras_ast": [
        ["Operador in", "Use item in colecao para checar pertencimento ou presença."],
        ["if + in", "Na segunda missão, use if com in para tomar uma decisão."],
        ["Dados livres", "Crie sua própria lista ou dicionário e escolha os termos."],
    ],
    "missoes": [
        {
            "titulo": "Checando Presença na Rede",
            "objetivo": "Use o operador 'in' para verificar um item em uma lista (ou chave em dicionário) e exiba com print.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 115,
            "sucesso": (
                "Verificação com 'in' concluída! A rede checou a presença do item "
                "de forma limpa e direta. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie ativos = ["Radar", "Solar", "Filtro"] e teste "Solar" in ativos.',
                'Você pode fazer print("Solar" in ativos) ou guardar em uma variável e imprimir.',
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 1: O Radar Está Conectado?",
                    "paragrafos": [
                        "O centro de operações quer confirmar rapidamente se um determinado recurso já consta na lista de ativos.",
                        "ARIA explica: 'O operador in responde True ou False de forma imediata.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'ferramentas = ["chave", "multimetro"]\ntem_multimetro = "multimetro" in ferramentas\nprint(tem_multimetro)',
                },
            ],
        },
        {
            "titulo": "Resposta Condicional com if ... in ...",
            "objetivo": "Use 'if' com o operador 'in' para exibir mensagens conforme o item esteja ou não presente.",
            "inicial": lambda ctx: {},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini.get("energia", 0) + 120,
            "sucesso": (
                "Busca condicional ativa! O sistema reagiu de acordo com a "
                "presença do item na coleção. Energia atual: {energia}."
            ),
            "dicas": [
                'Crie rotas_ok = ["A", "B"] e use if "A" in rotas_ok: para exibir sua mensagem.',
                "Você também pode adicionar um else: para quando o item não estiver lá.",
            ],
            "secoes": [
                {
                    "titulo": "História • Cena 2: Despachando Apenas Para Setores Liberados",
                    "paragrafos": [
                        "Antes de liberar uma entrega, o sistema confere se o código do setor faz parte da lista de setores liberados.",
                        "ARIA orienta: 'Juntar if e in deixa a condição super legível.'",
                    ],
                },
                {
                    "titulo": "Exemplo sem spoiler",
                    "exemplo": 'liberados = ["Norte", "Leste"]\nalvo = "Norte"\nif alvo in liberados:\n    print("Destino liberado")\nelse:\n    print("Destino pendente")',
                },
            ],
        },
    ],
}