# qu-ai-wei

[简体中文](../README.md) | [English](./README.en.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md) | Español

> ⚠️ **Versión 0.x en desarrollo:** Las reglas, las categorías y las interfaces todavía pueden cambiar. Puedes enviar comentarios mediante [issues](https://github.com/LifelongLazyLearner/qu-ai-wei/issues), [discussions](https://github.com/LifelongLazyLearner/qu-ai-wei/discussions) o pull requests.

qu-ai-wei reescribe textos en **chino simplificado** que presentan patrones frecuentes de redacción de IA. Puede reorganizar oraciones, párrafos y textos largos sin cambiar los hechos, el significado, la fuerza de la evidencia, el nivel de formalidad ni la voz del original. Estos patrones sirven para editar, no para identificar al autor.

El README está disponible en varios idiomas, pero el skill edita textos cuyo idioma principal es el chino simplificado. Conserva los nombres de producto, términos técnicos, abreviaturas y demás expresiones insertadas cuando son necesarias.

La revisión depende de lo que necesite quien lee. En unas instrucciones, se aclara a quién le corresponde cada paso antes de indicar qué hacer. En una explicación, cada afirmación queda cerca de las pruebas que la respaldan. En un relato personal se cuidan el ritmo y las expresiones del autor. Recibes una sola versión.

## Demostración

[Compara tres borradores en chino simplificado y sus versiones revisadas](../README.md#看效果). Elige antes de descubrir qué versión usó qu-ai-wei. Consulta también los [ejemplos de edición](../references/examples.md).

## Instalación

Instala Node.js 22.20.0 o posterior, npm y Git. Ejecuta este comando en el directorio del proyecto.

```bash
npx skills@1.10.1 add https://github.com/LifelongLazyLearner/qu-ai-wei
```

La versión 1.10.1 corresponde al instalador. El comando instala la rama `main` de GitHub. Para actualizar o reparar una instalación incompleta, guarda una copia de tus cambios y repite el comando en el proyecto original con las mismas herramientas. Añade `-g` para una instalación global.

Para elegir una [versión](https://github.com/LifelongLazyLearner/qu-ai-wei/releases), añade al final de la URL la etiqueta deseada, por ejemplo `/tree/v0.11.0`. Al actualizar se conserva la etiqueta fijada. La vista previa de skills.sh puede estar desactualizada. Comprueba que estén `SKILL.md`, `VERSION`, los seis archivos de `references/` y `agents/openai.yaml`. Si el instalador de Codex omitió los subdirectorios, usa el ZIP completo de la versión.

## Uso

Antes de pegar o subir un texto, elimina los datos privados en tu dispositivo y sustituye las contraseñas, claves de API y tokens de sesión por `[REDACTED]`. Si automatizas el proceso, hazlo antes de llamar al modelo. Cuando el asistente se detiene, el modelo ya ha recibido el texto. Revoca o cambia cualquier credencial enviada por error.

Después de instalarlo, inicia una sesión nueva o vuelve a cargar los skills según las instrucciones de tu herramienta. A continuación, escribe:

```text
Usa qu-ai-wei para que este texto en chino simplificado suene natural. Conserva el sentido y la voz. Devuelve solo el texto final.

[pega el texto en chino simplificado sin datos privados ni credenciales]
```

Si se puede editar el texto sin riesgos, esta solicitud devuelve solo la versión final. Omite la última frase para usar el modo normal. En el modo normal, qu-ai-wei comprueba la autorización y el contenido protegido, y después entrega la versión final con un informe breve. Una petición explícita de reescritura, edición, pulido, eliminación del tono de IA o uso de este skill autoriza a editar incluso un texto humano. Solo se detiene ante una voz humana cuando se proporciona texto sin ninguna instrucción de edición. Si el original ya es natural, no fuerza cambios.

## Solo el texto final

Si qu-ai-wei forma parte de un flujo de trabajo más amplio, solicita el embedded mode:

```text
Usa qu-ai-wei para revisar la siguiente descripción de un PR y devuelve únicamente el texto final:

[pega el texto en chino simplificado sin datos privados ni credenciales]
```

El embedded mode ejecuta las mismas comprobaciones internas. Solo devuelve el texto final cuando puede revisarlo de forma segura; si falta autorización o contexto, conserva el texto, pregunta o explica el bloqueo. No concede permiso para escribir archivos, hacer commits, publicar ni enviar contenido.

## Límites

qu-ai-wei no traduce ni escribe desde cero, no inventa opiniones o detalles ausentes, no sustituye la voz propia de una persona y no ayuda a eludir políticas sobre el uso de IA.

Consulta [SKILL.md](../SKILL.md) para ver todas las reglas de ejecución. El método se inspira en [humanizer](https://github.com/blader/humanizer), y las reglas sobre calcos del inglés en chino toman como referencia [yage.ai](https://yage.ai/share/ai-chinese-translationese-20260418.html). Publicado bajo la [Licencia MIT](../LICENSE).
