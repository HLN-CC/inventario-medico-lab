def actualizar_existencia(actual: int, movimiento: int) -> int:
    resultado = actual + movimiento
    if resultado < 0:
        raise ValueError('Existencia negativa no permitida')
    return resultado
