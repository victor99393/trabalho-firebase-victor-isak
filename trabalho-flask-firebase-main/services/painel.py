def resumo(timeline):
    if len(timeline) < 2:
        return None
    atual, anterior = timeline[:2]
    return {campo: round(atual[campo] - anterior[campo], 2)
            for campo in ("peso", "imc")}
