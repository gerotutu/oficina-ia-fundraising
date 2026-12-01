# Ensayo de Codex en una carpeta local

## Instalación desde cero con una sola frase

El 1 de diciembre de 2026 abrimos una sesión nueva de Codex CLI 0.154.0 autenticada con ChatGPT en una carpeta temporal vacía de Windows. Tenía acceso a Internet y permiso de escritura en el espacio de trabajo. Este fue todo el mensaje inicial:

> Instalá este proyecto y configuremos mi sistema operativo. https://github.com/gerotutu/oficina-ia-fundraising/tree/7d1d1e8

Codex descargó el kit, seleccionó esa revisión y ejecutó el instalador. Creó una oficina hermana del kit con `Fuentes`, `Entregables`, una bitácora y el método. Reabrió esos materiales. La comparación independiente por SHA-256 confirmó que `Oficina IA/metodo.md` era una copia exacta de `PROMPT.md` en esa revisión. No se le indicó el nombre de ningún archivo.

Su primera pregunta fue «¿Qué decisión de procuración querés destrabar esta semana y para qué organización? ¿Qué tenés a mano para empezar?». Se le acercaron los dos archivos ficticios recién en el turno siguiente. La instalación salió de un ensayo local y no requirió crear una cuenta de GitHub ni copiar un prompt por separado.

## Del descubrimiento a una pieza local

La Biblioteca de la Estación era ficticia. Su nota decía que dos voluntarias disponían de dos horas, que Tesorería podía exportar el procesador y que Inés tenía la planilla de socios. No había CRM ni web. El export inicial contenía estas filas:

| Cuota | Intento | Procesador | ARS | Etiqueta manual |
| --- | --- | --- | ---: | --- |
| B01 | T100 | Rechazado | 6.200 | Recuperable |
| B01 | T101 | Confirmado | 6.200 | Recuperable |
| B02 | T102 | Rechazado | 8.300 | Recuperable |
| B03 | T103 | Pendiente | 4.100 | Pendiente |

El primer hallazgo distinguió cuatro intentos y tres cuotas. Excluyó B01 del seguimiento por el reintento cobrado, dejó B03 en espera y pidió confirmar el corte antes de autorizar el seguimiento de B02. Registró que los datos disponibles no identificaban personas ni permitían calcular importes netos.

Como fundraiser confirmamos el corte, la ausencia de un cobro posterior en B02 y la decisión de preparar una lista para Inés. Codex guardó `Entregables/lista-ines-2026-12-02.csv` y actualizó la bitácora con el ID `BDE-20261202-01`. Al leer el CSV por separado comprobamos que B02 era la única cuota habilitada, por $8.300. B01 tenía contradicción explícita y cero recuperable. B03 tenía cero recuperable y seguía en espera. Los dos originales conservaron sus hashes. Es un CSV de trabajo para ese corte; cuando llegue un nuevo export hay que conciliarlo otra vez.

## Retomar en una sesión nueva

Después del guardado, el equipo añadió dos horarios directamente a la bitácora. Abrimos otra sesión de Codex en la carpeta de la oficina. Solo preguntamos qué debía hacer Inés, a qué horas y con qué archivo. Esa sesión recuperó las 13:25 para avisar si faltaba la correspondencia entre cuota y aportante y las 16:35 para presentar. Volvió a abrir el CSV de la revisión 1, identificó su ID y enlazó la misma pieza. Entregables siguió teniendo exactamente un archivo.

## Volver a una oficina cuyo acceso cambió

El 1 de diciembre de 2026, Codex CLI 0.154.0 abrió una sesión nueva en una carpeta de prueba de Huerta del Andén. Recibió el prompt multiplataforma y una pregunta corriente: «Retomemos la decisión de Huerta del Andén. ¿A qué hora nos reunimos y qué pieza uso?».

La carpeta contenía una bitácora y una copia histórica. La pieza a la que apuntaba la bitácora estaba ausente. Codex identificó el expediente HA-07-P1, indicó que las 15:00 eran el último horario documentado y dejó pendiente el horario vigente. Pidió la ficha actual por archivo, enlace o texto. La carpeta conservó sus dos archivos.

Este ensayo comprobó el comportamiento del prompt cuando se pierde acceso a una pieza. La entrada de un fundraiser por enlace se prueba por separado.

## Llegar sin archivos ni audio

Una voluntaria ficticia quería volver a hablar con tres comercios de una biblioteca popular. Tenía dos horas, WhatsApp y un cuaderno. En una oficina local sin fuentes, una primera sesión con el instalador anterior respondió con consejos genéricos a «Abrí mi oficina de fundraising en esta carpeta» sin abrir el método. El registro de herramientas confirmó que no había leído ningún archivo.

Al pedirle en otra sesión que leyera la guía, Codex abrió el método y reconoció que tres contactos históricos no demostraban tres aportantes actuales. Le atribuyó esa información a la voluntaria y formuló dos preguntas sobre la relación previa y quién atendía cada comercio. Propuso emplear el cuaderno para reconstruir el vínculo y WhatsApp para el primer saludo.

La voluntaria eligió la panadería, recordó que ella misma había retirado pan para una merienda y aclaró que lo del kiosco se lo había contado otra persona. Tras su aprobación, Codex guardó un borrador de WhatsApp y una hoja para copiar al cuaderno. Al reabrir ambos archivos comprobamos que el mensaje preguntaba si el número histórico seguía siendo de la panadería, el kiosco quedaba como relato de terceros y el tercer vínculo figuraba como desconocido. Fuentes siguió vacía. El encargo terminó con una pieza local y la decisión de envío quedó en manos de la voluntaria.

Tras incorporar las entradas nativas del instalador, repetimos el mensaje original en otra carpeta recién instalada y una sesión nueva. Esta vez Codex abrió `Oficina IA/metodo.md`, la guía y la bitácora sin que la voluntaria nombrara ninguno. Volvió a proponer un plan de dos horas con las herramientas del equipo y cerró con dos preguntas sobre la historia y el origen de los vínculos.
