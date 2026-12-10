def executar(instrucoes, tabela_rotulos, entradas, ao_executar_passo=None):
    memoria = {"Y": 0}

    for i, val in enumerate(entradas, start=1):
        if not isinstance(val, int) or val < 0:
            raise ValueError(f"Entrada X{i} inválida: {val}")
        memoria[f"X{i}"] = val

    pc = 0
    total = len(instrucoes)

    while pc < total:
        inst = instrucoes[pc]
        op = inst["op"]
        var = inst["var"]
        val = memoria.get(var, 0)
        
        pc += 1

        if op == "INCR":
            memoria[var] = val + 1
        elif op == "DECR":
            memoria[var] = max(0, val - 1)
        elif op == "GOTO":
            if val != 0:
                pc = tabela_rotulos.get(inst["target"], total)

        if ao_executar_passo is not None:
            ao_executar_passo(pc, memoria.copy())

    return memoria["Y"]
