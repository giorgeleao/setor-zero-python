# -*- coding: utf-8 -*-
"""Fase 18: Organização dos Canais — ordenação e verificação de pertinência (in)."""
import ast


def _ini_18_1(ctx):
    return {"energia_base": ctx["energia"], "canais": [30, 10, 50, 20]}


def _ver_18_1(arvore, saida, env, ini):
    tem_sort_ou_sorted = any(
        (isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == "sorted")
        or (isinstance(no, ast.Call) and isinstance(no.func, ast.Attribute) and no.func.attr == "sort")
        for no in ast.walk(arvore)
    )
    if not tem_sort_ou_sorted:
        return "Ordene a lista canais usando sorted(canais) ou canais.sort()."
    if not saida.strip():
        return "Exiba a lista ordenada com print()."
    return None


def _eng_18_1(env, ini, saida):
    return ini["energia_base"] + 40


def _ini_18_2(ctx):
    return {"energia_base": ctx["energia"], "canais": [30, 10, 50, 20], "alvo": 20}


def _ver_18_2(arvore, saida, env, ini):
    tem_in = any(
        isinstance(no, ast.Compare)
        and any(isinstance(op, ast.In) for op in no.ops)
        for no in ast.walk(arvore)
    )
    if not tem_in:
        return "Verifique se alvo está em canais usando a palavra 'in' dentro de um if ou print()."
    if not saida.strip():
        return "Exiba uma resposta com print()."
    return None


def _eng_18_2(env, ini, saida):
    return ini["energia_base"] + 45


FASE = {
    "numero": 18,
    "titulo": "Organização dos Canais",
    "boas_vindas_aria": "Os canais de transmissão estão fora de ordem. Vamos ordenar e verificar se um canal específico está ativo.",
    "missoes": [
        {
            "titulo": "Ordenar Valores com sorted() ou .sort()",
            "objetivo": "Ordene canais ([30, 10, 50, 20]) e exiba o resultado com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A frequência dos canais chegou embaralhada em canais = [30, 10, 50, 20]. Ordenar ajuda na leitura do painel.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "sorted(lista) devolve uma nova lista em ordem crescente, enquanto lista.sort() ordena a própria lista.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Colocando números de camisetas em ordem crescente:",
                    ],
                    "exemplo": "camisas = [19, 7, 10, 4]\nprint(sorted(camisas))",
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Ordene canais usando sorted(canais) ou canais.sort() e exiba com print().",
                    ],
                },
            ],
            "inicial": _ini_18_1,
            "verificar": _ver_18_1,
            "energia_final": _eng_18_1,
            "sucesso": "Canais colocados em ordem! Energia: {energia}.",
            "dicas": [
                "Use print(sorted(canais)) ou chame canais.sort() e depois print(canais).",
                "Confira a grafia do nome canais.",
                "Não esqueça os parênteses.",
            ],
        },
        {
            "titulo": "Verificar Presença com in",
            "objetivo": "Use 'in' para verificar se alvo (20) está em canais e exiba com print().",
            "secoes": [
                {
                    "titulo": "História",
                    "paragrafos": [
                        "A ARIA quer confirmar rapidamente se o canal alvo (20) consta na lista canais.",
                    ],
                },
                {
                    "titulo": "O que vamos aprender",
                    "paragrafos": [
                        "Em Python, 'in' (do inglês 'em' ou 'dentro de') verifica se um item pertence a uma lista ou se um trecho está dentro de um texto.",
                    ],
                },
                {
                    "titulo": "Exemplo neutro",
                    "paragrafos": [
                        "Checando se um ingrediente está na lista de compras:",
                    ],
                    "exemplo": 'compras = ["arroz", "feijão", "azeite"]\nif "feijão" in compras:\n    print("Tem feijão na lista")',
                },
                {
                    "titulo": "Sua missão",
                    "destaque": True,
                    "paragrafos": [
                        "Use 'in' com alvo e canais e exiba uma mensagem com print().",
                    ],
                },
            ],
            "inicial": _ini_18_2,
            "verificar": _ver_18_2,
            "energia_final": _eng_18_2,
            "sucesso": "Verificação de canal concluída! Energia: {energia}.",
            "dicas": [
                "Escreva algo como if alvo in canais:.",
                "Indente o print(...) dentro do if.",
                "A variável alvo já contém 20.",
            ],
        },
    ],
}