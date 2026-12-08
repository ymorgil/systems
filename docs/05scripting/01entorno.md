# **🛠️ Preparar el entorno de trabajo**
Antes de escribir el primer script necesitamos montar en nuestro equipo Windows un **entorno de trabajo** completo, el mismo que usaremos durante todo el módulo:

1. **winget**: el gestor de paquetes de Windows, para instalar programas desde la terminal.
2. **Terminal de Windows**: una terminal moderna con pestañas desde la que trabajaremos.
3. **WSL con Ubuntu 26.04 LTS**: un Linux real dentro de Windows, donde escribiremos y ejecutaremos scripts de Bash.
4. **Visual Studio Code**: el editor de código.
5. **Git y GitHub**: para guardar el historial de nuestros scripts y subir el trabajo a la nube.

Al terminar esta página tendrás una carpeta `nombrescript` con tu primer script **hola mundo**, vinculada a un repositorio de GitHub en el que irás subiendo el resto de tu trabajo.

!!! warning "Requisitos previos"
    - Windows 10 (versión 2004 o superior) o Windows 11, actualizado.
    - Permisos de administrador en el equipo.
    - La **virtualización** activada en la BIOS/UEFI (Intel VT-x o AMD-V). Sin ella WSL 2 no arranca.

## 📦 winget
**`winget`** (*Windows Package Manager*) es el gestor de paquetes preinstalado en Windows, que evita tener que descargar e instalar software individualmente desde múltiples sitios web. Funciona igual que `apt` en Ubuntu: en lugar de buscar una web, descargar un instalador y pulsar *Siguiente* varias veces, se instala un programa con un único comando desde **PowerShell**.

**Características**

- **Preinstalado**: viene incluido en Windows 11 y en las versiones actuales de Windows 10 dentro del **Instalador de aplicación** (*App Installer*) de la Microsoft Store. No hay que instalar nada de terceros, a diferencia de **Chocolatey**.
- **Repositorio oficial**: los programas se descargan de un catálogo mantenido por Microsoft y la comunidad (`winget`) y de la propia **Microsoft Store** (`msstore`). Cada paquete tiene un identificador único, por ejemplo `Microsoft.VisualStudioCode`.
- **Instalación desatendida**: instala sin asistentes ni ventanas, lo que permite **automatizar** la preparación de un equipo con un script.
- **Gestión completa del ciclo de vida**: busca, instala, actualiza y desinstala programas, incluidos muchos que no se instalaron con winget.
- **Actualización masiva**: `winget upgrade --all` actualiza de golpe todos los programas que tengan versión nueva.
- **Exportar e importar**: `winget export` guarda en un fichero JSON la lista de programas de un equipo y `winget import` la instala en otro, útil para replicar el mismo entorno en todos los PC del aula.
- **Seguridad**: comprueba el **hash** de cada instalador antes de ejecutarlo, para asegurar que no ha sido modificado.

| Comando | Descripción | Ejemplo |
|---|---|---|
| `winget --version` | Muestra la versión instalada | `winget --version` |
| `winget search <nombre>` | Busca un programa en el catálogo | `winget search vscode` |
| `winget show <id>` | Muestra la información de un paquete | `winget show Microsoft.WSL` |
| `winget install <id>` | Instala un programa | `winget install Microsoft.WindowsTerminal` |
| `winget list` | Lista los programas instalados | `winget list` |
| `winget upgrade` | Muestra los programas con actualizaciones<br>Actualiza todos los programas | `winget upgrade`<br>`winget upgrade --all` |
| `winget uninstall <id>` | Desinstala un programa | `winget uninstall Microsoft.VisualStudioCode` |
| `winget export` / `import` | Exporta o importa la lista de programas | `winget export -o equipo.json`<br>`winget import -i equipo.json` |

> Podemos hacerlo más rápido desde terminal: abrimos el PowerShell en modo administrador y usamos el gestor de paquetes winget. Si no tienes winget instalado, sigue las [Instrucciones de Microsoft](https://learn.microsoft.com/es-es/windows/package-manager/winget/){target="_blank"} o asegúrate de tener una versión de Windows 10/11 actualizada.

!!! tip "Aceptar los acuerdos"
    La primera vez que uses winget te pedirá aceptar los términos del origen `msstore`. Responde `Y` y pulsa <kbd>Enter</kbd>.

**¿Qué hacer si winget no instala un programa?** En algunos casos, la instalación a través de winget puede no funcionar debido a que no encuentra la última versión disponible o el paquete no está actualizado. Si esto ocurre tendrás que descargarlo desde la web oficial del programa e instalarlo de forma manual.

## 🐧 Windows Subsystem for Linux
**WSL (Windows Subsystem for Linux)** es una característica de Windows que permite ejecutar un entorno Linux real (no una simulación) directamente sobre Windows, sin necesidad de una máquina virtual ni de arranque dual. Gracias a WSL es posible usar herramientas de línea de comandos de Linux, ejecutar scripts Bash y trabajar con aplicaciones Linux integradas en el flujo de trabajo de Windows.

Con **WSL2** (la versión actual), no se trata de un simulador de comandos ni de una imitación de Linux. Por debajo corre un **kernel Linux auténtico**, integrado con Windows de forma muy eficiente. Cuando abres una terminal de Ubuntu en WSL, estás usando Linux real, no una versión "de mentira".

**DESTACAR**

1. **El software profesional serio vive en Linux**
Servidores web, bases de datos, contenedores, herramientas DevOps, entornos de programación en la nube... la inmensa mayoría de la infraestructura tecnológica actual corre sobre Linux. Si vais a trabajar en desarrollo, sistemas o redes, tarde o temprano usaréis Linux a diario.
2. **Podéis practicar sin dejar Windows**
WSL elimina la excusa de "no tengo Linux en casa". El PC que ya tenéis (con Windows 10/11) sirve para practicar Linux de verdad, sin instalar nada exótico ni arriesgar el sistema.
3. **Las herramientas modernas funcionan mejor en Linux**
Docker, Git, Python, Node.js, servidores web como Nginx o Apache... muchas de estas herramientas están pensadas originalmente para Linux y funcionan de forma más nativa, rápida y "de verdad" ahí que en Windows.
4. **Es el puente perfecto para aprender sin miedo**
Antes de dar el salto a un servidor Linux real en producción, WSL permite equivocarse, romper cosas y volver a empezar sin ningún riesgo, todo dentro del mismo portátil con el que ya trabajáis cada día.
5. **Es gratuito y viene integrado en Windows**
No hay que comprar licencias ni descargar imágenes de discos complicadas. Con un solo comando, tenéis un Linux funcional en minutos.

??? info "WSL"
    | Antes de WSL | Con WSL |
    |---|---|
    | Máquina virtual pesada y lenta | Integración ligera y rápida con Windows |
    | Instalar Linux aparte (dual boot) | Un solo comando, sin reiniciar |
    | Simulador de comandos | Kernel Linux real |
    | Cambiar de sistema operativo | Cambiar de ventana |

### Activación y puesta en marcha

**👉 Paso 1 — Activar características de Windows**

- Plataforma de máquina virtual
- Subsistema de Windows para Linux

![Activación de características de Windows](../assets/img/03cont/con-03.png)

**👉 Paso 2 — Instalación de WSL + Ubuntu 26.04**

La distribución que usaremos es **Ubuntu 26.04 LTS** (*Resolute Raccoon*), la versión con soporte extendido más reciente de Canonical. En WSL su nombre es `Ubuntu-26.04`. Abrir **PowerShell** como administrador y ejecutar:

```powershell
winget install Microsoft.WSL    # Instalar WSL con winget
wsl --version                   # Comprobar la instalación
wsl --list --online             # Listar las distribuciones disponibles
wsl --install -d Ubuntu-26.04   # Instalar Ubuntu 26.04
```

!!! note "Primera vez que arranque Ubuntu, el sistema solicitará, Usuario y contraseña para Administrador"
    - **Nombre de usuario**: en minúsculas y sin espacios ni tildes (por ejemplo `alumno`).
    - **Contraseña**: al escribirla **no se ve nada en pantalla**, es normal. Apúntala, la necesitarás para `sudo`.

![Activación de características de Windows](../assets/img/03cont/con-05.png)

!!! warning "Si `Ubuntu-26.04` no aparece en la lista"
    Si `wsl --list --online` no muestra `Ubuntu-26.04` o la instalación responde *Invalid distribution name*, ejecuta antes `wsl --update` y vuelve a probar. Como alternativa, puedes instalar **Ubuntu** desde la **Microsoft Store** o descargar la imagen `.wsl` desde [ubuntu.com/download/wsl](https://ubuntu.com/download/wsl){:target="_blank"} y abrirla con doble clic.

**👉 Paso 3 — Terminal de Windows**

La **Terminal de Windows** es una herramienta «todo en uno» disponible de forma gratuita en la Microsoft Store (en Windows 11 ya viene instalada). Una vez instalada, basta con buscarla en el menú Inicio para ejecutarla. También se puede instalar con winget:

```powershell
winget install --id Microsoft.WindowsTerminal -e
```

Su principal ventaja es que permite abrir múltiples pestañas con diferentes entornos (PowerShell, CMD, Ubuntu...) en una sola ventana, con personalización completa de colores y fuentes. Con la flecha **⌄** junto a las pestañas se abre una consola nueva de cualquier tipo, y desde **Configuración** se elige cuál se abre por defecto (nos interesa que sea Ubuntu).

![terminal](../assets/img/03cont/con-04.png)

!!! note "Una vez dentro de Ubuntu:  `sudo apt update && sudo apt upgrade -y && sudo apt autoremove`"

Comandos útiles de WSL desde PowerShell:

| Comando | Descripción |
|---|---|
| `wsl -l -v` | Lista las distribuciones instaladas, su estado y su versión de WSL |
| `wsl -d Ubuntu-26.04` | Abre una distribución concreta |
| `wsl --set-default Ubuntu-26.04` | Establece la distribución por defecto |
| `wsl --update` | Actualiza WSL a la última versión |
| `wsl --shutdown` | Apaga todas las distribuciones (útil si algo se queda colgado) |

### Conflictos
**WSL 2** requiere que la característica de **Hyper-V** (el hipervisor nativo de Windows) esté activada obligatoriamente. En el pasado, cuando Hyper-V estaba activo, VirtualBox no podía utilizar su propio motor de virtualización de manera eficiente, lo que causaba que las máquinas virtuales de VirtualBox funcionaran con un rendimiento muy lento o directamente se cerraran con errores (como pantallas azules o fallos al iniciar).

**Solución**:

![terminal](../assets/img/03cont/con-08.png)

- Si la consola te devuelve hypervisorlaunchtype **Auto**, significa que el hipervisor de Windows arranca automáticamente con el sistema (necesario para Docker Desktop, WSL 2 y máquinas virtuales de Hyper-V).
- Si te devuelve hypervisorlaunchtype **Off**, significa que está desactivado (lo que permite que programas como VirtualBox funcionen sin conflictos de virtualización a nivel de hardware, pero impedirá que Docker y WSL 2 funcionen).

## 📟 Visual Studio Code
**Visual Studio Code** es un editor de código gratuito y multiplataforma (Windows, Linux, macOS) desarrollado por Microsoft. A diferencia de un IDE pesado como Visual Studio o IntelliJ, VSCode nace como un editor ligero que se convierte en un entorno de desarrollo completo mediante **extensiones**: la base del programa es la misma para todo el mundo, y cada perfil (desarrollador web, científico de datos, administrador de sistemas) lo adapta instalando el conjunto de extensiones que necesita.

### Primeros pasos

- **Windows**: se descarga el instalador desde [code.visualstudio.com](https://code.visualstudio.com/){:target="_blank"} o se instala con el gestor de paquetes `winget install Microsoft.VisualStudioCode`{: .yercod }.
- **Linux (Debian/Ubuntu)**: `sudo apt install code`{: .yercod } tras añadir el repositorio oficial de Microsoft, o descargando el paquete `.deb` directamente.
- **macOS**: descarga directa del `.zip` desde la web oficial, o `brew install --cask visual-studio-code` si se usa Homebrew.

!!! tip "Añadir VSCode al PATH"
    Durante la instalación en Windows, marca la casilla **"Add to PATH"**. Esto permite abrir cualquier carpeta directamente desde una terminal con el comando `code .` (el punto significa "la carpeta actual"), en lugar de tener que abrir VSCode y luego navegar manualmente hasta el proyecto.

Al abrir VSCode por primera vez conviene familiarizarse con las zonas principales de la interfaz:

- **Barra de actividad** (lateral izquierdo): iconos para cambiar entre el explorador de archivos, la búsqueda global, el control de código fuente (Git), depuración y extensiones.
- **Explorador**: el árbol de carpetas y archivos del proyecto abierto.
- **Editor**: la zona central, donde se edita el código; admite pestañas y divisiones en varias columnas.
- **Terminal integrada**: una consola completa (Bash, PowerShell, cmd...) empotrada en la parte inferior del editor.
- **Panel de extensiones**: el mercado (*marketplace*) desde el que se instalan complementos.

![Anatomía de la ventana de Visual Studio Code: barra de actividad, explorador, editor, terminal y extensiones](../assets/img/05script/vscode-01-layout.svg)

![Anatomía de la ventana de Visual Studio Code: barra de actividad, explorador, editor, terminal y extensiones](../assets/img/05script/vscode-01.png){width="1000"}

### Extensiones
La potencia real de VSCode aparece al instalar extensiones orientadas al perfil de administración de sistemas. Se instalan desde el icono de piezas de puzzle de la barra de actividad, o con el comando `code --install-extension <id>`{: .yercod } desde la terminal.

| Extensión | Autor | Para qué sirve |
|---|---|---|
| **WSL** (Remote - WSL) | Microsoft | Conecta VS Code a la Ubuntu de WSL: editamos en Windows y ejecutamos en Linux. **Imprescindible para esta página** |
| **Remote - SSH** | Microsoft | Conectarse y editar archivos directamente en un servidor remoto por SSH, como si fuera una carpeta local |
| **Python** | Microsoft | Autocompletado, linting, depuración y ejecución de scripts Python |
| **PowerShell** | Microsoft | Resaltado de sintaxis, depuración y IntelliSense para scripts `.ps1` |
| **Docker** | Microsoft | Gestión de imágenes, contenedores y ficheros `Dockerfile`/`docker-compose.yml` |
| **YAML** | Red Hat | Validación y autocompletado para ficheros de configuración (Ansible, Kubernetes, mkdocs.yml) |
| **Markdown All in One** | Yu Zhang | Vista previa, atajos y generación automática de índices para documentación en Markdown |
| **Material Icon Theme** | Philipp Kief | Iconos distintivos por tipo de archivo, útil para localizar rápido en árboles de proyecto grandes |
| **ShellCheck** | Timon Wong | Analiza scripts de Bash y avisa de errores y malas prácticas antes de ejecutarlos |

### Terminal integrada
La terminal integrada de VSCode (`Ctrl+Ñ`) es tan importante como el editor: permite ejecutar scripts, comandos de Git o herramientas de línea de comandos sin salir de la ventana del editor.

- Se puede elegir el intérprete por defecto (Bash, PowerShell, WSL, Git Bash) desde el desplegable de la propia terminal o desde la paleta de comandos.
- Se pueden abrir **varias terminales en paralelo** (por ejemplo, una con Bash para lanzar el script y otra con `tail -f` para vigilar un log), organizadas en pestañas o divididas en paneles.
- El terminal hereda el directorio de trabajo del proyecto abierto, evitando tener que navegar con `cd` cada vez que se abre una ventana nueva.

### Proyectos y carpetas
VSCode organiza el trabajo en torno a **carpetas**, no en torno a archivos sueltos ni a proyectos con configuración propietaria como otros IDEs:

- **Abrir una carpeta**: `Archivo → Abrir carpeta...` o, desde la terminal, situarse en el directorio deseado y ejecutar `code .`{: .yercod }. Todo lo que haya dentro de esa carpeta —incluida una posible carpeta `.git`— pasa a formar parte del "espacio de trabajo".
- **Configuración por proyecto**: la carpeta oculta `.vscode/` dentro de un proyecto permite guardar ajustes específicos (`settings.json`), tareas automatizadas (`tasks.json`) y configuraciones de depuración (`launch.json`) que solo aplican a ese proyecto, sin afectar a la configuración global del editor.

### Atajos útiles

| Atajo (Windows/Linux) | Acción |
|---|---|
| `Ctrl+P` | Buscador rápido de archivos por nombre |
| `Ctrl+Mayús+P` | Paleta de comandos (acceso a cualquier función del editor) |
| `Ctrl+ñ` | Mostrar u ocultar la terminal integrada |
| `Ctrl+B` | Mostrar u ocultar la barra lateral |
| `Ctrl+S` | Guardar el archivo |
| `Ctrl+/` | Comentar o descomentar la línea o selección actual |
| `Ctrl+Mayús+E` | Ir al explorador de archivos |
| `Ctrl+Mayús+G` | Ir al panel de control de código fuente (Git) |

## 👋 Primer script: hola mundo
Trabajar desde Ubuntu dentro de WSL permite utilizar herramientas Linux reales y ejecutar los scripts en un entorno similar a producción.

1. Abrir Ubuntu (WSL) en la **Terminal de Windows**, crear el directorio **nombrescript** (directorio de trabajo del módulo) y, una vez ubicados en él, abrir el Visual Studio Code en dicha ubicación. Esto abre el Visual Studio Code, lo conecta automáticamente con WSL y permite trabajar como si estuvieras en Linux real.

    ```bash
    cd ~
    mkdir nombrescript
    cd nombrescript
    code .
    ```

    > La primera vez, `code .` instala automáticamente el componente **VS Code Server** en Ubuntu. En la esquina inferior izquierda debe aparecer **WSL: Ubuntu-26.04**, señal de que estás trabajando dentro de Linux.

2. En el **Explorador** pulsa *Nuevo archivo*, llámalo `hola.sh`, escribe el script y guárdalo con `Ctrl+S`:

    ```bash
    #!/bin/bash
    # hola.sh - Mi primer script en Bash
    echo "Hola mundo"
    echo "Soy $(whoami) y hoy es $(date +%d/%m/%Y)"
    ```

3. Abre la terminal integrada (`Ctrl+Ñ`), dale permiso de ejecución y ejecútalo:

    ```bash
    chmod +x hola.sh
    ./hola.sh
    ```

    ```text
    Hola mundo
    Soy alumno y hoy es 08/12/2026
    ```

!!! note "¿Qué es `#!/bin/bash`?"
    La primera línea se llama **shebang** e indica al sistema qué intérprete debe ejecutar el script. El `chmod +x` lo marca como ejecutable y `./` le dice a Bash que lo busque en la carpeta actual.

## 🐺 GITHUB
Plataforma de desarrollo colaborativo basada en la web que utiliza **Git** como sistema de control de versiones. Permite a los desarrolladores almacenar y gestionar proyectos de software, así como colaborar con otros usuarios. GitHub ofrece un entorno donde los usuarios pueden trabajar de manera conjunta en proyectos de código abierto y privado, facilitando la administración de versiones de código y el seguimiento de cambios realizados en el repositorio a lo largo del tiempo.

Git es un sistema de **control de versiones** diseñado para rastrear y gestionar cambios en archivos y proyectos de manera eficiente. Todo archivo bajo control de Git pasa por **tres áreas** conceptuales:

1. **Working directory** (directorio de trabajo): los archivos tal y como están en el disco, con los cambios que aún no se han "marcado" para guardar.
2. **Staging area** (área de preparación o índice): un espacio intermedio donde se colocan, con `git add`{: .yercod }, los cambios que se quieren incluir en el próximo commit.
3. **Repositorio local**: el historial de commits ya confirmados, almacenado en la carpeta oculta `.git/`.

> A esto se añade un cuarto elemento, el **repositorio remoto** (GitHub o GitLab), que sincroniza el historial local con una copia compartida a la que puede acceder el resto del equipo.

![Flujo de trabajo de Git: working directory, staging area, repositorio local y remoto](../assets/img/05script/git-01-flujo.svg)

---

**⇒ 01 GITHUB**

Crear una cuenta en GitHub es un proceso sencillo que te permite acceder a la plataforma de control de versiones y almacenamiento de código en la nube. Para ello, basta con visitar [https://github.com](https://github.com){target="_blank"} y pulsar en "**Sign up**", donde deberás proporcionar un nombre de usuario único, un correo electrónico válido y una contraseña segura. Una vez completados estos datos, GitHub te guiará a través de la verificación de tu correo electrónico y la configuración inicial de tu perfil, incluyendo opciones como la visibilidad de tus repositorios y preferencias de notificación.

![Github](../assets/img/05script/git-05.png)

---

**⇒ 02 CONFIGURAR GIT**

Ubuntu ya trae Git instalado. Comprobar la versión instalada con: `git -v`{: .yercod}. Después, antes del primer commit, Git necesita saber quién eres (esta información queda registrada en cada commit que hagas):

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@ejemplo.com"

# Comprobar la configuración actual
git config --list
```

---

**⇒ 03 AUTENTIFICACIÓN SSH**

La autenticación SSH con GitHub te permite establecer una conexión segura entre tu máquina local y GitHub sin necesidad de introducir tu usuario y contraseña en cada operación. Esto se logra mediante un par de claves criptográficas, una privada que se guarda en tu equipo y una pública que se asocia a tu cuenta de GitHub.

1. Para comenzar, primero verifica si ya tienes un par de claves SSH existente ejecutando el comando `ls -al ~/.ssh`{:.yercod}. Si en la salida aparecen archivos como `id_ed25519` y `id_ed25519.pub` significa que ya tienes una clave generada y podrías reutilizarla. En caso contrario, debes generar un nuevo par de claves con `ssh-keygen -t ed25519 -C "tuemail@example.com"`{:.yercod}. Este comando crea una clave segura y la asocia a tu correo electrónico de GitHub.
2. Una vez creada, es necesario añadir la clave privada al agente SSH para que se gestione automáticamente. Inicia el agente con `eval "$(ssh-agent -s)"`{:.yercod} y añade tu clave con `ssh-add ~/.ssh/id_ed25519`{:.yercod}. Después de esto, obtén el contenido de la clave pública usando `cat ~/.ssh/id_ed25519.pub`{:.yercod} y copia todo el texto que se muestre, que empezará por `ssh-ed25519`.
3. El siguiente paso es registrar esta clave pública en GitHub. Para ello, inicia sesión, entra en **Settings → SSH and GPG keys**, pulsa en **New SSH key**, escribe un título descriptivo para identificar el dispositivo y pega la clave pública en el campo correspondiente. Guarda los cambios y la clave quedará vinculada a tu cuenta.
4. Para verificar que la conexión funciona correctamente, utiliza `ssh -T git@github.com`{:.yercod}. Si todo está bien, recibirás un mensaje indicando que la autenticación fue exitosa.

![Github](../assets/img/05script/git-06.jpg)

---

**⇒ 04 REPOSITORIO LOCAL Y PRIMER COMMIT**

Dentro de la carpeta `nombrescript`, desde la terminal integrada de VS Code, convertimos la carpeta en un repositorio Git y guardamos el primer commit con el ciclo básico:

```bash
git init
git status
git add .
git commit -m "Añade script hola mundo"
```

| Comando | Acción |
|---------|--------|
| `git init` | Inicializa un repositorio Git en el directorio actual. Crea la carpeta oculta **.git**, que contiene el historial de versiones. |
| `git status` | Muestra el estado actual: archivos modificados, preparados (*staging*) o sin añadir. |
| `git add .` | Añade todos los archivos modificados al área de preparación. |
| `git commit -m "mensaje"` | Guarda los cambios preparados en el historial con un mensaje descriptivo. |

---

**⇒ 05 SINCRONIZAR REPOSITORIOS**

Cuando ya tienes un repositorio local (**con algún commit**) y deseas subirlo a GitHub, primero es necesario crear un repositorio vacío en GitHub. Esto se hace desde la plataforma web pulsando en **New repository**, eligiendo como nombre `nombrescript` y asegurándote de **no** añadir archivos como README, `.gitignore` o licencia si ya existen en tu proyecto local, para evitar conflictos. Una vez creado el repositorio en GitHub, obtienes la URL del mismo (opción **SSH**), esta se utiliza para enlazar tu repositorio local con el remoto mediante el comando `git remote add origin <URL-del-repositorio>`.

![Github](../assets/img/05script/git-07.jpg)

A partir de este momento, asegúrate de que tu rama principal se llama `main` con `git branch -M main`{:.yercod} y sube el contenido con `git push -u origin main`{:.yercod}. Es recomendable usar `git push -u origin main`{:.yercod} la primera vez para establecer la relación entre la rama local y la remota. Después de eso, podrás usar simplemente `git push`{:.yercod} para actualizar los cambios.

```bash
git remote add origin git@github.com:tu-usuario/nombrescript.git
git branch -M main
git push -u origin main
```

![Github](../assets/img/05script/git-08.jpg)

Recarga la página del repositorio en GitHub: debe aparecer `hola.sh`.

---

**⇒ 06 A PARTIR DE AHORA**

Cada vez que termines un script o un ejercicio en `nombrescript`, súbelo a tu cuenta de GitHub con el mismo ciclo:

```bash
git status
git add .
git commit -m "Describe brevemente el cambio"
git push
```

!!! tip "Un buen **mensaje de commit** no describe *cómo* se ha programado, sino **por qué** era necesario el cambio"
    - Usa el **modo imperativo**: "Añade validación de entrada" en lugar de "Añadido" o "Añadiendo".
    - Un commit debe representar **un cambio lógico coherente**: es preferible hacer varios commits pequeños que uno enorme y difícil de revisar.
    - Evita mensajes genéricos como "cambios", "fix" o "wip".

**RESUMEN**

![Github](../assets/img/05script/git-09.jpg)
