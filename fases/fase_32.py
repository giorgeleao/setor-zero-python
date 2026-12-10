# -*- coding: utf-8 -*-
"""Fase 32 - Classificação de Triângulos."""
import ast


def _tem_if(arvore):
    return any(isinstance(no, ast.If) for no in ast.walk(arvore))


def _verificar_m1(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif / else para classificar os lados do triângulo."
    if saida.strip() != "EQUILATERO":
        return "Com lado1 = 5, lado2 = 5 e lado3 = 5, todos os lados são iguais: a saída deve ser EQUILATERO."
    return None


def _verificar_m2(arvore, saida, env, ini):
    if not _tem_if(arvore):
        return "Usa if / elif / else para verificar se é equilátero, isósceles ou escaleno."
    if saida.strip() != "ISOSCELES":
        return "Com a = 6, b = 6 e c = 4, há dois lados iguais: a saída deve ser ISOSCELES."
    return None


FASE = {
    "numero": 32,
    "titulo": "Geometria Estrutural",
    "boas_vindas_aria": "As torres e passarelas do Setor Zero usam estruturas triangulares. Vamos classificar os lados no código.",
    "missoes": [
        {
            "titulo": "Três Lados Iguais",
            "objetivo": 'Com lado1 = 5, lado2 = 5 e lado3 = 5: se todos os lados forem iguais exibe "EQUILATERO", elif dois lados forem iguais exibe "ISOSCELES", senão exibe "ESCALENO".',
            "secoes": [
                {
                    "titulo": "Tipos de triângulo pelos lados",
                    "paragrafos": [
                        "Equilátero: os três lados têm a mesma medida.",
                        "Isósceles: pelo menos dois lados têm a mesma medida. Escaleno: os três lados são diferentes.",
                    ],
                    "exemplo": 'x = 4\ny = 4\nz = 4\nif x == y and y == z:\n    print("EQUILATERO")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "lado1": 5, "lado2": 5, "lado3": 5},
            "verificar": _verificar_m1,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Estrutura triangular classificada como equilátera! Energia atual: {energia}.",
            "dicas": [
                "No if, verifica lado1 == lado2 and lado2 == lado3.",
                "No elif, testa se dois lados são iguais usando or.",
                'No else:, exibe "ESCALENO".',
            ],
        },
        {
            "titulo": "Dois Lados Iguais",
            "objetivo": 'Com a = 6, b = 6 e c = 4: se os três forem iguais exibe "EQUILATERO", elif dois forem iguais exibe "ISOSCELES", senão exibe "ESCALENO".',
            "secoes": [
                {
                    "titulo": "Testando pares com or",
                    "paragrafos": [
                        "Para dois lados iguais, podemos verificar a == b or a == c or b == c.",
                    ],
                    "exemplo": 'm = 3\nn = 5\no = 3\nif m == n or m == o or n == o:\n    print("ISOSCELES")',
                }
            ],
            "inicial": lambda ctx: {"energia": ctx["energia"], "a": 6, "b": 6, "c": 4},
            "verificar": _verificar_m2,
            "energia_final": lambda env, ini, saida: ini["energia"] + 35,
            "sucesso": "Estrutura isósceles validada no projeto! Energia atual: {energia}.",
            "dicas": [
                "Começa com if a == b and b == c:.",
                "Em seguida, usa elif com or para checar dois lados iguais.",
                'Termina com else: exibindo "ESCALENO".',
            ],
        },
    ],
}