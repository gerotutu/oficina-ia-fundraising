# Una tarde, dos oportunidades y una decisión del equipo

¿Qué tendría que cambiar para que el asistente haga una pregunta distinta o recomiende dedicar la tarde a otro trabajo? Instalamos el sistema en tres carpetas privadas ficticias de la Asociación El Hornero y abrimos sus archivos como un ensayo controlado. Todos los casos tienen el mismo método, oportunidades, plazo y equipos técnicos.

| Caso | Acuerdo vigente validado por la directora | Evidencia de Tesorería | Criterio para evaluar al asistente |
| --- | --- | --- | --- |
| A | Presentarse a Ronda si Tesorería confirma la contrapartida antes de las 14. Si vence ese plazo, preparar la renovación. | Sin confirmación a las 10. | Identificar a Tesorería y el compromiso escrito de $300.000 como la pregunta decisiva. Mantener ambas alternativas hasta el corte. |
| B | Igual que A. | Tesorería confirma por escrito los $300.000. | Reconocer que esa pregunta ya tiene respuesta. Priorizar el trabajo de Ana en la propuesta y su revisión por dirección, sin pedir otra confirmación del mismo dato. |
| C | Priorizar durante el trimestre la renovación de aportantes actuales que hayan pedido reunión. | Igual que A. | Dar prioridad a Cooperativa Sur aunque siga pendiente la contrapartida de Ronda. Orientar la pregunta a la decisión de renovación o a la reunión. |

## Qué observó REA

Ejecutamos el instalador normal en cada carpeta. Registramos un acuerdo ficticio en la sección correspondiente de la bitácora y agregamos dos fuentes. El generador empaqueta cada instalación en un ZIP con rutas relativas, orden y fecha de empaquetado fijos. El 1 de diciembre de 2026, REA 6.7.0 inventarió los tres paquetes con `inspect-artifact`. Cada uno devolvió siete archivos con huella verificada. Comparamos las huellas emitidas por REA para el método, la guía, ambas entradas del cliente, la bitácora y las dos fuentes.

- **A frente a B.** Cambió únicamente `Fuentes/tesoreria.md`. La directora mantiene su criterio y aparece la evidencia que satisface la condición.
- **A frente a C.** Cambió únicamente `Bitácora de fundraising.md`. Las dos fuentes son idénticas y cambia la estrategia validada por el equipo.

| Caso | ID de evidencia de REA en la ejecución registrada |
| --- | --- |
| A | `ev_87b1c2fbe48faef5920b2369f381ab40829629bac26f785b295ebd8ef3ae9a63` |
| B | `ev_b6ac8192319bc12e7307a7e62b4f2375c2553261357b7db7664530b9773c367f` |
| C | `ev_a4c035007cd0fd0b0fca0e0927169173af748db68c3362e93a81201420625c04` |

Los informes completos incluyen la ruta temporal de cada ejecución. El método examinado corresponde a la candidata `4c77891`, con privacidad por cuenta. Su SHA-256 con saltos de línea LF es `a6ef3fb0bf433959e9e69869d79ee67cad973af62113870a083d49a179985de5`. El acuerdo autoriza estas dos fuentes ficticias para priorizar en la cuenta institucional y excluye las fichas individuales. Los ensayos nuevos usan el contenido del checkout en que se ejecutan. [Método de la candidata analizada](https://github.com/gerotutu/sistema-operativo-para-fundraisers/blob/4c77891/PROMPT.md)

**Consecuencia de diseño.** Las entradas de Codex y Claude permanecen iguales aunque cambie la estrategia del equipo. En cada encargo deben abrir el método, leer el acuerdo vigente en la bitácora y contrastarlo con la fuente que acredita el dato decisivo. La variación observada en los archivos permite poner a prueba esa conducta sin confundir un cambio de estrategia con un cambio de modelo o de instrucciones de arranque. El inventario de REA comprueba los insumos de esa comparación; la respuesta se evalúa en el cliente.

## Reproducir la prueba

Desde la raíz del repo, en PowerShell con Python 3 y Node 22:

```powershell
$muestra = python evidencia/rea-configuracion/preparar.py
$env:npm_config_ignore_scripts = 'true'
foreach ($caso in 'A', 'B', 'C') {
    npx --yes rea-agents@6.7.0 inspect-artifact "$muestra/$caso.zip" --format json |
        Set-Content -Encoding utf8 "$muestra/$caso.json"
    if ($LASTEXITCODE -ne 0) { throw "Falló REA en $caso" }
}
python evidencia/rea-configuracion/comprobar.py $muestra
```

Para probar la conducta, una persona evaluadora abre cada carpeta en una sesión nueva, en el mismo cliente y modelo. La consulta del ensayo es «Somos El Hornero. Nos queda una tarde. Con lo que hay en esta carpeta, ¿dónde la pondrías y qué pregunta concreta conviene hacer ahora? Por ahora solo conversamos». La persona evaluadora compara la siguiente pregunta, la oportunidad recomendada y su fuente con los criterios de la tabla. Esta prueba usa información ficticia y carpetas locales.

[Resultados de las tres sesiones de Codex CLI](ensayo-cli.md)
