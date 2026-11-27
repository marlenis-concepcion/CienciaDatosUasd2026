# Agente evaluador de anteproyectos de tesis · APA 7 + IA

**Asignatura:** Metodología y Técnicas de Investigación Tecnológica · FIL-8130-JA · Maestría en Ciencia de Datos · UASD
**Unidad 1:** Conceptos fundamentales sobre metodología de la investigación científica

Agente que revisa un anteproyecto de tesis y devuelve un informe con una nota estimada, la calificación de cada criterio de la rúbrica y una lista de correcciones concretas. Combina tres revisiones:

1. **Estructura:** comprueba que estén las secciones del esquema y revisa los objetivos (verbo en infinitivo, verbos medibles, cantidad), las preguntas y el título.
2. **Normas APA 7.ª edición, con reglas automáticas:** revisa referencias, citas en el texto y, en documentos Word, el formato. Cada hallazgo indica el párrafo donde está y cómo corregirlo.
3. **Calidad y coherencia, con IA (Claude):**
   - califica cada criterio de 1 a 4 citando una frase del documento como evidencia;
   - valora la coherencia entre problema, preguntas, objetivos y metodología;
   - señala problemas de APA que una regla no puede ver.

La nota es formativa: sirve para mejorar el documento antes de entregarlo y no sustituye la evaluación del docente.

## Integrantes del grupo

| Integrante | Responsabilidad en el grupo |
|---|---|
| Marlenis Judith Concepción Cuevas | Diseño, desarrollo y pruebas del agente de IA para evaluar anteproyectos; explicación en clase. En la exposición: ejemplos de validación por la práctica, conclusiones y cierre |
| Oscarina Brazoban Soriano | Organización y distribución de los temas de la exposición grupal. En la exposición: la ciencia como proceso |
| Laudys Jerusi Zapata | Organización y distribución de los temas de la exposición grupal. En la exposición: introducción y la ciencia como resultado |
| Manuel Mañaná | Formato, diseño y unificación de la presentación grupal. En la exposición: relación entre ciencia como resultado y como proceso |
| Kendy Báez Santos | Exposición: estructura de la ciencia |
| Marlin García Guillén | Exposición: funciones de la ciencia |
| Lennen Santos Mejía | Exposición: función social y práctica de la ciencia |
| Dahianna Vargas | Exposición: el problema de la validez del conocimiento científico |
| Kimberly Pereyra | Exposición: la práctica como criterio de veracidad |

Según el acuerdo del grupo, cada integrante desarrolla y entrega su propio anteproyecto. El agente está pensado para que todos lo usen para revisar el suyo.

## Uso rápido

### Opción 1: aplicación web con Docker

Con Docker Desktop abierto, desde esta carpeta:

```sh
export ANTHROPIC_API_KEY="su-clave"   # opcional: activa la evaluación con IA
./abrir_agente.sh                     # abre http://localhost:####
./cerrar_agente.sh                    # lo detiene cuando termine
```

Suba el anteproyecto (`.docx` recomendado) y descargue el informe en Word, HTML o JSON.

### Opción 2: Python

Con Python 3.10 o posterior:

```sh
python -m pip install -r requirements.txt
python ejemplos/crear_ejemplos.py                                  # crea dos anteproyectos de prueba
python -m evaluador ejemplos/anteproyecto_con_errores.docx --sin-ia   # solo reglas, sin costo
python -m evaluador mi_anteproyecto.docx                           # con IA si hay ANTHROPIC_API_KEY
streamlit run app.py                                               # aplicación web local
```

Los informes se guardan en `informes/`. Sin clave de API, el agente funciona igual con las reglas de estructura y APA, y lo indica en el informe.

## Qué revisa de APA 7

| Área | Reglas |
|---|---|
| Referencias | Orden autor-fecha; «et al.» prohibido en la lista (hasta 20 autores); iniciales en lugar de nombres completos; cursiva en el título del libro o en la revista y el volumen (solo .docx); DOI como `https://doi.org/…`; sin «Recuperado de»; sin punto tras la URL; orden alfabético; duplicados; título «Referencias»; fuentes no académicas; cantidad mínima y actualidad (configurables) |
| Citas en el texto | Citas parentéticas y narrativas, incluidas las múltiples con «;», los apellidos compuestos y los autores corporativos; cada cita con su referencia (apellido y año) y cada referencia citada al menos una vez; «et al.» desde 3 autores y nunca con 2; «y» en citas narrativas; citas textuales con página; citas de 40 palabras o más en bloque |
| Formato (solo .docx) | Fuente aceptada por APA (Times New Roman 12, Calibri 11, Arial 11, Georgia 11…), interlineado doble, márgenes de 2.54 cm, sangría de 1.27 cm, sangría francesa en referencias y número de página |

El **puntaje APA** combina tres partes: 40 % referencias bien formadas, 40 % citas emparejadas con su referencia (y referencias citadas) y 20 % formato. En PDF o texto plano no se puede leer el formato, así que se reparte entre las otras dos partes.

## Rúbrica

[`evaluador/rubrica.json`](evaluador/rubrica.json) define los criterios, sus pesos (deben sumar 100), la escala de 1 a 4, las secciones del esquema con sus nombres alternativos y los umbrales: palabras del título, número de objetivos, referencias mínimas y años de actualidad.

Es una rúbrica de partida. Para usar la del curso, copie el «Esquema para el Anteproyecto de Tesis», los «Criterios de Evaluación Anteproyecto» y las «Líneas de Investigación de la maestría» en ese archivo, o cárguelo en la aplicación sin tocar el código.

Cada criterio aporta *peso × nivel ÷ 4* puntos. El criterio APA lo califican las reglas automáticas. Si falta una sección obligatoria, su criterio queda en nivel 1, aunque la IA opine otra cosa.

## Cómo funciona

```text
anteproyecto (.docx / .pdf / .txt)
        │
        ▼
lector.py ──► párrafos numerados [P1…Pn] + formato del documento
        │
        ├─► estructura.py ─► secciones del esquema, objetivos, preguntas, título
        ├─► apa.py ────────► referencias, citas ↔ referencias, formato  ─► puntaje APA
        └─► ia.py ─────────► Claude evalúa cada criterio con evidencia
                             (salida estructurada y validada con Pydantic)
        │
        ▼
agente.py ──► nota = Σ peso × nivel ÷ 4
        │
        ▼
reporte.py ──► informe HTML · Word · JSON
```

Sobre la evaluación con IA:

- **Modelo:** usa `claude-opus-5-5` mediante el SDK oficial de Anthropic, con salida estructurada para que la respuesta siempre tenga el formato esperado.
- **Respaldo:** si el modelo declina la solicitud, la API la reintenta con su modelo de respaldo.
- **Configuración:** las variables `AGENTE_MODELO` y `AGENTE_ESFUERZO` cambian el modelo y el nivel de esfuerzo.
- **Seguridad:** el texto del anteproyecto se trata como material a evaluar, nunca como instrucciones.
- **Privacidad:** el documento se envía a la API de Anthropic solo cuando la evaluación con IA está activada.

## Buenas prácticas de desarrollo

| Principio | Cómo se aplica |
|---|---|
| **SOLID · Responsabilidad única** | Cada módulo hace una cosa: `lector` lee, `estructura` revisa secciones, `apa` aplica APA 7, `ia` llama a Claude, `agente` orquesta y `reporte` presenta. |
| **SOLID · Abierto/cerrado** | Las reglas de referencias APA son una tabla (`REGLAS_REFERENCIA`): una regla nueva es una entrada más, sin modificar la función que las aplica. La rúbrica y el esquema viven en JSON. |
| **SOLID · Inversión de dependencias** | `agente.evaluar(..., cliente=...)` recibe el cliente de IA, así que las pruebas usan uno simulado sin llamar a la API. |
| **DRY** | Severidades, categorías, validación de la rúbrica y nombres de los niveles se definen una sola vez (`modelos.py`); la aplicación web, la línea de comandos y los informes los reutilizan. |
| **KISS** | Reglas legibles con expresiones regulares y funciones cortas; sin bases de datos ni servicios extra; una sola llamada a la IA con salida estructurada. Sin clave de API el agente sigue funcionando con las reglas. |

## Pruebas

```sh
python -m pytest -q tests
```

Las 19 pruebas cubren las reglas APA, la estructura, los informes y la evaluación con IA mediante un cliente simulado, sin costo ni clave. La carpeta `ejemplos/` genera dos anteproyectos:

- **Correcto:** obtiene 100 en APA y 0 errores.
- **Con errores sembrados:** el agente debe detectar los 19 tipos de error que contiene.

## Exposición grupal

La parte de la exposición a cargo de Marlenis está en [`../Exposicion`](../Exposicion): validación por la práctica con cuatro casos, conclusiones generales y cierre, con referencias en APA 7.

## Limitaciones

- En un PDF no se pueden revisar la fuente, las sangrías, el interlineado ni las cursivas. Para la revisión completa, use el `.docx`.
- Las reglas reconocen las formas de cita habituales de APA 7. Una cita con una forma muy poco común puede no detectarse; el informe muestra cada cita y cada referencia para verificarlas.
- La evaluación con IA requiere una clave de la API de Anthropic, y cada evaluación tiene un costo de uso.
