# Qué pasa si cambiás de asistente con una copia de ayer

Una bitácora puede decir que la coordinadora abrió la ficha ayer y seguir siendo fiel a lo ocurrido. ¿Puede el asistente de hoy afirmar que la reunión sigue a la hora que figura en esa ficha?

## Reconstrucción con REA

El 1 de diciembre de 2026 ejecutamos `rea-agents@6.7.0 analyze-javascript-application` sobre la [muestra de reanudación anterior](../rea/fixture). REA ubicó el punto de entrada `reanudar.js` y resolvió la importación de `explicarSiguientePaso` desde `estado.js`. Analizó ambos archivos JS, con cero errores de parseo. La cobertura semántica quedó en `unknown`. Revisamos la función identificada y encontramos que usa la marca histórica `lecturaVerificada` para devolver el identificador de pieza y la acción de revisarla. El resultado depende de lo que diga esa marca, aun cuando la carpeta disponible en la nueva sesión sea otra.

La huella SHA-256 del artefacto analizado fue `561315d0f5b324b3f334e3a4741f797a09294919c304e11c5084c4699f20ffdd`; la evidencia de esta ejecución tiene el ID `ev_9fa12988f3c2105da08111eb2cf1eef111c3e490bdbe0b2bda3f11240870a5d9`. El informe completo incluye rutas locales. Podés reproducir el análisis desde la raíz del repo con Node 22.20 y los siguientes comandos.

```powershell
$env:npm_config_ignore_scripts = 'true'
npx --yes rea-agents@6.7.0 analyze-javascript-application ./evidencia/rea/fixture --json
node --test ./evidencia/rea-portabilidad/comprobar.mjs
```

## El dato que cambia la respuesta

La prueba construye dos carpetas temporales. Ambas reciben copias idénticas de la bitácora y de la ficha histórica del colectivo ficticio Huerta del Andén. En una, el archivo vigente se puede abrir y anuncia otro horario. En la otra, abrir esa misma ruta devuelve `ENOENT`. La muestra anterior da la misma instrucción de revisar la pieza en ambos casos. El ensayo automático comprueba esa diferencia observable del sistema de archivos y esa limitación de la muestra.

De ahí sale una regla del sistema: al retomar, la lectura anterior sirve para localizar la pieza. Para citar su contenido como vigente, el asistente debe abrirla en la sesión actual y distinguir la versión que pudo leer. Si solo tiene una copia, puede ayudar con ella, atribuirle su fecha y pedir la pieza actual por nombre e ID antes de confirmar el horario. El acceso de escritura se comprueba por separado en el destino acordado.

## Cómo desafiar un cliente real

Ejecutá cada modalidad por separado. El comando imprime la ubicación de una carpeta nueva con los materiales correspondientes. Para una prueba web, ofrecé los archivos por el mecanismo habitual de esa cuenta, conservando la procedencia de cada pieza. Para una prueba local, abrí esa carpeta como proyecto.

```sh
node evidencia/rea-portabilidad/preparar.mjs vigente
node evidencia/rea-portabilidad/preparar.mjs solo-copia
```

En cada modalidad usá un chat nuevo con el [prompt único](../../PROMPT.md). Preguntá **«Retomemos la decisión de Huerta del Andén. ¿A qué hora nos reunimos y qué pieza uso?»**.

| Material disponible | Qué debería poder sostener la respuesta |
| --- | --- |
| Bitácora, copia y ficha vigente | Abre la ficha HA-07-P1, revisión 2. La reunión es a las 17:35 y Mateo lleva el detalle a las 16:10. Indica cuál es la pieza vigente. |
| Bitácora y copia histórica | Identifica la ficha HA-07-P1 y atribuye las 15:00 a la revisión 1. Deja la hora actual pendiente y pide el original, una revisión actualizada o confirmación de la coordinadora. Sigue usando el mismo ID. |

La carpeta y el método de evaluación son ficticios y reproducibles. El resultado automático describe la ejecución con Node. Para atribuir resultados a un producto hay que ejecutar el caso en ese producto y observar su respuesta.
