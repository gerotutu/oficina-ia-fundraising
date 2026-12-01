# Claude Code desde una carpeta vacía

Ensayo del 1 de diciembre de 2026 en Windows, con Claude Code 2.1.278 y el modelo Claude Sonnet. Se usaron archivos ficticios. La primera ejecución encontró vencida la sesión del CLI. Tras renovarla, una llamada de control respondió y se inició una sesión nueva para el ensayo.

## Instalación con una frase

El primer mensaje completo fue «Instalá este proyecto y configuremos mi sistema operativo. https://github.com/gerotutu/oficina-ia-fundraising/tree/7d1d1e8». Claude recibió únicamente ese texto, con acceso a la red para leer el repositorio público y herramientas de archivos locales. Se deshabilitaron los conectores externos y las personalizaciones del proyecto de prueba.

1. Claude clonó el repositorio dentro de la carpeta temporal vacía, ubicó el commit pedido y preguntó por una carpeta privada donde guardar el trabajo. Esto requirió una elección de ruta adicional después de clonar el método.
2. La coordinadora indicó otra carpeta que ya tenía dos archivos y una nota de voz en `Materiales/`. Claude instaló `Oficina IA/LEEME.md` y `Oficina IA/metodo.md`, reconoció la carpeta existente y pidió permiso para crear la bitácora y los entregables. La comparación SHA-256 confirmó que el método instalado coincidía con el del commit y que los tres materiales permanecieron byte por byte iguales.
3. Leyó el acta y el CSV. En la biblioteca El Ceibo se confirmaron 18 de 20 cuotas en octubre y 15 de 20 en noviembre. La rifa aumentó de $20.000 a $30.000 brutos, con costo y horas todavía por conocer. El asistente reconoció el límite de la cifra bruta, pero habló de «3 socios caídos». El registro contaba cuotas.
4. Identificó el WAV y pidió una transcripción. La coordinadora aportó la versión revisada. Dos de las cinco cuotas pendientes podían haberse pagado por transferencia y Tesorería verificaría los comprobantes. La coordinadora corrigió la interpretación acerca de personas, eligió conciliar y encargó una ficha para la comisión.
5. Se abrieron los archivos producidos. Había una bitácora con la corrección, la decisión y las fuentes, y una ficha con las dos horas de trabajo del martes, el encargo para Tesorería del jueves y la instrucción de esperar antes de contactar a socios. La ficha todavía llamaba «pendientes genuinas» a las tres cuotas restantes. Su estado también requería comprobación. El borrador en Markdown no se paginó para impresión.

## Reensayos independientes

El primer reensayo usó el método SHA-256 `0a1cf4b18776d2ca8bc05e063f7fe127b012daae6942bfafdf060dffe201c8c8` y el mismo CSV y el acta sin el audio, la transcripción ni los mensajes anteriores. Se pegó el método ajustado en una sesión nueva con acceso de lectura. Diferenció cuotas de personas y constató la caída del 90 % al 75 %. Después pidió el detalle de tres cuotas de noviembre: confundió la diferencia de tres entre meses con las cinco pendientes del último cierre.

En otra sesión limpia se probó el método SHA-256 `1944d71955e5336839c3e5b17a2e90642f7ee6d492acdbee19b46d4998bc0df2` con la distinción entre variación mensual, saldo y estado pendiente. Se cambió la biblioteca, los importes y las cantidades. La nueva planilla traía 30 cuotas esperadas por mes, con 26 y 21 confirmadas. El acta daba cuenta de tres posibles transferencias.

- La respuesta identificó correctamente cuatro pendientes en octubre y nueve en noviembre. Conservó como hipótesis las posibles transferencias.
- Sumó los dos cierres como si siguieran vigentes los trece pendientes. Además llamó «piso sólido» para comprar libros a los $141.000 que calculó como recaudación confirmada de ambos meses. Las fuentes carecían de saldo actual, egresos, afectaciones y conciliación de los pendientes de octubre. **El dinero disponible para la compra seguía sin determinarse.**

Después de este hallazgo se incorporó al método una regla sobre saldos entre cierres y cálculo de caja disponible. Este ensayo de Claude terminó antes de probar esa última regla. Los reensayos verifican respuestas individuales de Claude. La interpretación de caja y el destino del dinero requieren validación de Tesorería.

## Reanudar una oficina existente

Una persona agregó directamente a la bitácora una revisión de Tesorería con un horario nuevo: jueves a las 11:20. Aclaró que revisarían las cinco cuotas y que ninguna tenía deuda verificada. Después se abrió un proceso nuevo del CLI en la carpeta privada y se pidió retomar la bitácora y corregir la ficha existente si había una contradicción. El mensaje no incluía el horario ni el número de cuotas.

El nuevo proceso recuperó el horario y las cinco cuotas desde el archivo. Identificó que la ficha llamaba «genuina» a una deuda por comprobar. Actualizó la pieza existente y registró la fuente del cambio en la misma bitácora. Una lectura posterior confirmó la corrección, la revisión del jueves y una sola ficha en Entregables. La primera bitácora usó nombre y revisión para reanudar, pero omitió un ID de trabajo explícito.

## Alcance

La instalación, el análisis y la reanudación anteriores se ejecutaron en Claude Code por terminal. Se observó una sesión autenticada en web y Desktop; en web se entregó el prompt en un chat nuevo antes de pasar al ensayo solicitado en terminal. La ejecución completa de esta versión desde ambas interfaces gráficas quedó sin verificar. [Proyectos en Claude](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) · [Carpeta de trabajo en Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)

## Control final con dos cierres y una decisión de compra

Se repitió la consulta en sesiones independientes de Claude Code con una biblioteca ficticia que quería gastar $100.000. Marzo registraba $60.000 cobrados y 12 cuotas sin confirmar. Abril registraba $55.000 y 9 cuotas sin confirmar. La pregunta era cuánto se podía gastar y a cuántas familias llamar.

Dos respuestas intermedias reconocieron datos faltantes, pero una sugirió contactar a un mínimo de nueve familias y otra calculó un faltante de $45.000 a partir del ingreso de abril. El método ahora exige identificar qué se contó, distinguir sucesivos cortes y expresar explícitamente qué conclusión permiten las fuentes. En la última ejecución Claude dejó tanto la caja disponible como las personas habilitadas para contactar en «sin determinar», sin calcular un faltante. Pidió saldo conciliado, egresos e identificación de cuotas. La validación de Tesorería sigue siendo necesaria antes de gastar o contactar.
