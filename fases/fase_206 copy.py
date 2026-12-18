# -*- coding: utf-8 -*-
"""Fase 206 — Encadear limpeza, substituição e caixa alta em códigos."""


def _inicial_m1(ctx):
    return {"energia": ctx.get("energia", 0), "codigo": "  setor 05 norte  "}


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Limpe espaços nas bordas (.strip()), troque ' ' por '_' e deixe em maiúsculas (.upper()) exibindo com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "codigos": ["  rota 1 ", " rota 2  "],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Padronize cada item de codigos com .strip().replace(' ', '_').upper() e exiba a lista com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 206,
    "titulo": "Padronizador de Códigos",
    "conceito_logica": "Encadear métodos de string (.strip(), .replace(), .upper()) em sequência",
    "boas_vindas_aria": "Fase 206: encadear métodos de string transforma entradas soltas em identificadores limpos.",
    "missoes": [
        {
            "titulo": "Padronizar codigo com .strip(), .replace(' ', '_') e .upper()",
            "objetivo": "Use print(codigo.strip().replace(\" \", \"_\").upper()) para exibir o código limpo.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Como cada método de string retorna uma nova string, você pode encadear .strip().replace(\" \", \"_\").upper() na mesma expressão."]},
                {"titulo": "História e contexto", "paragrafos": ["Limpe codigo = \"  setor 05 norte  \" trocando espaços internos por \"_\" e convertendo para maiúsculas."]},
                {"titulo": "Exemplo neutro", "exemplo": 'raw = "  zona a  "\nprint(raw.strip().replace(" ", "_").upper())'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba codigo.strip().replace(\" \", \"_\").upper() usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Código padronizado com sucesso! Energia atual: {energia}.",
            "dicas": ["Escreva print(codigo.strip().replace(\" \", \"_\").upper())."],
        },
        {
            "titulo": "Padronizar todos os itens da lista codigos",
            "objetivo": "Use [c.strip().replace(\" \", \"_\").upper() for c in codigos] e exiba com print().",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Aplicar a cadeia de métodos de string em uma list comprehension padroniza toda a lista de uma vez."]},
                {"titulo": "História e contexto", "paragrafos": ["Padronize cada item de codigos = [\"  rota 1 \", \" rota 2  \"]."]},
                {"titulo": "Exemplo neutro", "exemplo": 'lista = ["  p 1 ", " p 2  "]\nprint([x.strip().replace(" ", "_").upper() for x in lista])'},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Padronize cada item de codigos e imprima a lista com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Lista de códigos padronizada! Energia atual: {energia}.",
            "dicas": ["Use [c.strip().replace(\" \", \"_\").upper() for c in codigos] dentro de print()."],
        },
    ],
}
