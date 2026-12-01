"""Demo de comparación de catálogos por clave (tienda, SKU)."""
def comparar(objetivo, actual):
    cambios = []
    for clave in sorted(objetivo.keys() | actual.keys()):
        if clave not in actual:
            cambios.append((clave, 'Alta'))
        elif clave not in objetivo:
            cambios.append((clave, 'Baja'))
        elif objetivo[clave] != actual[clave]:
            cambios.append((clave, 'Cambio UxB'))
    return cambios

if __name__ == '__main__':
    print(comparar({('T01','SKU01'): 6, ('T01','SKU02'): 12}, {('T01','SKU01'): 12, ('T02','SKU03'): 6}))
