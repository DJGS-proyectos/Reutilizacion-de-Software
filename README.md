# Laboratrio: Patrones de comportamiento

Repositorio del Laboratorio **Patrones de comportamiento**, de la asignatura **Reutilización de Software**.

El trabajo analiza y aplica un patrón de diseño de comportamiento para desarrollar un sistema de noticias que distribuye publicaciones de varios reporteros a diferentes canales de comunicación. La implementación se realiza en **Python**, utilizando el patrón **Observer (Observador)**.

## Contenido de la actividad

### Ejercicio 1. Análisis del patrón

Se analiza la problemática de implementar el sistema sin un patrón de diseño y se comparan las ventajas e inconvenientes de utilizar Observer.

Se estudian aspectos como:

- Acoplamiento entre el sistema central y los canales de difusión.
- Incorporación de nuevos observadores.
- Separación de responsabilidades.
- Mantenimiento y pruebas.
- Gestión de suscripciones y notificaciones.

Se justifica la elección de Observer frente a otros patrones de comportamiento, teniendo en cuenta las necesidades del sistema.

### Ejercicio 2. Diseño e implementación de Observer

Se desarrolla la solución aplicando el patrón **Observer**, mediante una estructura que permite distribuir automáticamente las noticias publicadas por los reporteros a los canales suscritos.

**Componentes principales:**

- `Noticia`: estructura inmutable que contiene el nombre del reportero y el contenido publicado.
- `Suscriptor`: abstracción que define el método `actualizar(noticia)`.
- `CanalWeb`: observador concreto que muestra las noticias en la web.
- `CanalTV`: observador concreto que muestra las noticias en televisión.
- `NotificacionApp`: observador concreto que muestra las notificaciones en la aplicación.
- `Reportero`: sujeto que administra suscriptores y los notifica al publicar una noticia.
- `SistemaNoticias`: configura los cuatro reporteros y registra en cada uno los tres observadores.

**Funcionamiento:**

Cada reportero mantiene su propia lista de suscriptores. Cuando publica una noticia, notifica automáticamente a los tres canales registrados, sin depender de sus implementaciones concretas.

La simulación principal reproduce los ejemplos del enunciado:

- Reportero 1: «La bolsa ha caído».
- Reportero 3: «El Real Madrid de nuevo gana la Champions».

### Ampliación de la ejecución

Como prueba complementaria, se incorpora una segunda versión que permite publicar noticias desde los cuatro reporteros.

Esta ampliación mantiene la misma estructura de Observer y permite comprobar que:

- Los cuatro reporteros pueden publicar noticias.
- Los tres canales reciben cada publicación.
- Se generan cuatro publicaciones y doce notificaciones.
- No es necesario modificar las clases de los observadores para ampliar la simulación.

## Diagramas UML

El diagrama UML representa la estructura del patrón Observer y sus componentes principales:

- Sujeto: `Reportero`.
- Abstracción Observer: `Suscriptor`.
- Observadores concretos: `CanalWeb`, `CanalTV` y `NotificacionApp`.
- Objeto de información: `Noticia`.
- Configuración del sistema: `SistemaNoticias`.

Los diagramas se incluyen en formato **MDJ**, como proyectos editables para abrir en **StarUML 6.2.2**, y en formato **PNG** para consultar e incorporar al documento de entrega.

## Tecnologías y herramientas

- **Python:** lenguaje utilizado para la implementación.
- **StarUML 6.2.2:** elaboración y edición de diagramas UML.
- **Visual Studio Code:** entorno de desarrollo.
- **Git y GitHub:** control de versiones y publicación del código fuente.

## Ejecución del proyecto

Se requiere Python 3 para ejecutar los archivos.

**Implementación principal (ejemplos del enunciado):**

```bash
python sistema_noticias_observer_comentado.py
```

**Demostración ampliada (cuatro reporteros):**

```bash
python sistema_noticias_observer_todos_los_reporteros.py
```

Ambas versiones permiten comprobar la distribución de noticias hacia los tres canales mediante el patrón Observer.
