
# ================================================================
# SISTEMA EXPERTO: Diagnóstico de PC (Versión Final)
# Implementación con motor de inferencia hacia adelante
# ================================================================

# COMPONENTE 1: BASE DE CONOCIMIENTO
base_de_conocimiento = [
    {
        "id": "R01",
        "descripcion": "Fuente de poder dañada",
        "condiciones": [
            "no_enciende",
            "sin_luces",
            "sin_sonido"
        ],
        "conclusion": "Revisar o reemplazar la fuente de poder",
        "confianza": 0.92
    },
    {
        "id": "R02",
        "descripcion": "Falla de RAM",
        "condiciones": [
            "enciende",
            "pitidos_arranque",
            "sin_video"
        ],
        "conclusion": "Probar con módulos de RAM de a uno",
        "confianza": 0.88
    },
    {
        "id": "R03",
        "descripcion": "Falla de tarjeta de video",
        "condiciones": [
            "enciende",
            "pantalla_negra",
            "sin_pitidos"
        ],
        "conclusion": "Revisar tarjeta de video y conexiones del monitor",
        "confianza": 0.80
    },
    {
        "id": "R04",
        "descripcion": "Problemas de almacenamiento",
        "condiciones": [
            "enciende",
            "inicia_lento",
            "disco_al_100"
        ],
        "conclusion": "Verificar salud del disco duro con herramienta SMART",
        "confianza": 0.85
    },
    {
        "id": "R05",
        "descripcion": "Infección por malware",
        "condiciones": [
            "enciende",
            "inicia_lento",
            "ventilador_siempre_activo"
        ],
        "conclusion": "Escanear con antivirus y revisar procesos",
        "confianza": 0.72
    },
    {
        "id": "R06",
        "descripcion": "Driver o RAM dañada",
        "condiciones": [
            "enciende",
            "pantalla_azul_frecuente"
        ],
        "conclusion": "Actualizar drivers y testear memoria RAM",
        "confianza": 0.87
    },
    {
        "id": "R07",
        "descripcion": "Sobrecalentamiento",
        "condiciones": [
            "enciende",
            "se_apaga_solo",
            "calor_excesivo"
        ],
        "conclusion": "Limpiar ventiladores y reaplicar pasta térmica",
        "confianza": 0.90
    },
    {
        "id": "R08",
        "descripcion": "Falla de teclado",
        "condiciones": [
            "enciende",
            "teclas_no_responden"
        ],
        "conclusion": "Limpiar teclado o reemplazar componente",
        "confianza": 0.75
    },
    {
        "id": "R09",
        "descripcion": "Problema de red",
        "condiciones": [
            "enciende",
            "sin_conexion_internet",
            "cable_red_desconectado"
        ],
        "conclusion": "Revisar cable Ethernet o configurar Wi-Fi",
        "confianza": 0.82
    },
    {
        "id": "R10",
        "descripcion": "Sistema operativo corrupto",
        "condiciones": [
            "enciende",
            "pantalla_azul_frecuente",
            "inicia_lento"
        ],
        "conclusion": "Reparar archivos de sistema (sfc /scannow)",
        "confianza": 0.78
    },
]

# COMPONENTE 2: BASE DE HECHOS
base_de_hechos = set()

# COMPONENTE 3: MOTOR DE INFERENCIA
def equiparar(base_conocimiento, hechos): """Retorna reglas cuyas condiciones están en los hechos."""
    return [r for r in base_conocimiento if set(r['condiciones'
    ]).issubset(hechos)
]

def inferir(base_conocimiento, hechos):
    print('\n' + '━' * 60)
    print('  RESULTADOS DEL DIAGNÓSTICO (RANKING POR CONFIANZA)')
    print('━' * 60)
    
    conflict_set = equiparar(base_conocimiento, hechos)

    if not conflict_set:
        print('  ⚠ No se encontraron reglas aplicables para los síntomas detectados.')
        return

    # Nivel 2: Ordenar todos los diagnósticos posibles por confianza (descendente)
    ranking = sorted(conflict_set, key=lambda x: x['confianza'
], reverse=True)

    for i, r in enumerate(ranking,
1):
        print(f'  {i
}. [Confianza: {r[
            "confianza"
        ]*100:.0f
    }%
] - {r[
        "descripcion"
    ]
}')
        print(f'     Recomendación: {r[
        "conclusion"
    ]
}\n')
    
    print('━' * 60)

# COMPONENTE 5: INTERFAZ DE USUARIO
PREGUNTAS = {
    "no_enciende": "¿El equipo NO enciende?",
    "sin_luces": "¿No hay luces?",
    "sin_sonido": "¿No hay sonido?",
    "enciende": "¿El equipo SÍ enciende?",
    "pitidos_arranque": "¿Hay pitidos de arranque?",
    "sin_video": "¿La pantalla no muestra nada?",
    "pantalla_negra": "¿Pantalla negra?",
    "sin_pitidos": "¿Sin pitidos?",
    "inicia_lento": "¿Inicia lento?",
    "disco_al_100": "¿Disco al 100%?",
    "ventilador_siempre_activo": "¿Ventilador a tope?",
    "pantalla_azul_frecuente": "¿Pantalla azul frecuente?",
    "se_apaga_solo": "¿Se apaga solo?",
    "calor_excesivo": "¿Mucho calor?",
    "teclas_no_responden": "¿Teclas no responden?",
    "sin_conexion_internet": "¿Sin internet?",
    "cable_red_desconectado": "¿Cable de red desconectado?"
}

def consultar():
    print('=' * 60)
    print('  SISTEMA EXPERTO DE DIAGNÓSTICO TÉCNICO')
    print('  Responde [s/n
] a las siguientes preguntas:')
    print('=' * 60)
    
    for sintoma, pregunta in PREGUNTAS.items():
        if input(f'  {pregunta
} [s/n
]: ').strip().lower() == 's':
            base_de_hechos.add(sintoma)
    
    inferir(base_de_conocimiento, base_de_hechos)

if __name__ == "__main__":
    consultar()