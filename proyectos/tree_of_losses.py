"""Demo de Fill Rate ponderado y causas de no entrega."""
from collections import defaultdict

def analizar(filas):
    pedido = entregado = 0
    motivos = defaultdict(int)
    for p, e, causa in filas:
        if not 0 <= e <= p:
            raise ValueError('Cantidad entregada inválida')
        pedido += p
        entregado += e
        if p > e:
            motivos[causa or 'Sin clasificar'] += p-e
    return {'pedido': pedido, 'entregado': entregado,
            'fill_rate': entregado/pedido if pedido else None,
            'no_entregado': pedido-entregado,
            'motivos': dict(sorted(motivos.items(), key=lambda x: -x[1]))}

if __name__ == '__main__':
    print(analizar([(120, 100, 'Disponibilidad'), (80, 76, 'Logística'), (60, 60, '')]))
