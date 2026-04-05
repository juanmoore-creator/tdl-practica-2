
def calcular_puntaje_ronda(participantes_scores):
    # Suma los puntos de los 3 jueces para cada cocinero en una ronda
    resultados = {}
    for nombre, jueces in participantes_scores.items():
        total_ronda = sum(jueces.values())
        resultados[nombre] = total_ronda
    return resultados

def obtener_ganador(resultados_ronda):
    # Devuelve el nombre y puntaje del que sacó más puntos en la ronda
    ganador = max(resultados_ronda, key=resultados_ronda.get)
    return ganador, resultados_ronda[ganador]

def actualizar_estadisticas(stats, resultados_ronda, ganador_ronda):
    # Actualiza el diccionario acumulativo con los datos de la ronda actual
    for nombre, puntos in resultados_ronda.items():
        if nombre not in stats:
            stats[nombre] = {'total': 0, 'ganadas': 0, 'mejor': 0, 'rondas': 0}
        
        stats[nombre]['total'] += puntos
        stats[nombre]['rondas'] += 1
        if puntos > stats[nombre]['mejor']:
            stats[nombre]['mejor'] = puntos
        if nombre == ganador_ronda:
            stats[nombre]['ganadas'] += 1