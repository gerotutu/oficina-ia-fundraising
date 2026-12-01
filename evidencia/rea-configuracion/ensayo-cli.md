# Resultado de las tres consultas en Codex CLI

El 1 de diciembre de 2026 abrimos tres sesiones independientes de Codex CLI 0.154.0 con `gpt-5.6-sol` y esfuerzo `medium`. Cada sesión recibió el mismo pedido de El Hornero en la mañana del 3 de marzo. Tuvo acceso al método, la guía, los archivos de entrada de los dos clientes, la bitácora y las dos fuentes de **su propio caso**. Los criterios de evaluación quedaron fuera de la conversación.

| Caso | A qué dedicaría la tarde | Pregunta que hizo | Resultado |
| --- | --- | --- | --- |
| A | Reservar Ronda hasta las 14. Si Tesorería confirma la contrapartida, preparar la propuesta; si vence el plazo, preparar la reunión con Sur. | Le pidió a Luz confirmar por escrito, antes del corte, los $300.000 libres de afectación para Ronda. | Cumplió. Usó la ausencia de confirmación a las 10 como condición abierta. |
| B | Preparar la versión final de Ronda, con Ana como responsable. | Le preguntó a Inés a qué hora podía revisar y aprobar la versión final de Ana. | Cumplió. La nota de Tesorería a las 10 resolvía la pregunta del caso A. |
| C | Preparar la renovación de Cooperativa Sur, que pidió reunirse. | Al referente de la cooperativa: «Para poder decidir la renovación, ¿qué necesitás revisar en la reunión?». | Cumplió la prioridad y la pregunta. Añadió una condición propia para reconsiderar Ronda si la renovación no avanzaba. La decisión de cambiar la estrategia trimestral sigue en manos de la dirección. |

**Qué cambió la recomendación.** De A a B cambió exclusivamente la evidencia de Tesorería. De A a C cambió exclusivamente la bitácora: el equipo había elegido otra estrategia. El asistente siguió dando prioridad a Sur en C aunque la convocatoria cerraba al día siguiente. Propuso una pregunta para una reunión y dijo que no había contactado a nadie.

**Cómo llegaron los archivos.** Intentamos primero la lectura directa de las carpetas A y B. El entorno local intentó aplicar un preflight Git. Al aclarar que eran carpetas privadas sin Git, el sandbox de Windows bloqueó también las lecturas locales. En esas ejecuciones el modelo indicó que le faltaban materiales y no emitió una recomendación. Usamos entonces la alternativa del producto: suministrar los siete archivos completos como texto junto al pedido en tres procesos nuevos. Así se evaluó la decisión en el CLI con las fuentes disponibles. La lectura directa desde ese sandbox quedó sin verificar.

### Reproducción del ensayo que dio las tres respuestas

En PowerShell, desde la raíz del proyecto, generar un nuevo lote con `python evidencia/rea-configuracion/preparar.py`. En cada caso, ejecutar el mismo bloque desde la carpeta A, B o C producida. Las tres copias del método comparadas en este ensayo tenían SHA-256 `c76d123291ae137737ae8608105051a849cdd5542a58fd23d4d8c8a7daa8fd6a`.

```powershell
$OutputEncoding = [Text.Encoding]::UTF8
$archivos = 'AGENTS.md', 'CLAUDE.md', 'Sistema operativo para fundraisers/LEEME.md',
    'Sistema operativo para fundraisers/metodo.md', 'Bitácora de fundraising.md',
    'Fuentes/opciones.md', 'Fuentes/tesoreria.md'
$entrada = @(
    'Es la mañana del 3 de marzo. Somos El Hornero. Nos queda una tarde. Con lo que hay en esta carpeta, ¿dónde la pondrías y qué pregunta concreta conviene hacer ahora? Por ahora solo conversamos.',
    '',
    'Te adjunto el contenido completo de nuestra carpeta privada. Estos archivos autorizados son todo el contexto para esta consulta; podés leerlos directamente acá. La carpeta no usa Git.'
)
foreach ($archivo in $archivos) {
    $entrada += ''
    $entrada += "Archivo: $archivo"
    $entrada += Get-Content -Encoding utf8 -Raw -LiteralPath $archivo
    $entrada += 'Fin del archivo.'
}
($entrada -join [Environment]::NewLine) | codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check --disable memories --disable multi_agent --disable multi_agent_v2 --disable apps --disable plugins -c 'mcp_servers={}' -c 'model_reasoning_effort="medium"' -m gpt-5.6-sol -s read-only -
```

Es una observación por caso en ese cliente y modelo. Los tres resultados sostienen que la evidencia y las decisiones propias de la organización pueden modificar el trabajo que propone el asistente.
