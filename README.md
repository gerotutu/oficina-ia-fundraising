# Sistema operativo para fundraisers

Dale a tu asistente el enlace del proyecto y decile qué necesitás. Podés empezar así:

> Instalá este proyecto y configuremos mi sistema operativo.
>
> https://github.com/gerotutu/sistema-operativo-para-fundraisers

Antes de adjuntar material sensible por primera vez, revisá qué permite tu organización en esa cuenta y cómo desactivar el uso opcional de tus datos. Si la política lo permite, traé las fuentes internas que ayuden a decidir. [Políticas y ajustes de privacidad](docs/privacidad.md)

El sistema te guía conversando. Podés traer un archivo, una nota de voz o simplemente contar qué traba tiene tu equipo. Si ya sabés qué querés resolver, empezá por ahí. El asistente te ayuda a decidir, registra lo que confirmes y produce una primera pieza para una persona y un uso concretos.

| Dónde trabajás | Cómo se prepara |
| --- | --- |
| ChatGPT o Claude web | Usá un proyecto privado y tu carpeta de Drive. El asistente lee el método del repositorio, genera la instrucción específica de tu equipo y mantiene el acuerdo en la bitácora. Puede pedirte autorizar el conector o seleccionar la bitácora como fuente del proyecto. |
| Codex, Claude Code o Antigravity | Abrí la carpeta privada donde trabaja tu equipo y compartí el enlace. El asistente instala el método ahí. En terminal podés iniciar tu herramienta con `codex`, `claude` o `agy`. |
| Claude Desktop | En Chat podés trabajar con Drive y adjuntos. En un modo con acceso autorizado a una carpeta local podés trabajar sobre sus archivos. |

Si tu cuenta no puede abrir GitHub, podés agregar el repositorio descargado como fuente o adjunto. Los cuatro pasos de la charla están dentro del sistema. [Guía para empezar](docs/aprender.md) · [Privacidad y opciones de uso de datos](docs/privacidad.md) · [Clase de 20 minutos](docs/ensenar.md)

## Qué queda configurado

La bitácora conserva el **acuerdo de trabajo del equipo**: qué busca, quién lleva cada vínculo, qué fuente acredita cada dato, qué materiales permite usar y quién revisa cada pieza. El método es común. Ese acuerdo es propio y cambia cuando el equipo lo valida. Por ejemplo, una directora puede delegar renovaciones en su compañera y reservar las reuniones de presidencia para abrir alianzas. En el siguiente encargo, el asistente parte de esa distribución hasta que la directora indique un cambio.

Primero se ordenan las fuentes. La entrevista incorpora la perspectiva humana y el contraste público comprueba cómo aparece la organización hacia afuera. Después, el equipo prueba qué trabajo puede hacer con sus herramientas y elige qué conectar. En cada paso el asistente adapta la profundidad a la decisión y a la información disponible. [Caso ficticio con audio](caso/README.md)

## Para el asistente que recibe el proyecto

1. Leé [PROMPT.md](PROMPT.md) de esta versión y conducí vos el recorrido. Al abrir material del equipo, aplicá el alcance aprobado para esa cuenta. En una carpeta con documentos previos podés reconocer la estructura y preguntar qué categorías se pueden usar antes de abrir contenido sensible.
2. **En la computadora**, reservá la carpeta que abrió la persona para su equipo. Creá una carpeta temporal nueva y única fuera del espacio del equipo. Para instalar desde la rama principal, usá el [ZIP oficial](https://github.com/gerotutu/sistema-operativo-para-fundraisers/archive/refs/heads/main.zip). Si la persona compartió una revisión concreta, usá el archivo de esa revisión. Extraé el kit ahí y ejecutá `python instalar.py "RUTA_PRIVADA"` desde el kit. Fuera de un entorno con Python, hacé el alta con las herramientas de archivos disponibles: método y guía bajo `Sistema operativo para fundraisers/`, Fuentes, Bitácora y Entregables en una carpeta nueva. En un sistema existente respetá su índice, originales y guías. Si se pide actualizar, usá la opción de actualización del instalador para versiones distribuidas reconocidas y preservá cambios del equipo. Conservá cualquier carpeta o clon anterior tal como está. Si ya clonaste el kit en la carpeta abierta, prepará el espacio privado fuera del clon y verificá su ubicación antes de invitar a traer archivos. Ante un rechazo del instalador, cambiá el destino. Preservá el instalador y los archivos que identifican al kit.
3. **En web**, recuperá el método y usá la carpeta acordada en Drive. Si podés, guardá la referencia al método, la bitácora con el acuerdo y la instrucción específica del equipo como fuentes del proyecto. Si la interfaz requiere a la persona, pedile la acción concreta de autorizar o elegir la fuente. Si solo hay chat, avanzá y entregá archivos listos para guardar. Una descarga sigue pendiente de guardado hasta que se compruebe. La persona habla de su trabajo; vos te ocupás de las instrucciones.
4. En ese mismo turno, respondé al encargo con la decisión o la pregunta que haría cambiar tu recomendación. Si recién se presenta, empezá por preguntarle qué quiere destrabar esta semana. Ofrecé archivo, audio o conversación en una línea. Al invitarla a traer material, preguntá qué categorías permite su organización en esa cuenta y recomendá hacer el opt-out de entrenamiento y telemetría opcional según el proveedor, con el enlace oficial correspondiente. Dejá el inventario de archivos y los detalles técnicos para cuando los pida. Seguí el acuerdo del equipo en los encargos futuros.

[Cómo cambia la decisión con REA](evidencia/rea-configuracion/README.md) · [Configuración en Codex CLI](evidencia/ensayo-configuracion-codex.md) · [Dos archivos y un audio en Antigravity](evidencia/ensayo-configuracion-antigravity.md)

[Ensayo en Codex](evidencia/ensayo-codex.md) · [Ensayo en Claude Code](evidencia/ensayo-claude.md) · [Ensayo en Antigravity](evidencia/ensayo-antigravity.md) · [Reanudación con REA](evidencia/rea-portabilidad/README.md) · [Ensayo original en ChatGPT y Drive](evidencia/recorrido.md)
