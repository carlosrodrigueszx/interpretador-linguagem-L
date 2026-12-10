import re

_VARIAVEL = r"(?:X[1-9][0-9]*|Z[1-9][0-9]*|Y)"
_ROTULO = r"[A-Za-z][A-Za-z0-9_]*"
_PREFIXO_ROTULADO = re.compile(rf"^\[({_ROTULO})\]\s*(.*)$")
_PADROES_COMANDO = (
    ("INCR", re.compile(rf"^({_VARIAVEL})\s*(?:<-|←)\s*({_VARIAVEL})\s*\+\s*1$")),
    ("DECR", re.compile(rf"^({_VARIAVEL})\s*(?:<-|←)\s*({_VARIAVEL})\s*-\s*1$")),
    ("NOP", re.compile(rf"^({_VARIAVEL})\s*(?:<-|←|=)\s*({_VARIAVEL})$")),
    ("GOTO", re.compile(rf"^IF\s+({_VARIAVEL})\s*!=\s*0\s+GOTO\s+({_ROTULO})$", re.IGNORECASE)),
)



def _analisar_comando(codigo):
    """Retorna (opcode, variável, destino) ou None se a linha for inválida."""
    for op, padrao in _PADROES_COMANDO:
        resultado = padrao.fullmatch(codigo)
        if resultado:
            primeiro, segundo = resultado.groups()
            if op in ("INCR", "DECR", "NOP"):
                if primeiro != segundo:
                    return None
                return op, primeiro, None
            return op, primeiro, segundo
    return None



def parse_arquivo(caminho_arquivo):
    """Lê um arquivo L e retorna (instrucoes, tabela_rotulos)."""
    instrucoes = []
    tabela_rotulos = {}

    with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
        numero_linha = 0
        for linha in arquivo:
            numero_linha += 1
            codigo = linha.split("#", 1)[0].strip()
            if not codigo:
                continue

            label = None
            rotulo = _PREFIXO_ROTULADO.fullmatch(codigo)
            if rotulo:
                label, codigo = rotulo.groups()
                codigo = codigo.strip()
                if not codigo:
                    raise SyntaxError(
                        f"Erro na linha {numero_linha}: rótulo sem instrução"
                    )
            elif codigo.startswith("["):
                raise SyntaxError(f"Erro na linha {numero_linha}: rótulo inválido")

            instrucao = _analisar_comando(codigo)
            if instrucao is None:
                raise SyntaxError(f"Erro na linha {numero_linha}: comando inválido")

            op, var, target = instrucao
            indice = len(instrucoes)
            instrucoes.append(
                {"label": label, "op": op, "var": var, "target": target}
            )

            if label is not None and label not in tabela_rotulos:
                tabela_rotulos[label] = indice

    return instrucoes, tabela_rotulos