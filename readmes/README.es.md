# qu-ai-wei

[简体中文](../README.md) | [English](./README.en.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md) | Español

> ⚠️ **Versión 0.x en desarrollo:** Las reglas, las categorías y las interfaces todavía pueden cambiar. Puedes enviar comentarios mediante [issues](https://github.com/LifelongLazyLearner/qu-ai-wei/issues), [discussions](https://github.com/LifelongLazyLearner/qu-ai-wei/discussions) o pull requests.

qu-ai-wei reescribe textos en **chino simplificado** que presentan patrones frecuentes de redacción de IA. Puede reorganizar oraciones, párrafos y textos largos sin cambiar los hechos, el significado, la fuerza de la evidencia, el nivel de formalidad ni la voz del original. Estos patrones sirven para editar, no para identificar al autor.

El README está disponible en varios idiomas, pero el skill edita textos cuyo idioma principal es el chino simplificado. Conserva los nombres de producto, términos técnicos, abreviaturas y demás expresiones insertadas cuando son necesarias.

## Demostración

[Compara tres borradores en chino simplificado y sus versiones revisadas](../README.md#看效果). Elige antes de descubrir qué versión usó qu-ai-wei. Consulta también los [ejemplos de edición](../references/examples.md).

## Instalación

Con Node.js y npm instalados, ejecuta:

```bash
npx skills add https://github.com/LifelongLazyLearner/qu-ai-wei
```

El `skills` CLI externo detectará las herramientas de programación con IA compatibles instaladas en el equipo.

## Uso

Después de instalarlo, inicia una sesión nueva o vuelve a cargar los skills según las instrucciones de tu herramienta. A continuación, escribe:

```text
Usa qu-ai-wei para que este texto en chino simplificado suene natural. Conserva el sentido y la voz. Devuelve solo el texto final.

[pega aquí un texto en chino simplificado]
```

Si se puede editar el texto sin riesgos, esta solicitud devuelve solo la versión final. Omite la última frase para usar el modo normal. En el modo normal, qu-ai-wei comprueba la autorización y el contenido protegido, y después entrega la versión final con un informe breve. Una petición explícita de reescritura, edición, pulido, eliminación del tono de IA o uso de este skill autoriza a editar incluso un texto humano. Solo se detiene ante una voz humana cuando se proporciona texto sin ninguna instrucción de edición. Si el original ya es natural, no fuerza cambios.

## Solo el texto final

Si qu-ai-wei forma parte de un flujo de trabajo más amplio, solicita el embedded mode:

```text
Usa qu-ai-wei para revisar la siguiente descripción de un PR y devuelve únicamente el texto final:

[pega aquí un texto en chino simplificado]
```

El embedded mode ejecuta las mismas comprobaciones internas. Solo devuelve el texto final cuando puede revisarlo de forma segura; si falta autorización o contexto, conserva el texto, pregunta o explica el bloqueo. No concede permiso para escribir archivos, hacer commits, publicar ni enviar contenido.

## Límites

qu-ai-wei no traduce ni escribe desde cero, no inventa opiniones o detalles ausentes, no sustituye la voz propia de una persona y no ayuda a eludir políticas sobre el uso de IA.

Consulta [SKILL.md](../SKILL.md) para ver todas las reglas de ejecución. El método se inspira en [humanizer](https://github.com/blader/humanizer), y las reglas sobre calcos del inglés en chino toman como referencia [yage.ai](https://yage.ai/share/ai-chinese-translationese-20260418.html). Publicado bajo la [Licencia MIT](../LICENSE).
