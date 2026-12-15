# -*- coding: utf-8 -*-
"""Fase 73 — Normalizar textos combinando métodos de string."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "bruto": "  Setor   Central  "}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Normalize bruto usando .strip(), .split() e ' '.join(...) e exiba com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "  sz-02-ok  "}


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Limpe espaços e passe codigo para maiúsculas com .strip().upper() exibindo com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 73,
    "titulo": "Polimento de Strings",
    "conceito_logica": "Combinar .split() e ' '.join() para compactar espaços múltiplos em textos",
    "boas_vindas_aria": "Fase 73: .split() sem argumento separa por qualquer espaço em branco e limpa excessos.",
    "missoes": [
        {
            "titulo": "Compactar espaços múltiplos com .split() e ' '.join()",
            "objetivo": "Use \" \".join(bruto.split()) e exiba o texto limpo com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Chamar .split() sem argumentos divide por espaços e ignora vários espaços seguidos; ' '.join(...) junta com um espaço só."]},
                {"titulo": "História e contexto", "paragrafos": ["A string bruto = \"  Setor   Central  \" tem espaços irregulares."]},
                {"titulo": "Exemplo neutro", "exemplo": 'frase = "  ola    mundo  "\nprint(" ".join(frase.split()))'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Compacte os espaços de bruto com \" \".join(bruto.split()) e imprima com print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Espaços normalizados! Energia atual: {energia}.",
            "dicas": ["Use \" \".join(bruto.split()) dentro de print()."],
        },
        {
            "titulo": "Padronizar código em maiúsculas sem bordas",
            "objetivo": "Use print(codigo.strip().upper()) para remover bordas e converter em maiúsculas.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Métodos de string podem ser encadeados na ordem em que você quer transformar o texto."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize codigo = \"  sz-02-ok  \" para registro oficial."]},
                {"titulo": "Exemplo neutro", "exemplo": 'cod = "  ab-12  "\nprint(cod.strip().upper())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Use codigo.strip().upper() e exiba com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Código padronizado! Energia atual: {energia}.",
            "dicas": ["Encadeie .strip() e .upper() em codigo dentro de print()."],
        },
    ],
}