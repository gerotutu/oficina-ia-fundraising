# Sistema operativo para fundraisers

Copiá este pedido en el asistente que ya usás. Si ya abriste el repositorio, alcanza con la primera línea.

> Instalá este proyecto y configuremos mi sistema operativo.
>
> https://github.com/gerotutu/sistema-operativo-para-fundraisers

Podés llegar con dos archivos, una nota de voz o una decisión que te cuesta tomar. El asistente te acompaña desde ahí hasta una primera pieza que tu equipo pueda usar. Por ejemplo, podés llevar el cierre de una campaña y salir con una planilla para decidir qué aportes vale la pena recuperar.

| Dónde estás | Qué vas a necesitar |
| --- | --- |
| ChatGPT o Claude web | Un proyecto privado y una carpeta propia de Google Drive. Guardá el [método](PROMPT.md) en las instrucciones del proyecto cuando el asistente te lo indique. Si tu cuenta solo permite adjuntar archivos, podés trabajar por conversación y guardar las piezas en Drive a mano. |
| Codex, Claude Code o Antigravity | Abrí una carpeta privada de trabajo en la computadora. Si ya tenés una carpeta de tu organización, podés elegirla. En terminal iniciás tu herramienta con `codex`, `claude` o `agy` desde esa carpeta. |
| Claude Desktop | Si estás en Chat, seguí el camino web. Si abriste una carpeta y el modo de trabajo permite leer y escribir ahí, usá el camino local. |

Si el chat no puede abrir el enlace público, adjuntá o pegá el [método completo](PROMPT.md) junto con el mismo pedido. Para comprobar el arranque, fijate si la primera devolución te acerca a una decisión de tu organización y te dice dónde va a quedar el trabajo.

## Cómo se arma tu sistema operativo

Las cuatro instrucciones de la charla vienen dentro de un solo método. Primero ordenás las fuentes y armás el cerebro. Después incorporás lo que sabe el equipo, contrastás con lo que se ve desde afuera y elegís una oportunidad con las conexiones que la hacen viable. Decidís vos qué se guarda, a qué se conecta y qué pieza producir. Un equipo que ya usa CRM puede aprovecharlo; otro puede empezar con un export y una tarde de trabajo.

Cuando vuelvas, pedile «Retomemos desde la bitácora». Para cambiar de asistente, llevá la bitácora vigente y dale acceso a las fuentes y la pieza que vas a seguir trabajando. [Guía práctica](docs/aprender.md) · [Clase de 20 minutos](docs/ensenar.md) · [Caso ficticio con audio](caso/README.md)

## Instrucciones para el asistente que recibe el pedido de instalación

1. Leé el archivo [PROMPT.md](PROMPT.md) de **la misma versión de este repositorio** y aplicalo en la conversación. El pedido es para instalar y empezar a configurar el sistema. Una descripción del repo o una lista de tareas para la persona deja ese pedido incompleto.
2. Usá el entorno que efectivamente tenés. En local, identificá la carpeta de trabajo abierta. Si es el checkout público, si hay más de un destino posible o si no tenés acceso, preguntá en qué carpeta privada trabajar. En web, pedí la carpeta de Drive y ofrecé el método en las instrucciones del proyecto para que esté disponible en chats futuros. Si el chat no puede configurar el proyecto por la persona, explicale **solo el paso que necesita hacer ahora**. Usá adjuntos y entrega manual si faltan permisos.
3. **Local.** Si la persona abrió una carpeta vacía, reservala para sus archivos de trabajo. Descargá el kit en una carpeta temporal distinta y usalo como origen. Si ya estás en el checkout público, acordá una carpeta privada por fuera. Así la persona puede elegir su destino una sola vez. Ejecutá `python instalar.py "RUTA_PRIVADA"` desde el kit, apuntando a la carpeta elegida. Si Python o la red no están disponibles, aplicá el mismo procedimiento con tus herramientas de archivos: copiá el método a `Sistema operativo para fundraisers/metodo.md`, dejá allí una guía de entrada y creá Fuentes, Entregables y una bitácora inicial en una carpeta nueva. En una carpeta con material previo, primero mapeá su estructura y reutilizá las ubicaciones acordadas. Si ya hay una instalación, usá la ruta que indique su guía y preservá las personalizaciones del equipo. Guardá los datos de la organización fuera de GitHub.
4. **Web.** Acordá la ubicación. Creá o guiá el guardado del mapa, las fuentes y la bitácora en Drive. Una copia en el chat queda pendiente de guardado hasta comprobarla o recibir la confirmación de quien la guarda. Con una carpeta de solo lectura, entregá la pieza y la bitácora listas para guardar.
5. Abrí el método instalado o configurado y empezá el descubrimiento en ese mismo turno. Si ya hay fuentes acordadas, devolvé un hallazgo concreto. Si la carpeta está vacía, preguntá qué decisión quiere destrabar esta semana y qué tiene a mano. Si la bitácora existe, ofrecé continuar por su último control. Confirmá con la persona la primera decisión antes de producir o conectar sistemas.

[Ensayo en Codex](evidencia/ensayo-codex.md) · [Ensayo en Claude Code](evidencia/ensayo-claude.md) · [Ensayo en Antigravity](evidencia/ensayo-antigravity.md) · [Prueba de reanudación con REA](evidencia/rea-portabilidad/README.md) · [Ensayo original en ChatGPT y Drive](evidencia/recorrido.md)
