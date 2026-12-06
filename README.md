# Juego del Ahorcado (consola)

Proyecto de la asignatura **[Nombre de la asignatura]** – Ingeniería de Software y Sistemas, tercer semestre.
**Autor:** [Tu nombre]

Juego del Ahorcado de un solo jugador que se ejecuta en la consola. El sistema elige una palabra secreta al azar y el jugador intenta descubrirla letra por letra con un máximo de 6 fallos.

## Funcionalidades

- Menú principal: jugar, ver marcador y salir.
- Palabra secreta aleatoria tomada de `data/palabras.txt`.
- Validación de la entrada (una sola letra, sin números ni símbolos, sin repetir).
- Dibujo del ahorcado en ASCII que avanza con cada fallo.
- Detección de victoria y derrota, con mensaje final.
- Reinicio de partida sin cerrar el programa.
- Marcador de partidas ganadas y perdidas durante la sesión.

## Estado del proyecto

**Paso 1 – Avance inicial** (completado)

- [x] Repositorio y entorno configurados
- [x] Diagramas cargados en `docs/diagramas/`
- [x] Capa de datos, lógica y ciclo básico de una partida

**Paso 2 – Desarrollo final** (completado)

- [x] Menú principal con ciclo repetitivo (`while`) y opciones validadas
- [x] Reiniciar partida (CU08) y salir del juego (CU09)
- [x] Mensajes centralizados en `mensajes.py`
- [x] Marcador de partidas ganadas y perdidas
- [x] Manejo de errores: archivo de palabras ausente o vacío, Ctrl+C
- [x] 19 pruebas unitarias

## Entorno de desarrollo

| Herramienta | Versión / detalle |
|---|---|
| Lenguaje | Python 3.10 o superior |
| IDE | Visual Studio Code (extensión Python) |
| Control de versiones | Git + GitHub |
| Pruebas | `unittest` (incluido en Python, no requiere instalar nada) |

## Cómo ejecutar

```bash
git clone https://github.com/<tu-usuario>/ahorcado-consola.git
cd ahorcado-consola
python main.py
```

Para correr las pruebas:

```bash
python -m unittest discover -s tests -t . -v
```

## Estructura del proyecto

```
ahorcado-consola/
├── main.py                          # Punto de entrada
├── data/palabras.txt                # Banco de palabras
├── ahorcado/
│   ├── datos/                       # Capa de datos
│   │   └── repositorio_palabras.py
│   ├── logica/                      # Capa de lógica de negocio
│   │   ├── partida.py
│   │   ├── validador_letra.py
│   │   └── controlador_juego.py
│   └── presentacion/                # Capa de presentación
│       ├── dibujo_ahorcado.py
│       ├── mensajes.py
│       └── interfaz_consola.py
├── tests/                           # Pruebas unitarias
└── docs/diagramas/                  # Diagramas de diseño
```

## Diagramas

### Diagrama de flujo de una jugada
![Diagrama de flujo](docs/diagramas/02_diagrama_de_flujo.png)

### Casos de uso
![Casos de uso](docs/diagramas/01_casos_de_uso.png)

### Arquitectura por capas
![Arquitectura](docs/diagramas/03_arquitectura_capas.png)

El documento completo del diseño está en [`docs/diagramas/Diseno_completo_Deber1.pdf`](docs/diagramas/Diseno_completo_Deber1.pdf).

## Relación entre los diagramas y el código

| Caso de uso / bloque del flujo | Implementación |
|---|---|
| CU01 Iniciar partida | `ControladorJuego.iniciar_partida()` |
| CU02 Seleccionar palabra secreta | `RepositorioPalabras.obtener_aleatoria()` |
| CU03 Adivinar letra | `ControladorJuego.procesar_letra()` |
| CU04 Validar letra (¿válida y no repetida?) | `validar_letra()` en `validador_letra.py` |
| CU05 Actualizar estado (¿está en la palabra?) | `Partida.registrar_letra()` |
| CU06 Finalizar partida (¿completa o intentos = 0?) | `Partida.gano()`, `perdio()`, `terminada()` |
| CU07 Consultar letras usadas e intentos | `InterfazConsola.mostrar_estado()` |
| CU08 Reiniciar partida | `InterfazConsola.jugar_varias_partidas()` + `ControladorJuego.iniciar_partida()` |
| CU09 Salir del juego | Opción 3 del menú en `InterfazConsola.iniciar()` |
| Marcador (opcional del diseño) | `ControladorJuego.cerrar_partida()` y `obtener_marcador()` |

## Estructuras usadas

| Estructura | Dónde se usa |
|---|---|
| Condicionales (`if / elif / else`) | Validación de letras, opciones del menú, victoria o derrota |
| Bucles `while` | Menú principal, turnos de una partida, repetir preguntas hasta una respuesta válida |
| Bucles `for` / comprensiones | Construcción de la palabra oculta y comprobación de victoria |
