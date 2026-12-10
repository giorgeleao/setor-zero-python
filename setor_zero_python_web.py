# -*- coding: utf-8 -*-
"""Setor Zero - servidor web local com módulos de fases, trilha e evolução da cidade.
Salvo em: E:\\Projetos\\setor_zero_python\\setor_zero_python_web.py
Execução: python setor_zero_python_web.py   ->   http://localhost:8080
"""
import ast
import importlib.util
import json
import re
import socket
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST, PORTA = "0.0.0.0", 8080
BASE_DIR = Path(__file__).parent
PASTA_FASES = BASE_DIR / "fases"
ARQUIVO_SAVE = BASE_DIR / "progresso_setor_zero.json"

LIMITE_CODIGO = 500      # caracteres
LIMITE_CORPO = 4096      # bytes
LIMITE_NUMERO = 10 ** 12
LIMITE_TEXTO = 1000
LIMITE_PASSOS_LOOP = 200

CATALOGO_ESTRUTURAS = [
    "Postes de Luz Neon",
    "Gerador Solar",
    "Torre de Dados",
    "Relé de Transmissão",
    "Estação Térmica",
    "Setor Residencial Norte",
    "Parque de Energia",
    "Centro de Dados",
    "Via Expressa Neon",
    "Núcleo Metropolitano",
]

TRAVA = threading.Lock()
TENTATIVAS = {"chave": "", "quantidade": 0}  # contador de dicas em memória


# ---------- Carregamento automático de fases (fases/fase_XX.py) ----------
def _extrair_ordem_arquivo(caminho):
    m = re.search(r"(\d+)", caminho.stem)
    return (int(m.group(1)) if m else 999999, caminho.name)


def carregar_fases():
    """Carrega módulos fase_*.py da pasta fases/ sem exigir alterar o servidor."""
    PASTA_FASES.mkdir(parents=True, exist_ok=True)
    arquivos = sorted(PASTA_FASES.glob("fase_*.py"), key=_extrair_ordem_arquivo)
    fases_carregadas = []
    for idx_arq, caminho in enumerate(arquivos, start=1):
        nome_modulo = f"setor_zero_fase_{caminho.stem}_{idx_arq}"
        spec = importlib.util.spec_from_file_location(nome_modulo, caminho)
        if not spec or not spec.loader:
            continue
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        fase_raw = getattr(modulo, "FASE", None)
        if not isinstance(fase_raw, dict) or not fase_raw.get("missoes"):
            continue
        fase = dict(fase_raw)
        fase["numero"] = int(fase.get("numero", idx_arq))
        fase["titulo"] = str(fase.get("titulo", f"Fase {fase['numero']}"))
        fase["boas_vindas_aria"] = str(
            fase.get(
                "boas_vindas_aria",
                "Bem-vindo ao Setor Zero! Tudo o que construíres fica na cidade enquanto ela cresce rumo a uma metrópole.",
            )
        )
        fases_carregadas.append(fase)
    fases_carregadas.sort(key=lambda f: f["numero"])
    return fases_carregadas


FASES = carregar_fases()


def _total_missoes_geral():
    return sum(len(f["missoes"]) for f in FASES)


def _proximo_numero_fase(num_atual):
    for idx, f in enumerate(FASES):
        if f["numero"] == num_atual and idx + 1 < len(FASES):
            return FASES[idx + 1]["numero"]
    return None


# ---------- Estado e gravação em JSON ----------
def novo_estado():
    return {
        "nivel": 1,
        "energia": 0,
        "missoes_concluidas": 0,
        "melhorias_totais": 0,
        "estruturas": [],
        "introducao_vista": False,
        "fase_desbloqueada": 1,
        "fases_concluidas": [],
        "fase_selecionada": 1,
        "progresso_por_fase": {},
    }


def _normalizar_estado(estado):
    numeros_validos = [f["numero"] for f in FASES] or [1]
    primeira_fase = numeros_validos[0]

    concluidas = sorted({
        int(x) for x in estado.get("fases_concluidas", [])
        if isinstance(x, int) and not isinstance(x, bool) and x in numeros_validos
    })

    prog_raw = estado.get("progresso_por_fase", {})
    prog_limpo = {}
    for fase in FASES:
        f_num = int(fase["numero"])
        chave_f = str(f_num)
        qtd_m = len(fase["missoes"])
        item = prog_raw.get(chave_f, {}) if isinstance(prog_raw, dict) else {}
        mc = item.get("missoes_concluidas", 0) if isinstance(item, dict) else 0
        if not isinstance(mc, int) or isinstance(mc, bool):
            mc = 0
        mc = max(0, min(qtd_m, mc))
        if f_num in concluidas and mc < qtd_m:
            mc = qtd_m
        elif qtd_m > 0 and mc >= qtd_m and f_num not in concluidas:
            concluidas.append(f_num)
            concluidas = sorted(set(concluidas))
        en = item.get("energia", estado.get("energia", 0)) if isinstance(item, dict) else estado.get("energia", 0)
        if isinstance(en, bool) or not isinstance(en, (int, float)):
            en = 0
        prog_limpo[chave_f] = {"missoes_concluidas": mc, "energia": en}

    desbloq_raw = estado.get("fase_desbloqueada", primeira_fase)
    if isinstance(desbloq_raw, bool) or not isinstance(desbloq_raw, int):
        desbloq = primeira_fase
    else:
        desbloq = max(primeira_fase, min(max(numeros_validos), desbloq_raw))

    for f_c in concluidas:
        prox = _proximo_numero_fase(f_c)
        if prox is not None:
            desbloq = max(desbloq, prox)

    if desbloq not in numeros_validos:
        desbloq = primeira_fase

    sel_raw = estado.get("fase_selecionada", desbloq)
    if isinstance(sel_raw, bool) or not isinstance(sel_raw, int) or sel_raw not in numeros_validos:
        sel = desbloq
    else:
        sel = sel_raw

    mc_total = min(_total_missoes_geral(), max(0, int(estado.get("missoes_concluidas", 0))))
    melhorias = estado.get("melhorias_totais", mc_total)
    if isinstance(melhorias, bool) or not isinstance(melhorias, (int, float)):
        melhorias = mc_total
    melhorias = max(0, int(melhorias), mc_total)

    qtd_estr = min(len(CATALOGO_ESTRUTURAS), melhorias)
    estado["fase_desbloqueada"] = desbloq
    estado["fases_concluidas"] = concluidas
    estado["fase_selecionada"] = sel
    estado["progresso_por_fase"] = prog_limpo
    estado["missoes_concluidas"] = mc_total
    estado["melhorias_totais"] = melhorias
    estado["nivel"] = melhorias + 1
    estado["estruturas"] = CATALOGO_ESTRUTURAS[:qtd_estr]
    return estado


def carregar():
    estado = novo_estado()
    try:
        dados = json.loads(ARQUIVO_SAVE.read_text(encoding="utf-8"))
        for chave, padrao in estado.items():
            if chave in dados and isinstance(dados[chave], type(padrao)):
                estado[chave] = dados[chave]
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        pass
    return _normalizar_estado(estado)


def salvar(estado):
    _normalizar_estado(estado)
    try:
        ARQUIVO_SAVE.parent.mkdir(parents=True, exist_ok=True)
        ARQUIVO_SAVE.write_text(json.dumps(estado, ensure_ascii=False, indent=2), encoding="utf-8")
        return True
    except OSError:
        return False


# ---------- Avaliador seguro (não usa exec nem eval) ----------
class ErroJogo(Exception):
    """Erro com mensagem curta e, quando possível, a linha do código."""

    def __init__(self, mensagem, linha=None):
        super().__init__(mensagem)
        self.linha = linha


def valor_numerico(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _comparar(esq, op, dire):
    if isinstance(op, ast.Eq):
        return esq == dire
    if isinstance(op, ast.NotEq):
        return esq != dire
    if isinstance(op, ast.Lt):
        if valor_numerico(esq) and valor_numerico(dire):
            return esq < dire
        raise ErroJogo("Usa < apenas para comparar números.")
    if isinstance(op, ast.LtE):
        if valor_numerico(esq) and valor_numerico(dire):
            return esq <= dire
        raise ErroJogo("Usa <= apenas para comparar números.")
    if isinstance(op, ast.Gt):
        if valor_numerico(esq) and valor_numerico(dire):
            return esq > dire
        raise ErroJogo("Usa > apenas para comparar números.")
    if isinstance(op, ast.GtE):
        if valor_numerico(esq) and valor_numerico(dire):
            return esq >= dire
        raise ErroJogo("Usa >= apenas para comparar números.")
    raise ErroJogo("Este tipo de comparação não é permitido nesta fase.")


def avaliar(no, env):
    if isinstance(no, ast.Constant):
        if isinstance(no.value, bool) or not isinstance(no.value, (int, float, str)):
            raise ErroJogo("Usa apenas números ou textos entre aspas.")
        return no.value
    if isinstance(no, ast.Name):
        if no.id not in env:
            raise ErroJogo(f"O nome '{no.id}' ainda não existe. Confere como foi escrito.")
        return env[no.id]
    if isinstance(no, ast.UnaryOp):
        v = avaliar(no.operand, env)
        if isinstance(no.op, ast.USub):
            if not valor_numerico(v):
                raise ErroJogo("Sinal negativo só funciona com números.")
            return -v
        if isinstance(no.op, ast.UAdd):
            if not valor_numerico(v):
                raise ErroJogo("Sinal positivo só funciona com números.")
            return v
        if isinstance(no.op, ast.Not):
            return not bool(v)
        raise ErroJogo("Operador não permitido nesta fase.")
    if isinstance(no, ast.BoolOp):
        if isinstance(no.op, ast.And):
            for item in no.values:
                if not bool(avaliar(item, env)):
                    return False
            return True
        if isinstance(no.op, ast.Or):
            for item in no.values:
                if bool(avaliar(item, env)):
                    return True
            return False
        raise ErroJogo("Operador lógico não permitido nesta fase.")
    if isinstance(no, ast.Compare):
        esq = avaliar(no.left, env)
        for op, comp in zip(no.ops, no.comparators):
            dire = avaliar(comp, env)
            if not _comparar(esq, op, dire):
                return False
            esq = dire
        return True
    if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id == "range":
        if no.keywords or not (1 <= len(no.args) <= 3):
            raise ErroJogo("Usa range(fim) ou range(inicio, fim).")
        partes = [avaliar(a, env) for a in no.args]
        if not all(isinstance(p, int) and not isinstance(p, bool) for p in partes):
            raise ErroJogo("Os valores dentro de range() devem ser números inteiros.")
        if any(abs(p) > LIMITE_PASSOS_LOOP for p in partes):
            raise ErroJogo(f"Usa um limite de até {LIMITE_PASSOS_LOOP} repetições nesta fase.")
        return list(range(*partes))
    if isinstance(no, ast.BinOp):
        esq, dire = avaliar(no.left, env), avaliar(no.right, env)
        op = no.op
        if isinstance(op, ast.Add) and isinstance(esq, str) and isinstance(dire, str):
            resultado = esq + dire
        elif isinstance(op, ast.Mult) and isinstance(esq, str) and isinstance(dire, int) and not isinstance(dire, bool):
            if dire > LIMITE_TEXTO:
                raise ErroJogo("Repetição grande demais para esta fase.")
            resultado = esq * dire
        elif valor_numerico(esq) and valor_numerico(dire):
            try:
                if isinstance(op, ast.Add):
                    resultado = esq + dire
                elif isinstance(op, ast.Sub):
                    resultado = esq - dire
                elif isinstance(op, ast.Mult):
                    resultado = esq * dire
                elif isinstance(op, ast.Div):
                    resultado = esq / dire
                elif isinstance(op, ast.FloorDiv):
                    resultado = esq // dire
                elif isinstance(op, ast.Mod):
                    resultado = esq % dire
                else:
                    raise ErroJogo("Esta operação ainda não está disponível. Usa + - * / // ou %.")
            except ZeroDivisionError:
                raise ErroJogo("Não é possível dividir por zero.")
        else:
            raise ErroJogo("Não é possível misturar texto e número nesta conta.")
        if isinstance(resultado, (int, float)) and abs(resultado) > LIMITE_NUMERO:
            raise ErroJogo("O número ficou grande demais para esta fase.")
        return resultado
    raise ErroJogo("Este tipo de expressão ainda não é permitido nesta fase.")


class _RetornoFuncao(Exception):
    def __init__(self, valor):
        super().__init__()
        self.valor = valor


def _executar_bloco(instrucoes, env, saida, funcoes):
    for instrucao in instrucoes:
        try:
            if (
                isinstance(instrucao, ast.Assign)
                and len(instrucao.targets) == 1
                and isinstance(instrucao.targets[0], ast.Name)
            ):
                env[instrucao.targets[0].id] = avaliar(instrucao.value, env)
            elif isinstance(instrucao, ast.AugAssign) and isinstance(instrucao.target, ast.Name):
                nome_var = instrucao.target.id
                if nome_var not in env:
                    raise ErroJogo(f"A variável '{nome_var}' precisa existir antes de ser atualizada.")
                atual = env[nome_var]
                parcela = avaliar(instrucao.value, env)
                if isinstance(instrucao.op, ast.Add):
                    if isinstance(atual, str) and isinstance(parcela, str):
                        env[nome_var] = atual + parcela
                    elif valor_numerico(atual) and valor_numerico(parcela):
                        env[nome_var] = atual + parcela
                    else:
                        raise ErroJogo("Tipos incompatíveis ao somar na variável.")
                elif isinstance(instrucao.op, ast.Sub) and valor_numerico(atual) and valor_numerico(parcela):
                    env[nome_var] = atual - parcela
                else:
                    raise ErroJogo("Operação de atualização não permitida nesta fase.")
            elif (
                isinstance(instrucao, ast.Expr)
                and isinstance(instrucao.value, ast.Call)
                and isinstance(instrucao.value.func, ast.Name)
                and instrucao.value.func.id == "print"
            ):
                if instrucao.value.keywords:
                    raise ErroJogo("Nesta fase, o print não usa opções extras.")
                saida.append(" ".join(str(avaliar(a, env)) for a in instrucao.value.args))
            elif isinstance(instrucao, ast.If):
                if bool(avaliar(instrucao.test, env)):
                    _executar_bloco(instrucao.body, env, saida, funcoes)
                elif instrucao.orelse:
                    _executar_bloco(instrucao.orelse, env, saida, funcoes)
            elif isinstance(instrucao, ast.For):
                if not isinstance(instrucao.target, ast.Name):
                    raise ErroJogo("Usa um nome simples após o for.")
                iteravel = avaliar(instrucao.iter, env)
                if not isinstance(iteravel, list):
                    raise ErroJogo("Usa range(...) após o for.")
                passos = 0
                for item in iteravel:
                    passos += 1
                    if passos > LIMITE_PASSOS_LOOP:
                        raise ErroJogo("O laço ultrapassou o limite de repetições da fase.")
                    env[instrucao.target.id] = item
                    _executar_bloco(instrucao.body, env, saida, funcoes)
            elif isinstance(instrucao, ast.While):
                passos = 0
                while bool(avaliar(instrucao.test, env)):
                    passos += 1
                    if passos > LIMITE_PASSOS_LOOP:
                        raise ErroJogo("O laço while repetiu demais. Confere a condição de paragem.")
                    _executar_bloco(instrucao.body, env, saida, funcoes)
            elif isinstance(instrucao, ast.FunctionDef):
                if instrucao.args.args or instrucao.args.vararg or instrucao.args.kwarg:
                    raise ErroJogo("Nesta fase, cria a função sem parâmetros: def nome():")
                funcoes[instrucao.name] = instrucao.body
            elif (
                isinstance(instrucao, ast.Expr)
                and isinstance(instrucao.value, ast.Call)
                and isinstance(instrucao.value.func, ast.Name)
            ):
                nome_fn = instrucao.value.func.id
                if nome_fn not in funcoes:
                    raise ErroJogo(f"O comando ou função '{nome_fn}' não existe.")
                try:
                    _executar_bloco(funcoes[nome_fn], env, saida, funcoes)
                except _RetornoFuncao as ret:
                    env["resultado"] = ret.valor
            elif isinstance(instrucao, ast.Return):
                val = avaliar(instrucao.value, env) if instrucao.value is not None else None
                raise _RetornoFuncao(val)
            else:
                raise ErroJogo("Instrução não permitida nesta fase.")
        except ErroJogo as erro:
            if erro.linha is None:
                erro.linha = instrucao.lineno
            raise


def executar(codigo, env_inicial):
    """Executa instruções seguras do jogo em AST e retorna (saida, env, arvore)."""
    try:
        arvore = ast.parse(codigo)
    except SyntaxError as erro:
        raise ErroJogo("Erro de escrita. Confere parênteses, aspas, dois-pontos e indentação.", erro.lineno)
    env, saida, funcoes = dict(env_inicial), [], {}
    try:
        _executar_bloco(arvore.body, env, saida, funcoes)
    except _RetornoFuncao:
        raise ErroJogo("Usa return apenas dentro de uma função def.")
    return "\n".join(saida), env, arvore


# ---------- Conteúdo: introdução e navegação nas fases ----------
INTRODUCAO = {
    "titulo": "Introdução: o que é programar?",
    "secoes": [
        {
            "titulo": "Programar",
            "paragrafos": [
                "Programar é escrever instruções claras para o computador executar, uma de cada vez, na ordem em que aparecem.",
                "O computador não adivinha o que queres dizer. Ele faz exatamente o que está escrito, como uma receita: se faltar um passo ou houver um passo confuso, o resultado muda.",
            ],
        },
        {
            "titulo": "O que é Python",
            "paragrafos": [
                "Python é uma linguagem de programação, ou seja, um conjunto de palavras e regras que o computador entende.",
                "Muitas palavras do Python vêm do inglês. Por isso, sempre que surgir um termo novo, será traduzido e explicado.",
            ],
        },
        {
            "titulo": "Onde o código é escrito e executado",
            "itens": [
                ["Editor", "É o lugar onde o código é escrito. Neste jogo, a caixa de código na lateral direita faz o papel de editor."],
                ["Terminal", "É uma janela de texto onde se dão comandos ao computador. Foi nele que este jogo foi iniciado."],
                ["Executar", "No terminal, o comando python seguido do nome do ficheiro executa um programa. O computador lê o ficheiro de cima para baixo."],
            ],
        },
        {
            "titulo": "Trilha de fases, cidade e reinício",
            "itens": [
                ["Trilha de fases", "Ao concluir uma fase, a próxima é desbloqueada automaticamente na trilha."],
                ["Evolução da cidade", "As estruturas e a energia construídas ficam na cidade e crescem até formar uma metrópole."],
                ["Reiniciar fase", "Recomeça apenas a fase atual e zera as dicas dela, mantendo as melhorias já conquistadas."],
                ["Reiniciar jogo", "Apaga todo o progresso guardado e volta o Setor Zero do início."],
            ],
        },
        {
            "titulo": "Como estudar",
            "paragrafos": [
                "Lê a mensagem de erro com calma, muda uma coisa de cada vez e tenta novamente. Não existe limite de tentativas e nada é perdido ao errar.",
            ],
        },
    ],
}


def preencher(obj, valores):
    if isinstance(obj, str):
        for chave, valor in valores.items():
            obj = obj.replace("{" + chave + "}", str(valor))
        return obj
    if isinstance(obj, (list, tuple)):
        return [preencher(x, valores) for x in obj]
    if isinstance(obj, dict):
        return {k: preencher(v, valores) for k, v in obj.items()}
    return obj


def _buscar_fase_por_numero(numero_fase):
    for idx, f in enumerate(FASES):
        if f["numero"] == numero_fase:
            return idx, f
    return (0, FASES[0]) if FASES else (-1, None)


def _estado_para_missao(estado, fase, pf):
    return {
        "energia": estado.get("energia", 0),
        "melhorias_totais": estado.get("melhorias_totais", 0),
        "nivel": estado.get("nivel", 1),
        "missoes_concluidas": pf.get("missoes_concluidas", 0),
    }


def dados_missao(estado):
    if not FASES:
        return None
    _, fase = _buscar_fase_por_numero(estado["fase_selecionada"])
    if not fase:
        return None
    f_num = fase["numero"]
    pf = estado["progresso_por_fase"].get(str(f_num), {"missoes_concluidas": 0, "energia": estado["energia"]})
    m_idx = pf["missoes_concluidas"]
    missoes = fase["missoes"]
    if m_idx >= len(missoes):
        return None
    m = missoes[m_idx]
    ctx = _estado_para_missao(estado, fase, pf)
    valores = {"energia": ctx["energia"]}
    return preencher(
        {
            "fase_numero": f_num,
            "fase_titulo": fase["titulo"],
            "numero": m_idx + 1,
            "total": len(missoes),
            "titulo": m["titulo"],
            "objetivo": m["objetivo"],
            "briefing": {
                "titulo": f"Fase {f_num} — Missão {m_idx + 1}: {m['titulo']}",
                "secoes": m["secoes"],
            },
        },
        valores,
    )


def resumo_trilha(estado):
    itens = []
    for f in FASES:
        f_num = f["numero"]
        concluida = f_num in estado["fases_concluidas"]
        desbloqueada = f_num <= estado["fase_desbloqueada"] or concluida
        itens.append({
            "numero": f_num,
            "titulo": f["titulo"],
            "boas_vindas_aria": f["boas_vindas_aria"],
            "desbloqueada": desbloqueada,
            "concluida": concluida,
            "selecionada": f_num == estado["fase_selecionada"],
        })
    return itens


def resposta_estado(estado, **extra):
    return {
        "estado": estado,
        "missao": dados_missao(estado),
        "trilha": resumo_trilha(estado),
        "total_fases": len(FASES),
        **extra,
    }


def enviar_codigo(codigo):
    estado = carregar()
    if not FASES:
        return resposta_estado(estado, ok=False, mensagem="Nenhuma fase encontrada na pasta fases/.")
    _, fase = _buscar_fase_por_numero(estado["fase_selecionada"])
    f_num = fase["numero"]
    chave_pf = str(f_num)
    pf = estado["progresso_por_fase"].setdefault(chave_pf, {"missoes_concluidas": 0, "energia": estado["energia"]})
    m_idx = pf["missoes_concluidas"]
    missoes = fase["missoes"]

    if m_idx >= len(missoes):
        return resposta_estado(estado, ok=True, mensagem=f"Todas as missões da Fase {f_num} já foram concluídas.")

    chave_dica = f"{f_num}:{m_idx}"
    if TENTATIVAS["chave"] != chave_dica:
        TENTATIVAS.update(chave=chave_dica, quantidade=0)

    missao = missoes[m_idx]
    ctx = _estado_para_missao(estado, fase, pf)
    ini = missao["inicial"](ctx)
    saida, linha = "", None
    try:
        saida, env, arvore = executar(codigo, ini)
        motivo = missao["verificar"](arvore, saida, env, ini)
    except ErroJogo as erro:
        motivo, linha = str(erro), erro.linha

    if motivo is None:
        energia_calculada = missao["energia_final"](env, ini, saida)
        if isinstance(energia_calculada, bool) or not isinstance(energia_calculada, (int, float)):
            energia_nova = estado["energia"] + 20
        else:
            energia_nova = max(0, int(energia_calculada))

        pf["missoes_concluidas"] = m_idx + 1
        pf["energia"] = energia_nova
        estado["energia"] = energia_nova
        estado["melhorias_totais"] = int(estado.get("melhorias_totais", 0)) + 1

        fase_agora_concluida = pf["missoes_concluidas"] >= len(missoes)
        prox_num = None
        if fase_agora_concluida:
            if f_num not in estado["fases_concluidas"]:
                estado["fases_concluidas"].append(f_num)
                estado["fases_concluidas"] = sorted(set(estado["fases_concluidas"]))
            prox_num = _proximo_numero_fase(f_num)
            if prox_num is not None:
                estado["fase_desbloqueada"] = max(estado["fase_desbloqueada"], prox_num)
                estado["progresso_por_fase"].setdefault(
                    str(prox_num), {"missoes_concluidas": 0, "energia": energia_nova}
                )
                estado["fase_selecionada"] = prox_num

        total_mc = 0
        for f in FASES:
            num_item = f["numero"]
            item_pf = estado["progresso_por_fase"].get(str(num_item), {"missoes_concluidas": 0})
            if num_item in estado["fases_concluidas"]:
                total_mc += len(f["missoes"])
            elif num_item == estado["fase_selecionada"]:
                total_mc += item_pf["missoes_concluidas"]
        estado["missoes_concluidas"] = max(estado["missoes_concluidas"], total_mc)

        _normalizar_estado(estado)
        salvar(estado)
        TENTATIVAS.update(chave=f"{f_num}:{pf['missoes_concluidas']}", quantidade=0)
        return resposta_estado(
            estado,
            ok=True,
            saida=saida,
            fase_concluida=fase_agora_concluida,
            fase_concluida_numero=f_num if fase_agora_concluida else None,
            proxima_fase_numero=prox_num if fase_agora_concluida else None,
            mensagem=preencher(missao["sucesso"], {"energia": energia_nova}),
        )

    dicas = missao["dicas"]
    numero = min(TENTATIVAS["quantidade"] + 1, len(dicas))
    TENTATIVAS["quantidade"] += 1
    return resposta_estado(
        estado,
        ok=False,
        saida=saida,
        mensagem=motivo,
        linha=linha,
        dica=f"Dica {numero} de {len(dicas)}: {dicas[numero - 1]}",
    )


def selecionar_fase(num_fase):
    estado = carregar()
    desbloqueadas = {item["numero"] for item in resumo_trilha(estado) if item["desbloqueada"]}
    if num_fase not in desbloqueadas:
        return None
    estado["fase_selecionada"] = num_fase
    estado["progresso_por_fase"].setdefault(str(num_fase), {"missoes_concluidas": 0, "energia": estado["energia"]})
    salvar(estado)
    TENTATIVAS.update(chave="", quantidade=0)
    return resposta_estado(estado, ok=True, mensagem=f"Fase {num_fase} selecionada na trilha.")


def reiniciar_fase_atual():
    estado = carregar()
    f_num = estado["fase_selecionada"]
    estado["progresso_por_fase"][str(f_num)] = {"missoes_concluidas": 0, "energia": estado["energia"]}
    if f_num in estado["fases_concluidas"]:
        estado["fases_concluidas"] = [x for x in estado["fases_concluidas"] if x != f_num]
    salvar(estado)
    TENTATIVAS.update(chave="", quantidade=0)
    return resposta_estado(estado, ok=True, mensagem=f"Fase {f_num} reiniciada. As melhorias e outras fases foram mantidas.")


def reiniciar_jogo_inteiro():
    manter_intro = carregar().get("introducao_vista", False)
    estado = novo_estado()
    estado["introducao_vista"] = manter_intro
    salvar(estado)
    TENTATIVAS.update(chave="", quantidade=0)
    return resposta_estado(estado, ok=True, mensagem="Todo o progresso do jogo foi reiniciado.")


# ---------- Página HTML ----------
PAGINA = r"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Setor Zero</title>
<style>
:root{--fundo:#07060f;--painel:#120f26;--borda:#2b2160;--ciano:#19f0ff;--rosa:#ff2bd6;--verde:#5dff9b;--ambar:#ffb23f;--texto:#e8e6ff}
*{box-sizing:border-box}
html,body{height:100%;margin:0;overflow:hidden;background:var(--fundo);color:var(--texto);font-family:Segoe UI,Arial,sans-serif}
#app{display:grid;grid-template-columns:1fr clamp(330px,33vw,450px);height:100vh}
#app.modo_trilha{grid-template-columns:1fr}
#principal{display:grid;grid-template-rows:1fr auto;min-width:0;min-height:0}
#mapa{position:relative;min-height:0;background:#05030d}
#cidade{position:absolute;inset:0;width:100%;height:100%;display:block}
#app.modo_trilha #cidade,#app.modo_trilha .hud,#app.modo_trilha #chip,#app.modo_trilha #lateral{display:none}
.hud{position:absolute;top:10px;left:10px;width:210px;background:#120f26dd;border:1px solid var(--ciano);border-radius:8px;padding:8px 10px;font-size:.8rem;box-shadow:0 0 12px #19f0ff44;z-index:2}
.hud .titulo{color:var(--ciano);font-weight:700;letter-spacing:2px;margin-bottom:4px}
.linha{display:flex;justify-content:space-between;margin:2px 0}.linha b{color:var(--ciano)}
.barra{height:6px;background:#05030d;border:1px solid var(--borda);margin:2px 0 4px}.barra div{height:100%;width:0;background:linear-gradient(90deg,var(--ciano),var(--verde));transition:width 1s}
#lista{display:flex;flex-wrap:wrap;gap:4px;max-height:56px;overflow-y:auto}#lista span{background:#0b3a2a;color:var(--verde);border:1px solid var(--verde);border-radius:4px;padding:1px 5px;font-size:.68rem}
#chip{position:absolute;top:10px;right:10px;background:#120f26dd;border:1px solid var(--rosa);color:var(--rosa);border-radius:8px;padding:5px 10px;font-size:.8rem;cursor:pointer;z-index:2}

/* Ambiente inicial cyberpunk com trilha */
#trilha_tela{position:absolute;inset:0;z-index:4;display:none;flex-direction:column;justify-content:space-between;padding:22px 28px;overflow:hidden;
 background:
  linear-gradient(90deg,#19f0ff14 1px,transparent 1px) 0 0/36px 36px,
  linear-gradient(#ff2bd612 1px,transparent 1px) 0 0/36px 36px,
  radial-gradient(circle at 75% 18%,#ff2bd626,transparent 42%),
  radial-gradient(circle at 22% 24%,#19f0ff24,transparent 46%),
  linear-gradient(180deg,#080516 0%,#120a2c 55%,#06040f 100%)}
#app.modo_trilha #trilha_tela{display:flex}
.cyber_topo{display:flex;align-items:center;justify-content:space-between;gap:14px;border-bottom:1px solid #2e2368;padding-bottom:12px}
.cyber_marca h1{margin:0;font-size:1.45rem;letter-spacing:3px;color:var(--ciano);text-shadow:0 0 14px #19f0ff55}
.cyber_marca span{display:block;font-size:.78rem;color:var(--rosa);letter-spacing:1.5px;margin-top:2px}
.cyber_acoes{display:flex;gap:8px;flex-wrap:wrap}
.trilha_palco{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;min-height:0;padding:10px 0}
.trilha_rotulo{font-size:.82rem;letter-spacing:2px;text-transform:uppercase;color:#b9b4f2;background:#120f26cc;border:1px solid #2f246b;padding:5px 14px;border-radius:999px}
.trilha_caminho{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:14px;max-width:900px;max-height:46vh;overflow-y:auto;padding:10px}
.no_trilha{position:relative;width:166px;min-height:110px;background:#120e29d9;border:2px solid #352878;border-radius:14px;padding:12px;display:flex;flex-direction:column;justify-content:space-between;cursor:pointer;transition:transform .16s,border-color .16s,box-shadow .16s;text-align:center}
.no_trilha:hover:not(:disabled){transform:translateY(-4px);border-color:var(--ciano);box-shadow:0 0 18px #19f0ff3b}
.no_trilha.concluida{border-color:var(--verde);background:#0b2622d9}
.no_trilha.atual{border-color:var(--rosa);box-shadow:0 0 16px #ff2bd647}
.no_trilha:disabled{opacity:.4;cursor:not-allowed}
.no_num{font-size:1.02rem;font-weight:800;color:var(--ciano);letter-spacing:1px}
.no_titulo{font-size:.86rem;font-weight:700;color:var(--texto);line-height:1.25}
.no_status{align-self:center;font-size:.68rem;font-weight:700;padding:2px 8px;border-radius:999px;border:1px solid currentColor}
.no_trilha.concluida .no_status{color:var(--verde)}
.no_trilha.atual .no_status{color:var(--rosa)}
.no_trilha:not(.concluida):not(.atual) .no_status{color:var(--ciano)}
.cyber_rodape_info{display:flex;align-items:center;justify-content:space-between;font-size:.76rem;color:#9d98d4;border-top:1px solid #241b54;padding-top:10px}

#aria{height:152px;display:flex;align-items:flex-end;gap:16px;padding:8px 16px;background:#0d0a1f;border-top:2px solid var(--borda)}
#app.modo_trilha #aria{height:172px;background:#0b071c;border-top-color:var(--ciano)}
#avatar{width:92px;height:112px;flex:none;border-radius:10px;border:1px solid #35297a;background:#090617;box-shadow:0 0 14px #19f0ff22;animation:flutua 3s ease-in-out infinite}
#app.modo_trilha #avatar{width:106px;height:128px}
#avatar.fala{animation:fala .35s ease-in-out 4}
@keyframes flutua{50%{transform:translateY(-3px)}}@keyframes fala{50%{transform:translateY(-7px)}}
#caixa_balao{position:relative;flex:1;margin-bottom:10px;min-width:0}
#caixa_balao::before{content:"";position:absolute;left:-10px;bottom:18px;border-style:solid;border-width:8px 10px 8px 0;border-color:transparent var(--ciano) transparent transparent}
#balao{max-height:128px;overflow:auto;background:#1a1438;border:2px solid var(--ciano);border-radius:10px;padding:10px 14px;font-size:.96rem;line-height:1.4}
#balao b{color:var(--rosa);display:block;font-size:.75rem;letter-spacing:1px;margin-bottom:2px}

/* Lateral direita: painel superior de informações + conversa + editor */
#lateral{display:flex;flex-direction:column;min-height:0;background:var(--painel);border-left:2px solid var(--borda)}
.lateral_topo{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 12px;border-bottom:1px solid var(--borda);flex:none}
.lateral_topo h2{margin:0;font-size:.8rem;color:var(--rosa);text-transform:uppercase;letter-spacing:1px}
#painel_info{flex:0 0 auto;max-height:46vh;overflow-y:auto;padding:10px 12px;background:#171233;border-bottom:2px solid var(--ciano)}
#painel_info.oculto{display:none}
#painel_info h3{margin:0 0 6px;color:var(--ciano);font-size:.92rem}
#painel_info h4{margin:10px 0 3px;color:var(--rosa);font-size:.78rem;text-transform:uppercase;letter-spacing:1px}
#painel_info p{margin:3px 0;font-size:.82rem;line-height:1.38}
#painel_info dl{margin:4px 0}
#painel_info dt{color:var(--verde);font-weight:700;font-size:.8rem;margin-top:4px}
#painel_info dd{margin:0 0 0 10px;font-size:.79rem;line-height:1.32}
#painel_info pre{margin:5px 0;background:#05040d;border:1px solid var(--borda);border-radius:6px;padding:6px 8px;color:var(--verde);font:12.5px Consolas,monospace;white-space:pre-wrap}
#painel_info_acoes{margin-top:10px;display:flex;justify-content:flex-end}

#historico{flex:1;min-height:70px;overflow-y:auto;padding:8px 10px}
.msg{margin:6px 0;padding:6px 9px;border-radius:6px;font-size:.84rem;line-height:1.35;white-space:pre-wrap;border-left:4px solid var(--ciano);background:#1a1438}
.msg b{display:block;font-size:.7rem;letter-spacing:1px;margin-bottom:2px}
.msg.voce{border-color:#6c6aa8;font-family:Consolas,monospace;background:#0d0a1f;color:#b9b6e8}
.msg.saida{border-color:var(--verde);font-family:Consolas,monospace;background:#0b2a1e}
.msg.dica{border-color:var(--ambar)}.msg.acerto{border-color:var(--verde);background:#0b2a1e}
.msg.erro{border:2px solid #ff4d6d;background:#3a1020;color:#ffd6dd}.msg.erro b{color:#ff8fa3}
#editor{flex:none;padding:8px 10px 10px;border-top:2px solid var(--borda);background:#0d0a1f}
#editor label{font-size:.75rem;color:var(--ciano);letter-spacing:1px}
#codigo{display:block;width:100%;height:64px;margin:4px 0 6px;resize:none;background:#05040d;color:var(--verde);border:1px solid var(--ciano);border-radius:6px;padding:6px 8px;font:14px Consolas,monospace}
#codigo.erro{border-color:#ff4d6d;box-shadow:0 0 8px #ff4d6d;animation:tremer .25s 2}
@keyframes tremer{25%{transform:translateX(-3px)}75%{transform:translateX(3px)}}
.botoes{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.btn{background:var(--ciano);color:#001018;border:0;border-radius:6px;padding:7px 8px;font-weight:700;font-size:.76rem;cursor:pointer}
.btn.sec{background:transparent;color:var(--ciano);border:1px solid var(--ciano)}.btn.aviso{background:transparent;color:var(--rosa);border:1px solid var(--rosa)}
.btn.verde_btn{background:var(--verde);color:#04180d}
.btn:disabled{opacity:.4;cursor:default}

/* Card central da ARIA ao concluir fase */
#conclusao_fase{position:fixed;inset:0;background:#04030cd0;display:flex;align-items:center;justify-content:center;z-index:12;padding:16px}
#conclusao_fase.oculto{display:none}
.cartao_conclusao{background:linear-gradient(180deg,#171236 0%,#100c26 100%);border:2px solid var(--verde);border-radius:16px;max-width:480px;width:100%;padding:22px 24px;box-shadow:0 0 32px #5dff9b3d,0 0 24px #19f0ff26;text-align:center}
.aria_conclusao_palco{display:flex;flex-direction:column;align-items:center;gap:6px;margin-bottom:10px}
#avatar_conclusao{width:112px;height:136px;border-radius:12px;border:2px solid var(--ciano);background:#090617;box-shadow:0 0 18px #19f0ff44}
.aria_conclusao_nome{font-size:.75rem;font-weight:800;letter-spacing:2px;color:var(--rosa);text-transform:uppercase}
.cartao_conclusao h3{margin:0 0 8px;color:var(--verde);font-size:1.15rem;letter-spacing:1px}
.cartao_conclusao p{margin:0 0 16px;font-size:.92rem;line-height:1.45;color:var(--texto)}
.conclusao_botoes{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
</style></head><body>
<div id="app" class="modo_trilha">
 <div id="principal">
  <div id="mapa">
   <canvas id="cidade" aria-label="Mapa do Setor 0"></canvas>
   <div class="hud">
    <div id="hud_titulo" class="titulo">SETOR 0</div>
    <div class="linha"><span>Nível</span><b id="nivel">1</b></div>
    <div class="linha"><span>Energia</span><b id="energia">0</b></div><div class="barra"><div id="barra"></div></div>
    <div class="linha"><span>Estruturas Ativas</span><b id="qtd">0</b></div><div id="lista"></div>
   </div>
   <button id="chip" type="button" title="Voltar para a trilha de fases"></button>
   <section id="trilha_tela" aria-label="Trilha inicial do Setor Zero">
    <div class="cyber_topo">
     <div class="cyber_marca">
      <h1>SETOR ZERO</h1>
      <span>REDE DE RECONSTRUÇÃO • PYTHON</span>
     </div>
     <div class="cyber_acoes">
      <button id="trilha_som" class="btn sec" type="button">Som: Ligado</button>
      <button id="trilha_intro" class="btn sec" type="button">Introdução ao jogo</button>
      <button id="trilha_reiniciar_jogo" class="btn aviso" type="button">Reiniciar jogo</button>
     </div>
    </div>
    <div class="trilha_palco">
     <div class="trilha_rotulo">Seleciona uma fase para entrar</div>
     <div id="trilha_lista" class="trilha_caminho"></div>
    </div>
    <div class="cyber_rodape_info">
     <span id="trilha_progresso_info"></span>
     <span>Melhorias da cidade permanecem ao trocar de fase</span>
    </div>
   </section>
  </div>
  <div id="aria">
   <canvas id="avatar" width="128" height="156" aria-label="ARIA, guia do Setor 0"></canvas>
   <div id="caixa_balao"><div id="balao"><b>ARIA</b><span id="balao_texto"></span></div></div>
  </div>
 </div>
 <aside id="lateral">
  <div class="lateral_topo">
   <h2>Conversa e erros</h2>
   <button id="som_btn" class="btn sec" type="button">Som: Ligado</button>
  </div>
  <section id="painel_info" class="oculto" aria-label="Informações da missão ou introdução">
   <div id="painel_info_conteudo"></div>
   <div id="painel_info_acoes">
    <button id="painel_info_ok" class="btn" type="button">Começar a missão</button>
   </div>
  </section>
  <div id="historico"></div>
  <div id="editor">
   <label for="codigo">CÓDIGO PYTHON</label>
   <textarea id="codigo" spellcheck="false" autocomplete="off" placeholder="Escreve o teu código aqui"></textarea>
   <div class="botoes">
    <button id="enviar" class="btn" type="button">Enviar código</button>
    <button id="trilha_btn" class="btn sec" type="button">Trilha de fases</button>
    <button id="historia" class="btn sec" type="button">Rever história</button>
    <button id="intro" class="btn sec" type="button">Introdução</button>
    <button id="reiniciar_fase" class="btn aviso" type="button">Reiniciar fase</button>
    <button id="reiniciar_jogo" class="btn aviso" type="button">Reiniciar jogo</button>
   </div>
  </div>
 </aside>
</div>
<div id="conclusao_fase" class="oculto" role="dialog" aria-modal="true" aria-labelledby="conclusao_titulo">
 <div class="cartao_conclusao">
  <div class="aria_conclusao_palco">
   <canvas id="avatar_conclusao" width="128" height="156" aria-label="ARIA celebrando a conclusão da fase"></canvas>
   <span class="aria_conclusao_nome">ARIA • SETOR ZERO</span>
  </div>
  <h3 id="conclusao_titulo">PARABÉNS!</h3>
  <p id="conclusao_texto"></p>
  <div class="conclusao_botoes">
   <button id="btn_proxima_fase" class="btn verde_btn" type="button">Ir para a próxima fase</button>
   <button id="btn_ir_trilha" class="btn sec" type="button">Ir para a trilha</button>
  </div>
 </div>
</div>
<script>
"use strict";
const $=id=>document.getElementById(id);
const W=320,H=200,OX=160,OY=54,HW=15.5,HH=7.75,N=8,GT=5;
const cv=$("cidade"),ctx=cv.getContext("2d");

function ajustarCanvasCidade(){
 const caixa=$("mapa");
 const rect=caixa.getBoundingClientRect();
 const dpr=Math.min(2,window.devicePixelRatio||1);
 const cw=Math.max(320,Math.round(rect.width*dpr));
 const ch=Math.max(200,Math.round(rect.height*dpr));
 if(cv.width!==cw||cv.height!==ch){cv.width=cw;cv.height=ch}
 const escala=Math.min(cw/W,ch/H);
 const offX=(cw-W*escala)*0.5;
 const offY=(ch-H*escala)*0.5;
 ctx.setTransform(escala,0,0,escala,offX,offY)}

window.addEventListener("resize",ajustarCanvasCidade);

/* ---------- Efeitos sonoros robóticos e música cyberpunk longa (32 passos) na trilha ---------- */
let somAtivo=true;
try{const salvo=localStorage.getItem("setor_zero_som");if(salvo==="0")somAtivo=false}catch(e){}
let audioCtx=null;
let trilhaMusicaTimer=null,trilhaPasso=0;
const BAIXO_CYBER=[
 110,0,110,130.81, 146.83,0,130.81,98,
 87.31,0,87.31,98, 110,0,98,82.41,
 110,0,130.81,146.83, 164.81,0,146.83,130.81,
 98,0,87.31,98, 110,0,98,73.42
];
const MELODIA_CYBER=[
 440,0,523.25,0, 587.33,659.25,587.33,0,
 392,0,440,0, 523.25,440,392,0,
 440,523.25,659.25,0, 783.99,659.25,587.33,523.25,
 440,0,392,440, 523.25,0,440,0
];

function obterAudio(){
 if(!somAtivo)return null;
 const Ctx=window.AudioContext||window.webkitAudioContext;
 if(!Ctx)return null;
 if(!audioCtx)audioCtx=new Ctx();
 if(audioCtx.state==="suspended"){audioCtx.resume().catch(()=>{})}
 return audioCtx}

function tocarTom(freq,fimFreq,duracao,tipo,ganho,atraso){
 if(!freq)return;
 const ac=obterAudio();if(!ac)return;
 const inicio=ac.currentTime+(atraso||0);
 const osc=ac.createOscillator();
 const g=ac.createGain();
 osc.type=tipo||"square";
 osc.frequency.setValueAtTime(freq,inicio);
 if(fimFreq)osc.frequency.exponentialRampToValueAtTime(Math.max(30,fimFreq),inicio+duracao);
 g.gain.setValueAtTime(0.0001,inicio);
 g.gain.linearRampToValueAtTime(ganho||0.04,inicio+0.015);
 g.gain.exponentialRampToValueAtTime(0.0001,inicio+duracao);
 osc.connect(g);g.connect(ac.destination);
 osc.start(inicio);osc.stop(inicio+duracao+0.02)}

function tocarPassoTrilha(){
 if(!somAtivo||!naTrilha)return;
 const ac=obterAudio();if(!ac)return;
 const idx=trilhaPasso%BAIXO_CYBER.length;
 const grave=BAIXO_CYBER[idx];
 const nota=MELODIA_CYBER[idx];
 if(grave){tocarTom(grave,grave*0.98,0.28,"sawtooth",0.011,0)}
 if(nota){tocarTom(nota,nota,0.22,"triangle",0.009,0.02)}
 if(idx%4===0){tocarTom(65.41,40,0.11,"sine",0.018,0)}
 trilhaPasso++}

function atualizarMusicaTrilha(){
 if(trilhaMusicaTimer){clearInterval(trilhaMusicaTimer);trilhaMusicaTimer=null}
 if(somAtivo&&naTrilha){
  tocarPassoTrilha();
  trilhaMusicaTimer=setInterval(tocarPassoTrilha,320)}}

const som={
 clique(){tocarTom(540,660,0.05,"triangle",0.03,0)},
 enviar(){tocarTom(320,520,0.08,"square",0.025,0);tocarTom(520,760,0.07,"triangle",0.025,0.06)},
 erro(){
  tocarTom(190,115,0.16,"sawtooth",0.045,0);
  tocarTom(145,85,0.20,"sawtooth",0.045,0.12)},
 acerto(){
  tocarTom(440,587,0.09,"triangle",0.04,0);
  tocarTom(587,880,0.14,"triangle",0.045,0.09)},
 faseConcluida(){
  tocarTom(523,523,0.10,"triangle",0.045,0);
  tocarTom(659,659,0.10,"triangle",0.045,0.10);
  tocarTom(784,1046,0.22,"triangle",0.05,0.20)}
};

function atualizarBotaoSom(){
 const rotulo=somAtivo?"Som: Ligado":"Som: Desligado";
 $("som_btn").textContent=rotulo;$("trilha_som").textContent=rotulo}

function alternarSom(){
 somAtivo=!somAtivo;
 try{localStorage.setItem("setor_zero_som",somAtivo?"1":"0")}catch(e){}
 atualizarBotaoSom();
 atualizarMusicaTrilha();
 if(somAtivo)som.clique()}

$("som_btn").onclick=alternarSom;
$("trilha_som").onclick=alternarSom;
atualizarBotaoSom();

/* ---------- Cidade isométrica em camadas ---------- */
const MAPA=[
 "gggrrggg",
 "gggrrggg",
 "gggrrggg",
 "rrrrrrrr",
 "gggrrggg",
 "ppgrrggg",
 "ppgrrggg",
 "gggrrggg"
];
const TOPOS={g:["#283052","#2d365c"],p:["#1c474a","#205254"],r:["#39365e","#413d6b"]};
const LADOS={g:["#1b213d","#13182e"],p:["#123136","#0c2329"],r:["#252142","#191630"]};
const CONTORNO="#070512";

const ESTRUTURAS_MAPA=[
 {gx:2,gy:2,tipo:"poste",req:1},
 {gx:5,gy:2,tipo:"poste",req:1},
 {gx:2,gy:5,tipo:"poste",req:2},
 {gx:5,gy:5,tipo:"poste",req:2},
 {gx:1,gy:5,tipo:"painel",req:2},
 {gx:1,gy:6,tipo:"painel",req:3},
 {gx:6,gy:1,tipo:"predio",h:28,estilo:0,req:3},
 {gx:1,gy:1,tipo:"predio",h:34,estilo:1,req:4},
 {gx:6,gy:6,tipo:"predio",h:24,estilo:2,req:4},
 {gx:1,gy:2,tipo:"predio",h:22,estilo:0,req:5},
 {gx:6,gy:2,tipo:"predio",h:30,estilo:1,req:5},
 {gx:2,gy:6,tipo:"predio",h:26,estilo:2,req:6},
 {gx:5,gy:6,tipo:"predio",h:22,estilo:0,req:6},
 {gx:2,gy:1,tipo:"predio",h:38,estilo:1,req:7},
 {gx:5,gy:1,tipo:"predio",h:32,estilo:2,req:7},
 {gx:3,gy:3,tipo:"torre_central",req:8},
 {gx:0,gy:0,tipo:"arvore",req:1},
 {gx:7,gy:0,tipo:"arvore",req:2},
 {gx:0,gy:7,tipo:"arvore",req:3},
 {gx:7,gy:7,tipo:"arvore",req:4}
];

const ESTILOS_PRED=[
 {top:"#493b8a",esq:"#2c235c",dir:"#1c1640",luz:"#ff70e0"},
 {top:"#384e8c",esq:"#22315e",dir:"#151f40",luz:"#38e8ff"},
 {top:"#55387d",esq:"#352154",dir:"#221438",luz:"#ff88e6"}
];

const FAIXAS=["#06040f","#080514","#0b071c","#0e0924","#110c2d","#150f36","#191240","#1d154a"];
const ESTRELAS=[];
let sem=13;
for(let i=0;i<44;i++){
 sem=(sem*73+19)%997;
 ESTRELAS.push([sem%W,(sem*7)%86,0.7+(sem%5)*0.3])
}

let estagio=0,luz=0,SA=0.5;
const cache={};
function S(h){
 const k=h+SA.toFixed(2);
 if(cache[k])return cache[k];
 const n=parseInt(h.slice(1),16),r=n>>16,g=(n>>8)&255,b=n&255;
 const m=(c,d)=>Math.round(c*(1-SA)+d*SA);
 return cache[k]="rgb("+m(r,5)+","+m(g,3)+","+m(b,18)+")"
}
function R(x,y,w,h,c){ctx.fillStyle=c;ctx.fillRect(x,y,w,h)}

function tracoLosango(cx,cy,hw,hh){
 ctx.beginPath();
 ctx.moveTo(cx,cy-hh);
 ctx.lineTo(cx+hw,cy);
 ctx.lineTo(cx,cy+hh);
 ctx.lineTo(cx-hw,cy);
 ctx.closePath()
}

function diamante(cx,cy,hw,hh,c){
 tracoLosango(cx,cy,hw,hh);
 ctx.fillStyle=c;
 ctx.fill()
}

function bloco(cx,cy,hw,hh,h,top,esq,dir){
 const ty=cy-h;
 ctx.beginPath();
 ctx.moveTo(cx-hw,ty);
 ctx.lineTo(cx,ty+hh);
 ctx.lineTo(cx,cy+hh);
 ctx.lineTo(cx-hw,cy);
 ctx.closePath();
 ctx.fillStyle=esq;
 ctx.fill();

 ctx.beginPath();
 ctx.moveTo(cx,ty+hh);
 ctx.lineTo(cx+hw,ty);
 ctx.lineTo(cx+hw,cy);
 ctx.lineTo(cx,cy+hh);
 ctx.closePath();
 ctx.fillStyle=dir;
 ctx.fill();

 diamante(cx,ty,hw,hh,top);

 ctx.strokeStyle=CONTORNO;
 ctx.lineWidth=0.95;
 tracoLosango(cx,ty,hw,hh);
 ctx.stroke();

 ctx.beginPath();
 ctx.moveTo(cx-hw,ty);
 ctx.lineTo(cx-hw,cy);
 ctx.lineTo(cx,cy+hh);
 ctx.lineTo(cx+hw,cy);
 ctx.lineTo(cx+hw,ty);
 ctx.moveTo(cx,ty+hh);
 ctx.lineTo(cx,cy+hh);
 ctx.stroke()
}

function desenharBaseSubterranea(t){
 const prof=15;
 const cxEsq=OX-N*HW,cyEsq=OY+N*HH-GT;
 const cxDir=OX+N*HW,cyDir=OY+N*HH-GT;
 const cxFrente=OX,cyFrente=OY+2*N*HH-GT;

 ctx.beginPath();
 ctx.moveTo(cxEsq,cyEsq);
 ctx.lineTo(cxFrente,cyFrente);
 ctx.lineTo(cxFrente,cyFrente+prof);
 ctx.lineTo(cxEsq,cyEsq+prof);
 ctx.closePath();
 ctx.fillStyle="#151936";
 ctx.fill();

 ctx.beginPath();
 ctx.moveTo(cxFrente,cyFrente);
 ctx.lineTo(cxDir,cyDir);
 ctx.lineTo(cxDir,cyDir+prof);
 ctx.lineTo(cxFrente,cyFrente+prof);
 ctx.closePath();
 ctx.fillStyle="#0d1026";
 ctx.fill();

 ctx.strokeStyle=CONTORNO;
 ctx.lineWidth=1;
 ctx.beginPath();
 ctx.moveTo(cxEsq,cyEsq);
 ctx.lineTo(cxEsq,cyEsq+prof);
 ctx.lineTo(cxFrente,cyFrente+prof);
 ctx.lineTo(cxDir,cyDir+prof);
 ctx.lineTo(cxDir,cyDir);
 ctx.moveTo(cxFrente,cyFrente);
 ctx.lineTo(cxFrente,cyFrente+prof);
 ctx.stroke();

 const pulso=0.45+0.35*Math.sin(t*2.4);
 ctx.save();
 ctx.strokeStyle="rgba(43,232,255,"+(0.35+pulso*0.4)+")";
 ctx.lineWidth=0.85;
 ctx.beginPath();
 ctx.moveTo(cxEsq+14,cyEsq+8);
 ctx.lineTo(cxEsq+32,cyEsq+16);
 ctx.lineTo(cxEsq+32,cyEsq+21);
 ctx.moveTo(cxEsq+62,cyEsq+28);
 ctx.lineTo(cxEsq+84,cyEsq+38);
 ctx.moveTo(cxFrente+26,cyFrente+11);
 ctx.lineTo(cxFrente+54,cyFrente-2);
 ctx.lineTo(cxFrente+54,cyFrente+4);
 ctx.stroke();

 ctx.strokeStyle="rgba(93,255,155,"+(0.3+pulso*0.35)+")";
 ctx.beginPath();
 ctx.moveTo(cxFrente-28,cyFrente+10);
 ctx.lineTo(cxFrente-52,cyFrente-1);
 ctx.lineTo(cxFrente-68,cyFrente+6);
 ctx.stroke();
 ctx.restore()
}

function fundo(t){
 FAIXAS.forEach((c,i)=>R(0,i*H/8,W,H/8+0.5,c));
 const grad=ctx.createRadialGradient(160,112,10,160,112,135);
 grad.addColorStop(0,"rgba(72,46,165,0.22)");
 grad.addColorStop(0.55,"rgba(28,88,145,0.10)");
 grad.addColorStop(1,"rgba(6,4,15,0)");
 ctx.fillStyle=grad;
 ctx.fillRect(0,0,W,H);

 ESTRELAS.forEach(([x,y,f])=>{
  ctx.globalAlpha=0.22+0.48*Math.abs(Math.sin(t*f+x));
  R(x,y,1.1,1.1,"#e6f5ff")
 });
 ctx.globalAlpha=1
}

function tile(gx,gy,cx,cy){
 const tp=MAPA[gy][gx],par=(gx+gy)%2;
 bloco(cx,cy,HW,HH,GT,S(TOPOS[tp][par]),S(LADOS[tp][0]),S(LADOS[tp][1]));
 if(tp==="r"){
  ctx.strokeStyle=luz>0.15?"rgba(235,242,255,0.55)":"rgba(150,155,195,0.25)";
  ctx.lineWidth=0.65;
  if(gx===3||gx===4){
   ctx.beginPath();
   ctx.moveTo(cx,cy-GT-2);
   ctx.lineTo(cx,cy-GT+2);
   ctx.stroke()
  }
  if(gy===3){
   ctx.beginPath();
   ctx.moveTo(cx-4,cy-GT);
   ctx.lineTo(cx+4,cy-GT);
   ctx.stroke()
  }
 }
}

function desenharCarro(cx,cy,cor,direcao){
 R(cx-3.2,cy-2.2,6.4,2.8,"rgba(0,0,0,0.35)");
 R(cx-3,cy-3.5,6,2.4,cor);
 R(cx-1.8,cy-4.7,3.6,1.5,"#9beeff");
 ctx.strokeStyle=CONTORNO;
 ctx.lineWidth=0.6;
 ctx.strokeRect(cx-3,cy-3.5,6,2.4);
 if(direcao){R(cx+2.4,cy-2.8,1,1,"#fff3a1")}
 else{R(cx-3.4,cy-2.8,1,1,"#ff4d88")}
}

function desenharPredio(cx,cy,h,estilo){
 const pal=ESTILOS_PRED[estilo%ESTILOS_PRED.length];
 const hw=10.5,hh=5.25;
 bloco(cx,cy,hw,hh,h,S(pal.top),S(pal.esq),S(pal.dir));

 const ty=cy-h;
 for(let y=ty+4;y<cy-2;y+=5.2){
  for(let k=0;k<2;k++){
   const dx=3.2+k*4.2;
   const o=dx*hh/hw;
   const xEsq=cx-hw+dx;
   const yEsq=ty+o+y-ty;
   if(((Math.round(y)+k+estilo)%3)!==0){
    R(xEsq,yEsq,2.1,2.3,luz>0.12?pal.luz:"#5b4b99")
   }
   const xDir=cx+dx;
   const yDir=ty+hh-o+y-ty;
   if(((Math.round(y)+k*2+estilo)%4)!==0){
    R(xDir,yDir,2.1,2.3,luz>0.12?"#4be8ff":"#425285")
   }
  }
 }

 R(cx-0.4,ty-6,0.8,6,"#8fd8ff");
 R(cx-1,ty-7,2,1.5,"#ff4fd8")
}

function desenharTorreCentral(cx,cy,t){
 const b=cy-GT;
 bloco(cx,b,13,6.5,24,S("#463996"),S("#271e5c"),S("#191240"));
 bloco(cx,b-24,9.5,4.75,26,S("#5646b8"),S("#312575"),S("#201752"));
 ctx.beginPath();
 ctx.moveTo(cx-6.5,b-50);
 ctx.lineTo(cx,b-68);
 ctx.lineTo(cx+6.5,b-50);
 ctx.closePath();
 ctx.fillStyle="#2be8ff";
 ctx.fill();
 ctx.strokeStyle=CONTORNO;
 ctx.lineWidth=0.9;
 ctx.stroke();

 R(cx-0.5,b-77,1,9,"#9cf6ff");
 R(cx-0.6,b-50,1.2,50,"#38e8ff");
 for(let y=b-44;y<b-4;y+=6){
  R(cx-7,y,2,2,"#ff6be0");
  R(cx+5,y,2,2,"#38e8ff")
 }

 const pulso=0.14+0.08*Math.sin(t*3);
 ctx.save();
 ctx.globalAlpha=pulso;
 ctx.fillStyle="#2be8ff";
 ctx.beginPath();
 ctx.arc(cx,b-56,18,0,Math.PI*2);
 ctx.fill();
 ctx.restore()
}

function desenharEntidade(item,cx,cy,t){
 const b=cy-GT;
 if(item.tipo==="poste"){
  R(cx-0.4,b-13,0.8,13,"#9da6d6");
  R(cx-1.5,b-14.5,3,1.8,"#ff6be0");
  ctx.save();
  ctx.globalAlpha=0.16;
  ctx.fillStyle="#ff6be0";
  ctx.beginPath();
  ctx.arc(cx,b-13.5,6.5,0,Math.PI*2);
  ctx.fill();
  ctx.restore()
 }else if(item.tipo==="painel"){
  bloco(cx,b,10.5,5.25,3.5,S("#1a75b8"),S("#0e4169"),S("#092b47"));
  R(cx-6.5,b-3.5,13,1,"#4ceeff")
 }else if(item.tipo==="predio"){
  desenharPredio(cx,b,item.h,item.estilo)
 }else if(item.tipo==="torre_central"){
  desenharTorreCentral(cx,b,t)
 }else if(item.tipo==="arvore"){
  R(cx-0.5,b-4,1,4,"#594330");
  ctx.fillStyle="#28b87a";
  ctx.beginPath();
  ctx.arc(cx,b-6.5,3.8,0,Math.PI*2);
  ctx.fill();
  ctx.strokeStyle=CONTORNO;
  ctx.lineWidth=0.7;
  ctx.stroke()
 }
}

function cena(t){
 ajustarCanvasCidade();
 fundo(t);
 desenharBaseSubterranea(t);

 const entidadesPorCelula={};
 ESTRUTURAS_MAPA.forEach(item=>{
  if(estagio>=item.req){
   entidadesPorCelula[item.gx*10+item.gy]=item
  }
 });

 for(let d=0;d<=2*N-2;d++){
  for(let gx=0;gx<N;gx++){
   const gy=d-gx;
   if(gy<0||gy>=N)continue;
   const cx=OX+(gx-gy)*HW;
   const cy=OY+(gx+gy)*HH;
   tile(gx,gy,cx,cy);

   if(estagio>=2&&gy===3&&(gx===1||gx===4||gx===6)){
    const desloc=((t*16+gx*18)%24)-12;
    desenharCarro(cx+desloc,cy-GT+1,gx===4?"#ffb838":"#ff5ec4",true)
   }
   if(estagio>=3&&gx===3&&(gy===2||gy===5)){
    const desloc=((t*14+gy*19)%20)-10;
    desenharCarro(cx+desloc*0.7,cy-GT+desloc*0.35,"#42e8ff",false)
   }

   const ent=entidadesPorCelula[gx*10+gy];
   if(ent)desenharEntidade(ent,cx,cy,t)
  }
 }
 ctx.setTransform(1,0,0,1,0,0)
}

let ultimo=0;
function quadro(ms){
 const t=ms/1000,dt=Math.min(0.05,(ms-ultimo)/1000);
 ultimo=ms;
 const alvoLuz=Math.min(1,0.2+estagio*0.1);
 luz+=(alvoLuz-luz)*Math.min(1,dt*1.6);
 SA=0.5*(1-luz);
 cena(t);
 requestAnimationFrame(quadro)
}
requestAnimationFrame(quadro);

/* ---------- Retrato da personagem ARIA ---------- */
function desenharRetratoAria(canvasEl){
 const c=canvasEl.getContext("2d");
 const w=canvasEl.width,h=canvasEl.height;
 c.clearRect(0,0,w,h);

 const bg=c.createLinearGradient(0,0,0,h);
 bg.addColorStop(0,"#09061a");
 bg.addColorStop(0.55,"#170f38");
 bg.addColorStop(1,"#0a071c");
 c.fillStyle=bg;
 c.fillRect(0,0,w,h);

 const aura=c.createRadialGradient(w*0.5,h*0.42,8,w*0.5,h*0.45,62);
 aura.addColorStop(0,"rgba(43,232,255,0.22)");
 aura.addColorStop(0.55,"rgba(255,56,214,0.14)");
 aura.addColorStop(1,"rgba(10,7,28,0)");
 c.fillStyle=aura;
 c.fillRect(0,0,w,h);

 /* Cabelo traseiro magenta */
 c.fillStyle="#b5165a";
 c.beginPath();
 c.roundRect(30,18,68,58,24);
 c.fill();

 /* Jaqueta e gola cyberpunk */
 c.fillStyle="#18123d";
 c.strokeStyle="#2be8ff";
 c.lineWidth=1.8;
 c.beginPath();
 c.moveTo(22,156);
 c.lineTo(28,104);
 c.lineTo(48,92);
 c.lineTo(80,92);
 c.lineTo(100,104);
 c.lineTo(106,156);
 c.closePath();
 c.fill();
 c.stroke();

 /* Gola alta iluminada */
 c.fillStyle="#221954";
 c.strokeStyle="#ff4fd8";
 c.lineWidth=1.6;
 c.beginPath();
 c.moveTo(42,96);
 c.lineTo(38,76);
 c.lineTo(52,82);
 c.lineTo(76,82);
 c.lineTo(90,76);
 c.lineTo(86,96);
 c.closePath();
 c.fill();
 c.stroke();

 /* Detalhes em ciano e rosa na jaqueta */
 c.strokeStyle="#2be8ff";
 c.lineWidth=1.6;
 c.beginPath();
 c.moveTo(34,114);
 c.lineTo(52,102);
 c.moveTo(94,114);
 c.lineTo(76,102);
 c.stroke();

 c.strokeStyle="#ff4fd8";
 c.lineWidth=1.4;
 c.beginPath();
 c.moveTo(31,128);
 c.lineTo(46,118);
 c.moveTo(97,128);
 c.lineTo(82,118);
 c.stroke();

 /* Pescoço e coleira tecnológica */
 c.fillStyle="#eab88e";
 c.fillRect(54,76,20,16);
 c.fillStyle="#140f30";
 c.strokeStyle="#2be8ff";
 c.lineWidth=1.4;
 c.fillRect(52,84,24,8);
 c.strokeRect(52,84,24,8);

 /* Rosto */
 c.fillStyle="#f3c59c";
 c.strokeStyle="#120d26";
 c.lineWidth=1.5;
 c.beginPath();
 c.roundRect(41,34,46,50,20);
 c.fill();
 c.stroke();

 /* Sobrancelhas e sorriso amigável */
 c.strokeStyle="#2a1638";
 c.lineWidth=2.2;
 c.beginPath();
 c.moveTo(47,50);
 c.lineTo(58,48);
 c.moveTo(70,48);
 c.lineTo(81,50);
 c.stroke();

 c.strokeStyle="#a8385a";
 c.lineWidth=2;
 c.beginPath();
 c.arc(64,71,7,0.18*Math.PI,0.82*Math.PI);
 c.stroke();

 /* Visor ciano translúcido */
 c.fillStyle="rgba(43,232,255,0.24)";
 c.strokeStyle="#2be8ff";
 c.lineWidth=2;
 c.beginPath();
 c.roundRect(44,51,40,16,6);
 c.fill();
 c.stroke();

 /* Olhos por trás do visor */
 c.fillStyle="#0d1b36";
 c.fillRect(50,56,7,5);
 c.fillRect(71,56,7,5);
 c.fillStyle="#ffffff";
 c.fillRect(51,57,2.5,2.5);
 c.fillRect(72,57,2.5,2.5);

 /* Mechas frontais do cabelo magenta */
 c.fillStyle="#ff38d6";
 c.beginPath();
 c.moveTo(38,44);
 c.quadraticCurveTo(56,14,88,42);
 c.quadraticCurveTo(74,34,58,36);
 c.quadraticCurveTo(46,38,38,44);
 c.closePath();
 c.fill();

 c.fillStyle="#ff8ce8";
 c.beginPath();
 c.moveTo(45,35);
 c.quadraticCurveTo(64,20,82,36);
 c.quadraticCurveTo(66,30,45,35);
 c.closePath();
 c.fill();

 /* Presilha neon lateral */
 c.fillStyle="#2be8ff";
 c.fillRect(83,38,9,3);
 c.fillRect(85,43,7,2.5)
}

(function(){
 desenharRetratoAria($("avatar"));
 desenharRetratoAria($("avatar_conclusao"));
})();

/* ---------- Interface, painel lateral superior, card de fase e trilha ---------- */
let dados=null,trava=false,naTrilha=true,aoFecharPainel=null,proximaFasePendente=null;

function msg(tipo,texto,titulo){const d=document.createElement("div");d.className="msg "+tipo;
 if(titulo){const b=document.createElement("b");b.textContent=titulo;d.appendChild(b)}
 d.appendChild(document.createTextNode(texto));const h=$("historico");h.appendChild(d);h.scrollTop=h.scrollHeight}

function aria(texto,registrar){$("balao_texto").textContent=texto;const a=$("avatar");a.classList.remove("fala");void a.offsetWidth;a.classList.add("fala");
 if(registrar!==false)msg("aria",texto,"ARIA")}

function fecharPainelInfo(){
 $("painel_info").classList.add("oculto");
 const cb=aoFecharPainel;
 aoFecharPainel=null;
 if(cb)cb()}

function abrirPainelInfo(conf,rotulo,aoFechar){
 const box=$("painel_info_conteudo");box.textContent="";
 const h=document.createElement("h3");h.textContent=conf.titulo;box.appendChild(h);
 conf.secoes.forEach(s=>{
  const sec=document.createElement("section");
  const t=document.createElement("h4");t.textContent=s.titulo;sec.appendChild(t);
  (s.paragrafos||[]).forEach(x=>{const p=document.createElement("p");p.textContent=x;sec.appendChild(p)});
  if(s.itens){const dl=document.createElement("dl");s.itens.forEach(([a,b])=>{const dt=document.createElement("dt"),dd=document.createElement("dd");dt.textContent=a;dd.textContent=b;dl.append(dt,dd)});sec.appendChild(dl)}
  if(s.exemplo){const pre=document.createElement("pre");pre.textContent=s.exemplo;sec.appendChild(pre)}
  box.appendChild(sec)});
 aoFecharPainel=aoFechar||null;
 const ok=$("painel_info_ok");ok.textContent=rotulo||"Começar a missão";
 $("painel_info").classList.remove("oculto");
 $("painel_info").scrollTop=0}

$("painel_info_ok").onclick=()=>{som.clique();fecharPainelInfo()};

function abrirCardConclusaoFase(numFase,proxNum){
 proximaFasePendente=proxNum||null;
 desenharRetratoAria($("avatar_conclusao"));
 $("conclusao_titulo").textContent="PARABÉNS! FASE "+numFase+" CONCLUÍDA";
 $("conclusao_texto").textContent=proxNum
  ?"Concluíste todas as missões da Fase "+numFase+" e as melhorias continuam na cidade! Queres ir para a Fase "+proxNum+" ou para a trilha?"
  :"Concluíste todas as missões da Fase "+numFase+" e as melhorias continuam na cidade! Queres ir para a trilha de fases?";
 $("btn_proxima_fase").style.display=proxNum?"inline-block":"none";
 $("conclusao_fase").classList.remove("oculto");
 som.faseConcluida()}

function fecharCardConclusaoFase(){
 $("conclusao_fase").classList.add("oculto")}

$("btn_ir_trilha").onclick=()=>{
 som.clique();fecharCardConclusaoFase();mostrarTrilha()};

$("btn_proxima_fase").onclick=async()=>{
 som.clique();
 const destino=proximaFasePendente;
 fecharCardConclusaoFase();
 if(destino){await entrarFase(destino)}
 else{mostrarTrilha()}};

function desenhar(e){
 const melhorias=e.melhorias_totais||e.estruturas.length||0;
 $("nivel").textContent=e.nivel;
 $("energia").textContent=e.energia;
 $("barra").style.width=Math.min(100,Math.max(0,(e.energia/15)))+"%";
 $("qtd").textContent=String(e.estruturas.length);
 const l=$("lista");l.textContent="";
 e.estruturas.forEach(n=>{const s=document.createElement("span");s.textContent=n;l.appendChild(s)});
 estagio=melhorias;
 if(melhorias>=7){$("hud_titulo").textContent="METRÓPOLE ZERO"}
 else if(melhorias>=4){$("hud_titulo").textContent="CIDADE ZERO"}
 else{$("hud_titulo").textContent="SETOR 0"}}

function renderTrilha(){const box=$("trilha_lista");box.textContent="";
 const lista=dados.trilha||[];
 const concluidasQtd=lista.filter(x=>x.concluida).length;
 $("trilha_progresso_info").textContent="Fases concluídas: "+concluidasQtd+" de "+lista.length;
 lista.forEach(item=>{
  const btn=document.createElement("button");btn.type="button";btn.className="no_trilha";
  if(item.concluida)btn.classList.add("concluida");
  if(item.selecionada&&!item.concluida)btn.classList.add("atual");
  btn.disabled=!item.desbloqueada;
  const num=document.createElement("div");num.className="no_num";num.textContent="FASE "+item.numero;
  const tit=document.createElement("div");tit.className="no_titulo";tit.textContent=item.titulo;
  const st=document.createElement("span");st.className="no_status";
  st.textContent=item.concluida?"Concluída":(item.desbloqueada?"Jogar":"Bloqueada");
  btn.append(num,tit,st);
  btn.onclick=()=>{som.clique();entrarFase(item.numero)};
  box.appendChild(btn)})}

function aplicarModoTela(){
 $("app").classList.toggle("modo_trilha",naTrilha);
 atualizarMusicaTrilha()}

function controles(){const m=dados.missao;
 aplicarModoTela();
 $("enviar").disabled=naTrilha||!m||trava;
 $("codigo").disabled=naTrilha||!m;
 $("historia").disabled=naTrilha||!m;
 $("chip").textContent="Trilha de Fases • Fase "+(dados.estado.fase_selecionada||1)}

async function chamar(rota,corpo){const r=await fetch(rota,{method:corpo?"POST":"GET",headers:{"Content-Type":"application/json"},body:corpo?JSON.stringify(corpo):undefined});
 const j=await r.json().catch(()=>({}));if(!r.ok)throw new Error(j.erro||"Falha na comunicação com o servidor.");return j}

function briefing(automatico){const m=dados.missao;if(!m){aria("Todas as missões desta fase foram concluídas! Podes voltar à trilha ou reiniciar a fase.");return}
 abrirPainelInfo(m.briefing,automatico?"Começar a missão":"Fechar",()=>{if(automatico)aria("Missão "+m.numero+": "+m.objetivo)})}

function introducao(primeira){
 if(naTrilha){naTrilha=false;aplicarModoTela()}
 abrirPainelInfo(dados.introducao,primeira?"Entendi, continuar":"Fechar",async()=>{
  if(primeira){try{await chamar("/api/introducao",{});dados.estado.introducao_vista=true}catch(e){}}
  if(!dados.missao){mostrarTrilha();return}
  controles();
  aria("Missão "+dados.missao.numero+": "+dados.missao.objetivo)})}

function mostrarTrilha(msgAria){
 fecharPainelInfo();fecharCardConclusaoFase();
 naTrilha=true;renderTrilha();controles();
 const atual=(dados.trilha||[]).find(f=>f.selecionada)||(dados.trilha||[])[0];
 aria(msgAria||(atual?atual.boas_vindas_aria:"Bem-vindo ao Setor Zero! Escolhe uma fase na trilha."),false)}

async function entrarFase(numFase){if(trava)return;trava=true;controles();
 fecharCardConclusaoFase();
 try{const d=await chamar("/api/selecionar_fase",{fase:numFase});dados.estado=d.estado;dados.missao=d.missao;dados.trilha=d.trilha;
  naTrilha=false;desenhar(d.estado);controles();
  if(d.missao)briefing(true);
  else aria("Esta fase já foi concluída! Podes refazê-la clicando em Reiniciar fase ou voltar à trilha.")}
 catch(e){msg("erro",e.message,"Erro de comunicação");som.erro()}
 trava=false;controles()}

async function iniciar(){try{const d=await chamar("/api/estado");dados=d;$("historico").textContent="";
 desenhar(d.estado);renderTrilha();naTrilha=true;controles();
 const atual=(d.trilha||[]).find(f=>f.selecionada)||(d.trilha||[])[0];
 aria(atual?atual.boas_vindas_aria:"Bem-vindo ao Setor Zero! Escolhe uma fase na trilha para começar.",false);
 if(!d.estado.introducao_vista)introducao(true)}
 catch(e){msg("erro",e.message,"Erro de comunicação");som.erro()}}

async function enviar(){if(trava||naTrilha||!dados||!dados.missao)return;const c=$("codigo").value;
 if(!c.trim()){aria("Escreve o código na caixa antes de enviar.");som.erro();return}
 trava=true;controles();$("codigo").classList.remove("erro");msg("voce",c);som.enviar();
 try{const d=await chamar("/api/enviar",{codigo:c});dados.estado=d.estado;dados.missao=d.missao;dados.trilha=d.trilha;
  renderTrilha();
  if(d.saida)msg("saida",d.saida,"Saída do programa");
  if(d.ok){
   msg("acerto",d.mensagem,"Missão concluída");aria(d.mensagem,false);desenhar(d.estado);$("codigo").value="";
   if(d.fase_concluida){
    abrirCardConclusaoFase(d.fase_concluida_numero||d.estado.fase_selecionada,d.proxima_fase_numero)}
   else if(d.missao){
    som.acerto();briefing(true)}}
  else{
   som.erro();
   msg("erro",d.mensagem+(d.linha?" (linha "+d.linha+")":""),"Erro no código");
   msg("dica",d.dica,"Dica da ARIA");
   aria(d.dica,false);$("codigo").classList.add("erro")}}
 catch(e){som.erro();msg("erro",e.message,"Erro de comunicação")}
 trava=false;controles()}

$("enviar").onclick=enviar;
$("trilha_btn").onclick=()=>{som.clique();mostrarTrilha()};
$("chip").onclick=()=>{som.clique();mostrarTrilha()};
$("codigo").addEventListener("input",()=>$("codigo").classList.remove("erro"));
$("codigo").addEventListener("keydown",e=>{if(e.key==="Enter"&&(e.ctrlKey||e.metaKey)){e.preventDefault();enviar()}});
$("historia").onclick=()=>{som.clique();briefing(false)};
$("intro").onclick=()=>{som.clique();introducao(false)};
$("trilha_intro").onclick=()=>{som.clique();introducao(false)};

$("reiniciar_fase").onclick=async()=>{
 som.clique();
 if(!confirm("Reiniciar apenas a fase atual? As melhorias e outras fases serão mantidas."))return;
 try{const d=await chamar("/api/reiniciar_fase",{});dados.estado=d.estado;dados.missao=d.missao;dados.trilha=d.trilha;
  $("codigo").value="";naTrilha=false;desenhar(d.estado);renderTrilha();controles();msg("aria",d.mensagem,"ARIA");briefing(true)}
 catch(e){som.erro();msg("erro",e.message,"Erro de comunicação")}};

async function acaoReiniciarJogo(){
 som.clique();
 if(!confirm("Desejas apagar TODO o progresso do jogo e recomeçar do zero?"))return;
 try{await chamar("/api/reiniciar_jogo",{});$("codigo").value="";fecharCardConclusaoFase();iniciar()}
 catch(e){som.erro();msg("erro",e.message,"Erro de comunicação")}}

$("reiniciar_jogo").onclick=acaoReiniciarJogo;
$("trilha_reiniciar_jogo").onclick=acaoReiniciarJogo;

document.addEventListener("keydown",e=>{
 if(e.key==="Escape"&&!$("conclusao_fase").classList.contains("oculto")){fecharCardConclusaoFase()}
 else if(e.key==="Escape"&&!$("painel_info").classList.contains("oculto")){fecharPainelInfo()}});
iniciar();
</script></body></html>
"""


# ---------- Servidor ----------
class Manipulador(BaseHTTPRequestHandler):
    server_version = "SetorZero/0.8"

    def log_message(self, formato, *args):
        pass

    def _enviar(self, codigo, tipo, corpo):
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header(
            "Content-Security-Policy",
            "default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; "
            "connect-src 'self'; img-src data:",
        )
        self.end_headers()
        self.wfile.write(corpo)

    def _json(self, dados, codigo=200):
        self._enviar(codigo, "application/json; charset=utf-8", json.dumps(dados, ensure_ascii=False).encode("utf-8"))

    def _ler_json(self):
        try:
            tamanho = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            tamanho = -1
        if tamanho < 0 or tamanho > LIMITE_CORPO:
            self._json({"erro": "Pedido inválido ou grande demais."}, 413)
            return None
        try:
            dados = json.loads(self.rfile.read(tamanho).decode("utf-8") or "{}")
            if isinstance(dados, dict):
                return dados
        except (json.JSONDecodeError, UnicodeDecodeError):
            pass
        self._json({"erro": "Pedido em formato inválido."}, 400)
        return None

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self._enviar(200, "text/html; charset=utf-8", PAGINA.encode("utf-8"))
        elif self.path == "/api/estado":
            with TRAVA:
                self._json(resposta_estado(carregar(), introducao=INTRODUCAO))
        else:
            self._json({"erro": "Página não encontrada."}, 404)

    def do_POST(self):
        dados = self._ler_json()
        if dados is None:
            return
        if self.path == "/api/enviar":
            codigo = dados.get("codigo")
            if not isinstance(codigo, str) or not codigo.strip():
                return self._json({"erro": "Envia um código em texto."}, 400)
            if len(codigo) > LIMITE_CODIGO:
                return self._json({"erro": f"O código deve ter no máximo {LIMITE_CODIGO} caracteres."}, 400)
            with TRAVA:
                self._json(enviar_codigo(codigo))
        elif self.path == "/api/selecionar_fase":
            num_fase = dados.get("fase")
            if not isinstance(num_fase, int) or isinstance(num_fase, bool):
                return self._json({"erro": "Informa uma fase válida."}, 400)
            with TRAVA:
                res = selecionar_fase(num_fase)
                if not res:
                    return self._json({"erro": "Esta fase ainda não está disponível."}, 403)
                self._json(res)
        elif self.path == "/api/introducao":
            with TRAVA:
                estado = carregar()
                estado["introducao_vista"] = True
                salvar(estado)
                self._json(resposta_estado(estado))
        elif self.path in ("/api/reiniciar_fase",):
            with TRAVA:
                self._json(reiniciar_fase_atual())
        elif self.path in ("/api/reiniciar_jogo", "/api/reiniciar"):
            with TRAVA:
                self._json(reiniciar_jogo_inteiro())
        else:
            self._json({"erro": "Página não encontrada."}, 404)


def main():
    servidor = ThreadingHTTPServer((HOST, PORTA), Manipulador)
    try:
        ip = socket.gethostbyname(socket.gethostname())
    except OSError:
        ip = "IP_DO_COMPUTADOR"
    print("Setor Zero em execução.")
    print(f"Neste computador: http://localhost:{PORTA}")
    print(f"Na rede local:    http://{ip}:{PORTA}")
    print(f"Fases carregadas: {len(FASES)}")
    print("Pressiona Ctrl+C para encerrar.")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor encerrado.")
    finally:
        servidor.server_close()


if __name__ == "__main__":
    main()