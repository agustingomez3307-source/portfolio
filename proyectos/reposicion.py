"""Demo de reposición. Datos ficticios; unidades y bultos enteros."""
from math import ceil

def sugerir(stock, venta_diaria, pendientes, objetivo_dias, uxb, disponible=True, activo=True):
    if min(stock, venta_diaria, pendientes, objetivo_dias) < 0 or uxb <= 0:
        raise ValueError('Parámetros inválidos')
    if not disponible or not activo:
        return 0
    return ceil(max(0, venta_diaria * objetivo_dias - stock - pendientes) / uxb)

if __name__ == '__main__':
    print('Bultos sugeridos:', sugerir(12, 8, 6, 7, 6))
