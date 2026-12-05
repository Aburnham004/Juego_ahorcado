# Juego del Ahorcado 

Proyecto de la materia: LOGICA DE PROGRAMACION 1-SOF-1C - Ariel William Burnham Marcillo

Juego del Ahorcado de un solo jugador, este sistema elige una palabra secreta al azar y el jugador intenta descubrirla letra por letra con un máximo de 6 fallos.

## Estado del proyecto

Paso 1 – Avance inicial

- [x] Repositorio y entorno configurados
- [x] Diagramas cargados en `docs/diagramas/`
- [x] Capa de datos: `RepositorioPalabras`
- [x] Capa de lógica: `Partida`, `ValidadorLetra`, `ControladorJuego`
- [x] Capa de presentación: `DibujoAhorcado` y ciclo básico de una partida
- [x] Pruebas unitarias de la lógica (10 pruebas)
- [ ] Menú principal, reiniciar y salir (Paso 2)
- [ ] Mensajes centralizados y marcador (Paso 2)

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
| CU08 Reiniciar partida | *Pendiente (Paso 2)* |
| CU09 Salir del juego | *Pendiente (Paso 2)* |
