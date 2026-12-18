# -*- coding: utf-8 -*-
"""Fase 171 — Calcular diferenças par a par em listas sincronizadas com zip()."""


def _inicial_m1(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "antes": [100, 80, 60],
        "depois": [70, 65, 60],
    }


def _ver_m1(arvore, saida, env, ini):
    if not saida.strip():
        return "Calcule [a - d for a, d in zip(antes, depois)] e exiba a lista com print()."
    return None


def _ef_m1(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


def _inicial_m2(ctx):
    return {
        "energia": ctx.get("energia", 0),
        "antes": [100, 80, 60],
        "depois": [70, 65, 60],
    }


def _ver_m2(arvore, saida, env, ini):
    if not saida.strip():
        return "Exiba a soma total das diferenças (sum(a - d for a, d in zip(antes, depois))) com print()."
    return None


def _ef_m2(env, ini, saida):
    return int(ini.get("energia", 0)) + 10


FASE = {
    "numero": 171,
    "titulo": "Queda por Par",
    "conceito_logica": "Subtrair elementos correspondentes de duas listas com zip() e list comprehension",
    "boas_vindas_aria": "Fase 171: parear leituras de 'antes' e 'depois' com zip() mede a variação em cada ponto.",
    "missoes": [
        {
            "titulo": "Gerar lista de diferenças a - d com zip(antes, depois)",
            "objetivo": "Use print([a - d for a, d in zip(antes, depois)]) para exibir cada diferença.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Combinar zip(antes, depois) com a - d calcula a diferença posição por posição em uma nova lista."]},
                {"titulo": "História e contexto", "paragrafos": ["Compare antes = [100, 80, 60] com depois = [70, 65, 60] em cada posição."]},
                {"titulo": "Exemplo neutro", "exemplo": "ini = [50, 40]\nfim = [30, 35]\nprint([x - y for x, y in zip(ini, fim)])"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba [a - d for a, d in zip(antes, depois)] usando print()."]},
            ],
            "inicial": _inicial_m1,
            "verificar": _ver_m1,
            "energia_final": _ef_m1,
            "sucesso": "Diferenças par a par calculadas! Energia atual: {energia}.",
            "dicas": ["Escreva print([a - d for a, d in zip(antes, depois)])."],
        },
        {
            "titulo": "Somar todas as diferenças a - d com sum() e zip()",
            "objetivo": "Use print(sum(a - d for a, d in zip(antes, depois))) para exibir o total.",
            "secoes": [
                {"titulo": "O que você vai aprender", "paragrafos": ["Passar a expressão geradora direto para sum() soma todas as variações sem criar lista intermediária."]},
                {"titulo": "História e contexto", "paragrafos": ["Calcule a soma total das diferenças entre antes e depois."]},
                {"titulo": "Exemplo neutro", "exemplo": "ini = [50, 40]\nfim = [30, 35]\nprint(sum(x - y for x, y in zip(ini, fim)))"},
                {"titulo": "Sua missão", "destaque": True, "paragrafos": ["Exiba sum(a - d for a, d in zip(antes, depois)) com print()."]},
            ],
            "inicial": _inicial_m2,
            "verificar": _ver_m2,
            "energia_final": _ef_m2,
            "sucesso": "Soma das diferenças exibida! Energia atual: {energia}.",
            "dicas": ["Escreva print(sum(a - d for a, d in zip(antes, depois)))."],
        },
    ],
}
