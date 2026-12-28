# 📘 Apuntes ADD { .apuntes-add }
Esta página reúne los apuntes de scripting del módulo **ADD**. Primero montamos en nuestro equipo Windows un **entorno de trabajo** completo, después aprendemos a programar en Bash y, al final, guardamos el trabajo en GitHub:

1. **winget**: el gestor de paquetes de Windows, para instalar programas desde la terminal.
2. **Terminal de Windows**: una terminal moderna con pestañas desde la que trabajaremos.
3. **WSL con Ubuntu 26.04 LTS**: un Linux real dentro de Windows, donde escribiremos y ejecutaremos scripts de Bash.
4. **Visual Studio Code**: el editor de código.
5. **Scripting en Bash**: comandos, variables, estructuras de control y funciones.
6. **Git y GitHub**: para guardar el historial de nuestros scripts y subir el trabajo a la nube.
7. **Markdown**: para documentar los scripts y escribir el `README` de cada repositorio.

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

## 🐧 WSL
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

### Activación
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

#### Conflictos
**WSL 2** requiere que la característica de **Hyper-V** (el hipervisor nativo de Windows) esté activada obligatoriamente. En el pasado, cuando Hyper-V estaba activo, VirtualBox no podía utilizar su propio motor de virtualización de manera eficiente, lo que causaba que las máquinas virtuales de VirtualBox funcionaran con un rendimiento muy lento o directamente se cerraran con errores (como pantallas azules o fallos al iniciar).

**Solución**:

![terminal](../assets/img/03cont/con-08.png)

- Si la consola te devuelve hypervisorlaunchtype **Auto**, significa que el hipervisor de Windows arranca automáticamente con el sistema (necesario para Docker Desktop, WSL 2 y máquinas virtuales de Hyper-V).
- Si te devuelve hypervisorlaunchtype **Off**, significa que está desactivado (lo que permite que programas como VirtualBox funcionen sin conflictos de virtualización a nivel de hardware, pero impedirá que Docker y WSL 2 funcionen).

## 📟 VS Code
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

![Anatomía de la ventana de Visual Studio Code: barra de actividad, explorador, editor, terminal y extensiones](../assets/img/05script/vscode-02.png){width="1000"}

#### Terminal integrada
La terminal integrada de VSCode (`Ctrl+Ñ`) es tan importante como el editor: permite ejecutar scripts, comandos de Git o herramientas de línea de comandos sin salir de la ventana del editor.

- Se puede elegir el intérprete por defecto (Bash, PowerShell, WSL, Git Bash) desde el desplegable de la propia terminal o desde la paleta de comandos.
- Se pueden abrir **varias terminales en paralelo** (por ejemplo, una con Bash para lanzar el script y otra con `tail -f` para vigilar un log), organizadas en pestañas o divididas en paneles.
- El terminal hereda el directorio de trabajo del proyecto abierto, evitando tener que navegar con `cd` cada vez que se abre una ventana nueva.

#### Proyectos y carpetas
VSCode organiza el trabajo en torno a **carpetas**, no en torno a archivos sueltos ni a proyectos con configuración propietaria como otros IDEs:

- **Abrir una carpeta**: `Archivo → Abrir carpeta...` o, desde la terminal, situarse en el directorio deseado y ejecutar `code .`{: .yercod }. Todo lo que haya dentro de esa carpeta —incluida una posible carpeta `.git`— pasa a formar parte del "espacio de trabajo".
- **Configuración por proyecto**: la carpeta oculta `.vscode/` dentro de un proyecto permite guardar ajustes específicos (`settings.json`), tareas automatizadas (`tasks.json`) y configuraciones de depuración (`launch.json`) que solo aplican a ese proyecto, sin afectar a la configuración global del editor.

#### Atajos útiles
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

### 👋 Hola mundo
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

## 🖥️ Scripting en Bash
El **scripting** consiste en la creación y ejecución de secuencias de comandos que automatizan tareas, estos  suelen estar escritos en lenguajes de alto nivel como Python, Ruby, Perl, JavaScript o Shell, y permiten agilizar procesos repetitivos. Son fáciles de aprender y usar, se escriben dinámicamente sin necesidad de un archivo de punto de entrada y se pueden ejecutar directamente en una terminal. 

**Características**

- **Interactividad**: Permite la ejecución de comandos uno por uno.
- **Automatización**: Permite crear scripts para tareas repetitivas que permiten la administración de sistemas y redes como copias de seguridad, actualización de sistemas, etc.
- **Usabilidad**: Es ampliamente utilizado en servidores para administrar sistemas y realizar tareas de mantenimiento.

### Comandos
| Comando | Descripción | Ejemplo |
|---|---|---|
|**Navegación de Directorios**{:.yerbold}|||
| `pwd` | Muestra la ruta actual | `pwd` |
| <br>`ls` | Lista los archivos y carpetas en el directorio actual<br>Lista con detalles <br>Muestra archivos ocultos| `ls`<br>`ls -l` <br>`ls -a` |
| <br>`cd` | Cambia al directorio especificado <br> Retrocede un nivel en el árbol de directorios <br> Cambia al directorio principal del usuario | `cd /var/www` <br> `cd ..`<br>`cd ~` |
|**Gestión de Archivos y Directorios**{:.yerbold}|||
| `touch <archivo>` | Crea un archivo vacío | `touch notas.txt` |
| `mkdir <directorio>` | Crea un nuevo directorio | `mkdir proyectos` |
| `rm` | Elimina un archivo <br> Elimina un directorio y su contenido recursivamente | `rm archivo.txt`<br> `rm -r carpeta_vieja`|
| `cp <origen> <destino>` | Copia archivos o directorios | `cp notas.txt copia_notas.txt` |
| `mv <origen> <destino>` | Mueve o renombra archivos o directorios | `mv documento.txt /tmp/` |
|**Visualización y Edición de Archivos**{:.yerbold}|||
| `cat <archivo>` | Muestra el contenido completo de un archivo | `cat /etc/hosts` |
| `head <archivo>` | Muestra las primeras 10 líneas de un archivo | `head -n 5 log.txt` |
| `tail <archivo>` | Muestra las últimas 10 líneas de un archivo | `tail -f /var/log/syslog` |
| `nano <archivo>` | Edita el archivo usando el editor de texto `nano` | `nano config.json` |
|**Redirección y Pipes**{:.yerbold}|||
| `>` | Redirecciona la salida a un archivo (sobrescribiendo) | `echo "Hello" > archivo.txt` |
| `>>` | Redirecciona la salida y la añade al final del archivo | `echo "Nueva línea" >> archivo.txt` |
| `<` | Toma la entrada desde un archivo | `sort < lista.txt` |
| `|` | Pasa la salida de un comando como entrada de otro | `cat archivo.txt | grep "texto"` |
|**Búsqueda**{:.yerbold}|||
| `grep <texto> <archivo>` | Busca texto específico dentro de un archivo <br> Búsqueda sin distinguir mayúsculas/minúsculas| `grep "ERROR" app.log`<br> `grep -i "texto" archivo.txt` |
| `find <directorio> -name <nombre>` | Busca archivos o directorios por nombre | `find . -name "*.pdf"` |
|**Procesamiento de Texto**{:.yerbold}|||
| `awk` | Procesamiento y análisis de texto en función de patrones | `awk '{print $1}' archivo.txt`<br>`awk '/patrón/ {print $0}' archivo.txt`<br>`awk -F , '{print $2}' archivo.csv` |
| `cut` | Extrae secciones de cada línea de un archivo o entrada estándar | `cut -d: -f1 /etc/passwd`<br>`cut -c1-5 archivo.txt`<br>`cut -f2 archivo.txt` |
| `sed` | Editor de flujo para realizar sustituciones y manipulaciones de texto | `sed 's/patrón/nuevo_texto/g' archivo.txt`<br>`sed -n '2,4p' archivo.txt`<br>`sed '/^$/d' archivo.txt` |
|**Alias**{:.yerbold}|||
| `alias nombre='comando'` | Crea un alias para un comando | `alias ll='ls -la'` |
| `unalias nombre` | Elimina un alias existente | `unalias ll` |
|**Comandos Útiles**{:.yerbold}|||
| `echo <texto>` | Muestra un texto en la terminal | `echo "Hola mundo"` |
| `date` | Muestra la fecha y hora actual | `date` |
| `clear` | Limpia la pantalla de la terminal | `clear` |
| `history` | Muestra el historial de comandos ejecutados | `history` |
| `whoami` | Muestra el usuario actual en la sesión | `whoami` |
| `uname -a` | Muestra información detallada del sistema | `uname -a` |
| `df -h` | Muestra el uso de espacio en disco de forma legible | `df -h` |
| `du -h <archivo/directorio>` | Muestra el tamaño de un archivo o directorio | `du -h /var/log` |
| `uptime` | Muestra el tiempo que el sistema ha estado activo | `uptime` |
|**Permisos**{:.yerbold}|||
| `chmod <permisos> <archivo>` | Cambia los permisos de acceso de un archivo | `chmod 755 script.sh`<br>`chmod +x script.sh`<br>`chmod -r archivo.txt` |
| `chown <usuario>:<grupo> <archivo>` | Cambia el propietario y/o grupo de un archivo o directorio | `chown usuario archivo.txt`<br>`chown usuario:grupo archivo.txt`<br>`chown -R usuario:grupo /var/www` |
| `chgrp <grupo> <archivo>` | Cambia el grupo al que pertenece un archivo o directorio | `chgrp grupo archivo.txt`<br>`chgrp -R grupo /directorio` |
| `umask <máscara>` | Establece los permisos por defecto para nuevos archivos/directorios | `umask 022`<br>`umask 077` |
|**Redes**{:.yerbold}|||
| `ping <dirección>` | Prueba la conectividad de red con un host | `ping google.com` |
| `ifconfig` | Muestra la configuración de red (sistemas legados) | `ifconfig` |
| `ip addr` | Muestra la configuración de red en sistemas modernos | `ip addr` |
| `curl <URL>` | Realiza solicitudes HTTP y descarga contenido | `curl https://api.example.com` |
| `wget <URL>` | Descarga archivos directamente desde Internet | `wget https://example.com/file.zip` |
| `ssh usuario@host` | Inicia una conexión remota segura por SSH | `ssh root@192.168.1.1` |
| `scp <origen> <destino>` | Copia archivos de forma segura entre hosts | `scp foto.jpg usuario@servidor:/ruta/` |
| `netstat -tuln` | Muestra las conexiones de red activas y puertos en uso | `netstat -tuln` |
|**Gestión de Procesos**{:.yerbold}|||
| `ps` | Muestra los procesos en ejecución | `ps aux` |
| `top` | Muestra una lista dinámica y en tiempo real de los procesos | `top` |
| `kill <PID>` | Termina un proceso utilizando su ID de proceso (PID) | `kill 1234` |
| `killall <nombre>` | Termina todos los procesos asociados a ese nombre | `killall firefox` |

#### Wildcards
| Comodín | Significado                                 | Ejemplo             | Coincidencias típicas             |
|---------|---------------------------------------------|---------------------|-----------------------------------|
| `*`     | Cualquier cantidad de caracteres (incluido ninguno) | `*.txt`             | `nota.txt`, `resumen.txt`, etc.   |
| `?`     | Un solo carácter (cualquiera)               | `archivo?.log`      | `archivo1.log`, `archivoA.log`    |
| `[abc]` | Un solo carácter que sea `a`, `b` o `c`     | `file[123].txt`     | `file1.txt`, `file2.txt`, etc.    |
| `[a-z]` | Un solo carácter en ese rango               | `letra[a-z].sh`     | `letraa.sh`, `letrab.sh`, etc.    |
| `[!abc]` o `[^abc]` | Cualquier carácter excepto `a`, `b` o `c` | `file[!0-9].txt`     | `filea.txt`, `file_.txt`, etc.    |
| `{uno,dos}` | Expansión de lista, separado por comas  | `echo {uno,dos}`    | `uno dos` (expande ambas opciones)|
| `{1..3}` | Expansión de rango numérico o alfabético   | `file{1..3}.txt`    | `file1.txt`, `file2.txt`, `file3.txt` |

### Estructura
Un script de Bash no es más que una lista de comandos guardada en un archivo, pero lo que convierte esa lista en un **programa** capaz de tomar decisiones y adaptarse a distintas situaciones son sus **estructuras de control**. Este apartado las presenta separadas por tipo —secuenciales, condicionales, repetitivas y funciones— porque cada una resuelve un problema distinto y conviene tenerlas bien diferenciadas antes de empezar a combinarlas en scripts reales de administración de sistemas.

![Los cuatro tipos de estructura de control en un script Bash: secuencial, condicional, repetitiva y función](../assets/img/05script/bash-flujo-control.svg)

- **Estructura secuencial**: ejecución de instrucciones en el orden en que aparecen, sin saltos ni repeticiones.
- **Estructura condicional**: bloque de código que se ejecuta solo si se cumple (o no) una condición (`if`, `case`).
- **Estructura repetitiva (bucle)**: bloque de código que se ejecuta varias veces (`for`, `while`, `until`).
- **Función**: bloque de código con nombre propio, reutilizable y que puede recibir parámetros.

#### Sintaxis
En **GNU/Linux**, los scripts suelen tener extensiones como .bash o **.sh** (no obligatorias), y es importante incluir la primera línea `#!/bin/bash`{:.yercod} para que funcionen correctamente. 
  ```bash
  #!/bin/bash
  #!/bin/ksh
  #!/bin/csh
  ```

**Pasos para crear un script**

1. Abrir editor de texto.  
2. Escribir el código (incluir `#!/bin/bash`).  
3. Guardar el archivo con extención .sh. 
4. Dar permisos de ejecución (`chmod +x script.sh`{:.yercod}).  
5. Ejecutarlo. `bash script.sh `{:.yercod} 

**Buenas prácticas y recomendaciones para Bash**

- Usar comentarios claros con `#`.  
- Definir variables al inicio del script y hacerlas adaptables (rutas relativas, variables de entorno).  
- Respetar identado y espacios; Bash no obliga a tabulaciones pero sí hay que cuidar los espacios.  
- Cerrar siempre bucles y condiciones.  
- Plantear la lógica en pseudocódigo antes de implementarla.  
- Seguir un criterio nemotécnico para nombres de variables y funciones.  
- Añadir README si el proyecto o script es complejo.  
- Usar la forma correcta según sea `[ ]`, `[[ ]]` o `(( ))`.  
- Para funciones, mostrar claramente los parámetros con `$1`, `$2`, etc., y documentar su uso.  
- Mantener el código limpio, legible y modular para facilitar su mantenimiento y comprensión.

### Variables
Una variable es un contenedor que almacena datos (texto, números o rutas) en memoria para reutilizarlos en el sistema. Se define escribiendo **NOMBRE=valor** (sin espacios) y se invoca anteponiendo un signo de dólar, como **$NOMBRE**. Permite automatizar scripts y gestionar la información dinámicamente.

En Bash no es necesario declarar **tipo** pero en otros lenguajes si:

  - Entero → `42, -10`  
  - Flotante → `3.14, -0.5`  
  - String → `"Hola"`  
  - Booleano → `True/False`  
  - Lista → `[1,2,3]`  
  - Diccionario → `{"nombre":"Juan"}`  
  - Null → `None/null` 

```bash
#!/bin/bash
nombre="Juan"           # Asignar variable
echo "Hola, $nombre!"   # Mostrar variable
readonly PI=3.1416      # Variable de solo lectura
echo "El valor de PI es $PI"
export VARIABLE=valor   # Variable de entorno
read VAR                # 🎤 Leer entrada del usuario
unset nombre            #Eliminar variable
```

!!! tip "Uso de las comillas" 
    - Las **comillas dobles ("..")** Se utilizan para definir textos y "se expanden". Es decir, las variables dentro de las comillas dobles son interpretadas (y no se muestran como el nombre de la variable).
    - Las **comillas simples ('..')** Se utilizan para definir textos y "no se expanden". Es decir, las variables dentro de las comillas simples se muestran como el nombre de la variable (y no se muestran como su valor).
    - El **Acento Grave ( \`..\` )**: Se utilizan para indicar a bash que interprete el comando que hay entre los acentos.

    |||
    |||
    |![comillas](../assets/img/05script/bash-01.png)|![comillas](../assets/img/05script/bash-02.png)|

#### Operadores habituales
| **Operadores aritméticos** | **Operadores lógicos** | **Operadores sobre ficheros** | **Prioridad de operadores**{:.yerbold} |
|-----------------------------|------------------------|-------------------------------|------------------------------|
| `+` Suma                   | `-lt` (<) menor que        | `-e` existe el fichero o directorio | `()`                         |
| `-` Resta                  | `-gt` (>) mayor que        | `-f` existe y no es directorio| `++ --`                      |
| `*` Multiplicación         | `-le` (<=) menor o igual que| `-s` no vacío                 | `* / %`                      |
| `/` División               | `-ge` (>=) mayor o igual que| `-d` es directorio            | `+ -`                        |
| `%` Módulo                 | `-eq` (==) igual            | `-r` lectura                  | `< <= > >=`                  |
| `**` Potencia              | `-ne` (!=) distinto         | `-w` escritura                | `== !=`                      |
| `=, +=, -=, *=, /=, %=` Asignación | `-n` not null   | `-x` ejecución                | `&&`                         |
| `++` Incremento            | `-z` null              |                               | `||`                         |
| `--` Decremento            |                        |                               | `=`                          |

### ⌨️ echo y read
Un script se comunica con el usuario de dos formas: **escribe** en pantalla con `echo`{:.yercod} y **lee** lo que se teclea con `read`{:.yercod}. En otros lenguajes estas órdenes se llaman *write* y *read*; en Bash, para escribir se usa `echo`.

#### Escribir con echo
Muestra un texto en la terminal y salta de línea al final.

| Opción | Qué hace | Ejemplo |
|---|---|---|
| `echo "texto"` | Muestra el texto y salta de línea | `echo "Hola mundo"` |
| `echo "$variable"` | Muestra el valor de una variable | `echo "Hola, $nombre"` |
| `echo "$(comando)"` | Muestra el resultado de un comando | `echo "Hoy es $(date +%d/%m/%Y)"` |
| `echo -n` | No salta de línea al final | `echo -n "Cargando..."` |
| `echo -e` | Interpreta `\n` (salto de línea) y `\t` (tabulador) | `echo -e "Nombre:\tAna\nEdad:\t25"` |
| `echo "texto" > archivo` | Escribe en un archivo y borra lo que tenía | `echo "Inicio" > registro.txt` |
| `echo "texto" >> archivo` | Añade el texto al final del archivo | `echo "Fin" >> registro.txt` |

#### Leer con read
Detiene el script hasta que el usuario escribe algo y pulsa <kbd>Enter</kbd>, y guarda la respuesta en una variable.

| Opción | Qué hace | Ejemplo |
|---|---|---|
| `read variable` | Guarda lo que se teclea | `read nombre` |
| `read -p "texto"` | Muestra una pregunta antes de leer | `read -p "¿Cómo te llamas? " nombre` |
| `read -s` | No muestra lo que se escribe (contraseñas) | `read -s -p "Contraseña: " clave` |
| `read -n 1` | Lee un solo carácter, sin esperar a <kbd>Enter</kbd> | `read -n 1 -p "¿Seguir? (s/n) " resp` |
| `read -t 5` | Espera como máximo 5 segundos | `read -t 5 -p "Rápido: " dato` |
| `read -r` | No interpreta la barra invertida `\` | `read -r ruta` |
| `read var1 var2` | Reparte las palabras entre varias variables | `read nombre apellido` |
| `read -a lista` | Guarda las palabras en un array | `read -a modulos` |

Ejemplo con las dos órdenes:

```bash
#!/bin/bash
# ficha.sh - Pide unos datos y los muestra

read -r -p "Nombre: " nombre
read -r -p "Edad: " edad
read -r -s -p "Contraseña: " clave
echo                                    # Salto de línea después de la contraseña

echo "Hola, $nombre. Tienes $edad años."
echo "El año que viene tendrás $((edad + 1))."
echo "Tu contraseña tiene ${#clave} caracteres."

echo "$nombre;$edad" >> alumnos.txt     # Guarda los datos en un archivo
```

```text
Nombre: Ana
Edad: 25
Contraseña:
Hola, Ana. Tienes 25 años.
El año que viene tendrás 26.
Tu contraseña tiene 6 caracteres.
```

!!! warning "Con read, la variable va sin `$`"
    Se escribe `read nombre`, no `read $nombre`. El signo `$` solo se usa para **consultar** el valor, por ejemplo en `echo "$nombre"`. La pregunta de `-p` va siempre **antes** del nombre de la variable.

!!! question "Ejercicio 3 de la sección [Ejercicios BASH](./100-ejercicios-bash.md){:target="_blank"}"

### 👉 Secuenciales
Una estructura **secuencial** es, simplemente, la ejecución de instrucciones **una detrás de otra, en el orden en que aparecen en el archivo**, sin saltos ni repeticiones. Es la estructura por defecto de cualquier script: si no se usa ningún condicional ni ningún bucle, el intérprete de Bash lee el archivo de arriba abajo y ejecuta cada línea exactamente una vez.

```bash
#!/bin/bash
# Script secuencial: informe básico del sistema

echo "== Informe del sistema =="
echo "Fecha: $(date)"
echo "Usuario actual: $(whoami)"
echo "Directorio actual: $(pwd)"
echo "Espacio en disco:"
df -h /
echo "== Fin del informe =="
```

Al ejecutar este script (`bash informe.sh`{:.yercod}), Bash procesa cada línea en el orden exacto en que está escrita: primero imprime el título, luego la fecha, luego el usuario, y así sucesivamente hasta la última línea. No hay ninguna decisión ni ninguna repetición: **cada instrucción se ejecuta una única vez**, en el orden en que el autor la escribió.

!!! note "La secuencia también incluye el orden de las variables"
    Un error habitual de quien empieza con Bash es usar una variable antes de haberla asignado (por ejemplo, `echo "Hola, $nombre"` antes de la línea `nombre="Ana"`). Como Bash ejecuta de forma secuencial y no "adivina" declaraciones futuras, en ese caso `$nombre` estaría vacía en el momento de imprimirse.

!!! question "Ejercicios del 01 al 40 de la sección [Ejercicios BASH](./100-ejercicios-bash.md){:target="_blank"}" 

### 👉 Condicionales
Una estructura **condicional** permite que el script tome un camino u otro **según se cumpla o no una condición**. Es la herramienta que convierte un script de "hacer siempre lo mismo" en un script que reacciona a la situación real del sistema (¿existe el archivo?, ¿el proceso sigue vivo?, ¿el disco está lleno?).

| Estructura | Cuándo usarla |
|---|---|
| `if` / `elif` / `else` | Condiciones basadas en comparaciones, rangos o combinaciones lógicas |
| `case` | Comparar una única variable contra una lista cerrada de valores posibles |

#### if / elif / else
```bash
#!/bin/bash
# Comprueba el espacio libre en la partición raíz

uso=$(df / | tail -1 | awk '{print $5}' | tr -d '%')

if [ "$uso" -ge 90 ]; then
    echo "CRÍTICO: el disco está al ${uso}% de uso"
elif [ "$uso" -ge 75 ]; then
    echo "AVISO: el disco está al ${uso}% de uso"
else
    echo "OK: el disco está al ${uso}% de uso"
fi
```

La estructura evalúa las condiciones **en orden**: si la primera (`if`) es verdadera, ejecuta ese bloque y no comprueba las siguientes; si es falsa, pasa a la primera condición `elif` que encuentre; si ninguna se cumple, ejecuta el bloque `else`. Puede haber tantos `elif` como se necesiten, y tanto `elif` como `else` son opcionales.

#### Comparaciones en Bash
En Bash, las **comparaciones** se pueden hacer de varias formas según el **tipo de dato** (numérico o de texto) y el **contexto** (condición simple, compuesta, dentro de `[[ ]]`, `(( ))`, etc.).  A continuación se explican las diferencias:

**1 `[ ... ]`{:.yercod}** Los corchetes `[ ]` son en realidad el comando `test` y es la forma tradicional POSIX, necesitan **espacios obligatorios** tras `[` y antes de `]` y admiten comparaciones de **números** y **cadenas** pero no el uso de patrones (**Wildcards**)

- **Operadores numéricos válidos:**  `-lt`, `-le`, `-gt`, `-ge`, `-eq`, `-ne`
- **Operadores de cadena válidos:**  `=`, `!=`, `-z`, `-n`

```bash
if [ "$a" -lt "$b" ]; then
  echo "a es menor que b"
fi
```
>⚠️ Ojo: los operadores `<` y `>` **no** se usan aquí para números; serían redirecciones.

**2 `[[ ... ]]`{:.yercod}** Prueba extendida de Bash **más moderna y segura**, y permite **comparaciones de cadenas con wildcards y patrones (`==`, `!=`, `=~`)** y combinaciones con `&&` o `||`

```bash
if [[ "$nombre" == A* ]]; then
  echo "Comienza por A"
elif [[ "$edad" -ge 18 && "$edad" -le 30 ]]; then
  echo "Entre 18 y 30"
fi
```
> ⚠️ Recomendado para scripts Bash actuales.

**3 `(( ... ))`{:.yercod}** Expresiones aritméticas que se usan para **operaciones numéricas** sin necesidad de `-lt` ni comillas usando los operadores `>`, `<`, `>=`, `<=`, `==`, `!=`.

```bash
if (( a < b )); then
  echo "a es menor que b"
fi
```
> ⚠️ Dentro de `(( ))` no se usa `$` delante de las variables.

**RESUMEN**

| Forma        | Tipo de comparación | Usa `$` | Ejemplo válido | Notas |
|---------------|--------------------|-------------|----------------|-------|
| `[ ... ]`     | POSIX, genérica    | ✅ Sí        | `[ "$a" -eq "$b" ]` | Más antigua, válida en todos los shells |
| `[[ ... ]]`   | Bash moderna       | ✅ Sí        | `[[ $a -ge 10 && $b -le 20 ]]` | Más robusta, evita errores de expansión |
| `(( ... ))`   | Aritmética pura    | 🚫 No        | `(( a < b ))` | Ideal para números enteros |
| `( ... )`     | Subshell           | ✅ Sí        | `$( comando1; comando2 )` | Ejecuta comandos en un subshell |
| `(( ... ))`   | Evaluación aritmética | 🚫 No     | `(( total++ ))` | Incrementos y cálculos directos |

| Objetivo | Sintaxis recomendada | Comentario |
|-----------|----------------------|-------------|
| Comparar números | `(( a < b ))` o `[ $a -lt $b ]` | Usa `(( ))` si es Bash puro |
| Comparar cadenas | `[[ $a == "hola" ]]` | Más robusto que `[ ]` |

```bash
#!/bin/bash
archivo="/etc/nginx/nginx.conf"

if [ -f "$archivo" ]; then
    echo "El archivo de configuración existe"
    if [ -r "$archivo" ]; then
        echo "Y además se puede leer"
    fi
else
    echo "No se encuentra $archivo"
fi
```

```bash
if [ -f "$archivo" ] && [ -r "$archivo" ]; then
    echo "Existe y se puede leer"
fi
```

!!! tip "[ ] frente a [[ ]]"
    `[ ]` es POSIX (funciona en cualquier shell compatible), pero `[[ ]]` es una extensión propia de Bash más segura y flexible: permite usar `&&`/`||` directamente dentro de los corchetes, soporta *pattern matching* (`[[ $archivo == *.log ]]`) y **no requiere entrecomillar las variables** para evitar errores si están vacías o contienen espacios. Si el script es exclusivamente para Bash (no necesita ser portable a `sh` o `dash`), `[[ ]]` es la opción recomendada.

#### Comparaciones con comandos
En la mayoría de lenguajes (Python, Java, C...) **true** y **false** son valores booleanos. En Bash no existen esos valores. Lo que existe es el código de salida (exit code) de cada comando, que es un número:

- **0** → el comando funcionó bien → Bash lo interpreta como verdadero
- **Cualquier otro número (1, 2, 127...)** → el comando falló → Bash lo interpreta como falso

```bash
[ 5 -gt 3 ]
echo $?    # 0 → "verdadero"

[ 5 -lt 3 ]
echo $?    # 1 → "falso"
```

Como solo se mira el código de salida, puedes poner cualquier **comando** en las condicionales del if, no solo comparaciones.

**1 `grep`{:.yercod}** Este ejemplo busca un nombre de usuario dentro de los archivos de un directorio `lib`. Si el usuario se encuentra, se ejecuta un comando (en este caso, imprimir un mensaje).

```bash
#!/bin/bash
usuario="yeray"
directorio="lib"

# Comprobamos si el usuario aparece en algún archivo dentro de lib
if grep -Rq "$usuario" "$directorio"; then
    echo "Usuario $usuario encontrado en lib"
else
    echo "Usuario $usuario no encontrado"
fi
```

**Explicación:**  

- `grep -R` recorre recursivamente todos los archivos del directorio.  
- `-q` hace que `grep` no imprima nada, solo devuelve el estado de salida (0 si encuentra coincidencias).  
- El condicional `if` evalúa el estado de salida y ejecuta la acción correspondiente.

**2 `find`{:.yercod}** Este ejemplo busca un archivo específico dentro del directorio `lib`. Si el archivo existe, se ejecuta una acción (por ejemplo, mostrar su contenido).

```bash
#!/bin/bash
directorio="lib"
archivo_buscado="config.txt"

# Guardamos en una variable la ruta que devuelve find
encontrado=$(find "$directorio" -type f -name "$archivo_buscado" -print -quit)

if [ -n "$encontrado" ]; then
    echo "Archivo $archivo_buscado encontrado, ejecutando acción..."
    cat "$encontrado"
else
    echo "Archivo $archivo_buscado no encontrado"
fi
```
**Explicación:**  

- **`encontrado=$(find ...)`**: guarda la ruta del archivo. Si no hay coincidencias, la variable queda vacía.
- **`[ -n "$encontrado" ]`**: se cumple si la variable **no está vacía**, es decir, si el archivo existe. No sirve poner `find` directamente en el `if`, porque su código de salida es **0** aunque no encuentre nada.
- **`-name `**: Busca un archivo en el directorio especificado por la variable `$directorio` (asumiendo que está definida en el *script*).
- **`-print`**: Imprime el nombre del archivo encontrado.
- **`-quit`**: Termina la búsqueda **inmediatamente** después de encontrar la primera coincidencia.

#### case
Alternativa a encadenar muchos `elif` cuando se compara una misma variable contra varios valores posibles, similar al `switch` de otros lenguajes:

```bash
#!/bin/bash
echo "Selecciona una acción: start|stop|restart|status"
read accion

case "$accion" in
    start)
        echo "Iniciando el servicio..."
        ;;
    stop)
        echo "Deteniendo el servicio..."
        ;;
    restart)
        echo "Reiniciando el servicio..."
        ;;
    status)
        echo "Consultando el estado..."
        ;;
    *)
        echo "Acción no reconocida"
        ;;
esac
```

Cada bloque termina con `;;`, y el patrón `*)` al final actúa como un "en cualquier otro caso", igual que el `else` de un `if`. `case` también admite comodines y varios valores separados por `|` en un mismo patrón (`start|begin) ...;;`).

!!! question "Ejercicios del 41 al 60 de la sección [Ejercicios BASH](./100-ejercicios-bash.md){:target="_blank"}" 

### 👉 Repetitivas
Las estructuras **repetitivas** (bucles) ejecutan un mismo bloque de instrucciones varias veces, evitando repetir código a mano. 

![Comparación de for, while y until: número de vueltas fijo frente a condición evaluada en cada iteración](../assets/img/05script/bash-bucles.svg)

| Estructura | Cuándo se evalúa la condición | Uso típico |
|---|---|---|
| `for` | Recorre una lista/rango ya conocido | Número de iteraciones fijo o predecible |
| `while` | Antes de cada iteración; continúa si es verdadera | Esperar a que algo ocurra, número de vueltas desconocido |
| `until` | Antes de cada iteración; continúa si es falsa | Reintentar hasta lograr una condición de éxito |
| `break` | — | Abandonar el bucle por completo |
| `continue` | — | Saltar a la siguiente iteración sin terminar el bucle |

#### Bucle for
Recorre una lista de elementos **conocida** de antemano: un rango de números, los elementos de un array, o la salida de un comando.

✔️ Úsalo cuando sabes cuántas veces vas a repetir algo o tienes una lista definida.

```bash
#!/bin/bash
# Recorre un rango de números
for i in {1..5}; do
    echo "Procesando elemento número $i"
done

# Recorre una lista de valores explícita
for servicio in nginx mysql ssh; do
    systemctl is-active --quiet "$servicio" && echo "$servicio: activo" || echo "$servicio: parado"
done

# Sintaxis estilo C, útil para contadores con paso distinto de 1
for ((i = 0; i <= 10; i += 2)); do
    echo "Par: $i"
done

# Recorre los archivos de un directorio
for f in /var/log/*.log; do
    echo "Log encontrado: $f"
done

# Lectura de ficheros con for
for linea in $(cat archivo.txt); do
  echo "Palabra o línea: $linea"
done

#Recorrer un array
for elemento in "${array[@]}"; do
  echo "$elemento"
done
```

#### Bucle while
Repite el bloque **mientras** la condición evaluada al principio de cada vuelta sea verdadera. Se usa cuando **no se sabe** de antemano cuántas iteraciones harán falta.

```bash
#!/bin/bash
# Espera hasta que un servicio responda, con un máximo de 10 intentos
intentos=0
while [ "$intentos" -lt 10 ]; do
    if curl -s --head http://localhost:8080 > /dev/null; then
        echo "El servicio ya responde"
        break
    fi
    echo "Intento $((intentos + 1)): el servicio aún no responde"
    intentos=$((intentos + 1))
    sleep 2
done

#Este bucle seguirá ejecutándose mientras la condición sea verdadera. En este caso, imprimirá los valores del contador del 1 al 3.
contador=1
while [ $contador -le 3 ]; do
    echo "Contador: $contador"
    contador=$((contador + 1))  # ((contador++))
done

# Patrón muy habitual en administración de sistemas es leer un archivo línea a línea con `while`
while IFS= read -r linea; do    # Recuerda usar `IFS` y `-r` para una lectura más robusta si las líneas contienen espacios o especiales.
    echo "Usuario detectado: $linea"
done < /etc/passwd
```

#### Bucle until
Es el inverso lógico de `while`: repite el bloque **hasta que** la condición se cumpla, es decir, mientras sea falsa.

```bash
#!/bin/bash
# Reintenta una conexión hasta que tenga éxito
contador=1
until ping -c 1 8.8.8.8 &> /dev/null; do
    echo "Intento $contador: sin conexión todavía..."
    contador=$((contador + 1))
    sleep 3
done
echo "Conexión establecida tras $contador intento(s)"

# Este bucle continuará ejecutándose hasta que la condición se haga verdadera (cuando el contador sea mayor que 3)
contador=1
until [ $contador -gt 3 ]; do
    echo "Contador: $contador"
    contador=$((contador + 1)) # ((contador++))
done
```

#### break y continue
Ambas palabras clave alteran el flujo normal de un bucle desde dentro:

- **`break`**: termina el bucle inmediatamente, saltando a la primera instrucción posterior al `done`.
- **`continue`**: interrumpe la iteración actual y salta directamente a la siguiente vuelta del bucle, sin ejecutar el resto del cuerpo.

```bash
#!/bin/bash
for numero in 1 2 3 4 5 6 7 8 9 10; do
    if [ "$numero" -eq 7 ]; then
        echo "Encontrado el 7, salimos del bucle"
        break
    fi
    if [ $((numero % 2)) -eq 0 ]; then
        continue   # Se salta los números pares
    fi
    echo "Número impar: $numero"
done
```

!!! warning "Cuidado con los bucles infinitos"
    `while true; do ... done` o un `until` cuya condición nunca cambia dentro del cuerpo del bucle son errores muy habituales que dejan un script colgado consumiendo CPU indefinidamente. Antes de lanzar un bucle de este tipo en un servidor de producción, asegúrate de que existe una condición de salida real (un `break`, un contador máximo de intentos, un `timeout`).

!!! question "Ejercicios del 61 al 80 de la sección [Ejercicios BASH](./100-ejercicios-bash.md){:target="_blank"}" 

### 👉 Funciones
Una **función** agrupa un bloque de instrucciones bajo un nombre, permitiendo reutilizarlo tantas veces como se necesite sin copiar y pegar código. Es la herramienta que permite que un script crezca en tamaño y complejidad sin volverse ilegible.

![Llamada a una función con parámetros posicionales y las dos formas de devolver un resultado](../assets/img/05script/bash-funciones.svg)

#### Declaración y llamada
Una función debe **declararse antes de ser llamada** en el flujo secuencial del script, Bash lee de arriba abajo, así que si se invoca una función en la línea 5 pero se define en la línea 20, el script fallará con un error de "comando no encontrado".

Hay dos sintaxis equivalentes para declarar una función en Bash:

```bash
#!/bin/bash

# Forma 1: con la palabra clave function (más explícita)
function saludar {
    echo "Hola, bienvenido al script"
}

# Forma 2: solo con paréntesis (más portable, estilo POSIX)
despedirse() {
    echo "Adiós, hasta la próxima"
}

saludar
despedirse
```

#### Parámetros
Al llamar a una función con argumentos, estos se reciben dentro de ella exactamente igual que los argumentos de línea de comandos de un script: `$1`, `$2`, etc.

```bash
#!/bin/bash

crear_usuario() {
    local nombre="$1"
    local edad="$2"
    echo "Creando usuario: $nombre (edad: $edad)"
    echo "Todos los argumentos recibidos: $@"
    echo "Número de argumentos: $#"
}

crear_usuario "ana" "25"
```

| Variable especial | Significado dentro de una función |
|---|---|
| `$0` | Nombre del script (no cambia dentro de la función) |
| `$1`, `$2`, `$3`... | Primer, segundo, tercer argumento recibido por la función |
| `$#` | Número total de argumentos recibidos |
| `$@` | Todos los argumentos, cada uno como una palabra independiente |
| `$*` | Todos los argumentos como una única cadena de texto |

!!! tip "Entre comillas, `$@` y `$*`se comportan distinto"
    Piensa que`$@` y `$*` solo se diferencian cuando los escribes entre comillas dobles: 

    - **"$@"** mantiene cada argumento tal como lo escribiste, como si fueran cajas separadas, así que si pasas "hola mundo" como un único argumento, se queda como una sola caja. 
    - **"$*"** mete todos los argumentos en una sola caja gigante, pegándolos con espacios, perdiendo la separación original entre ellos. 

    Por eso la regla práctica es: usa siempre "$@" cuando quieras tratar cada argumento por separado.

#### Valores de retorno
Bash no permite que una función "devuelva" directamente una cadena de texto o un número complejo como en otros lenguajes, por eso , existen dos mecanismos, con propósitos distintos:

| Mecanismo | Qué devuelve | Cómo se recupera | Cuándo usarlo |
|---|---|---|---|
| `return <n>` | Un código numérico de 0 a 255 | `$?` justo después de la llamada | Indicar éxito/error, tomar decisiones con `if función; then` |
| `echo "valor"` | Cualquier cadena de texto | `variable=$(funcion)` | Obtener un dato calculado dentro de la función |

```bash
#!/bin/bash

# return: para indicar éxito/fracaso
comprobar_par() {
    if [ $(( $1 % 2 )) -eq 0 ]; then
        return 0   # éxito: es par
    else
        return 1   # fracaso: es impar
    fi
}

comprobar_par 8
if [ $? -eq 0 ]; then
    echo "8 es par"
fi

# echo + captura: para devolver un valor
obtener_hostname_corto() {
    echo "$(hostname | cut -d'.' -f1)"
}

nombre_equipo=$(obtener_hostname_corto)
echo "El equipo se llama: $nombre_equipo"

# Función de multiplicar
multiplica() {
    echo $(( $1 * $2 ))
}
resultado=$(multiplica 3 4)
echo "El resultado de la multiplicación es: $resultado"
```

#### Variables locales
Por defecto, cualquier variable definida dentro de una función es **global**: si una función modifica una variable con el mismo nombre que otra ya existente fuera de ella, la sobrescribe, lo que puede provocar errores muy difíciles de rastrear en scripts grandes. La palabra clave **`local`** restringe el alcance de la variable al cuerpo de la función:

```bash
#!/bin/bash
contador=100

modificar_local() {
    local contador=1
    contador=$((contador + 1))
    echo "Dentro de la función: $contador"
}

modificar_local
echo "Fuera de la función: $contador"
```

Al ejecutar este script, dentro de la función se imprime `2`, pero fuera se sigue imprimiendo `100`: la variable `local` creada dentro de `modificar_local` es completamente independiente de la variable global del mismo nombre.

!!! warning "Olvidar local es una fuente clásica de bugs"
    Un script con varias funciones que no usan `local` puede ver cómo una función "pisa" sin querer una variable que otra parte del script necesitaba conservar. La buena práctica es declarar como `local` **toda** variable que solo tenga sentido dentro de la función, y reservar las variables globales para datos que de verdad deban compartirse entre distintas partes del script.

!!! question "Ejercicios del 81 al 90 de la sección [Ejercicios BASH](./100-ejercicios-bash.md){:target="_blank"}" 

### Script de ejemplo
El siguiente script (`comprobar_servicios.sh`) combina las **cuatro estructuras** vistas en este apartado para resolver una tarea realista de administración: comprobar el estado de una lista de servicios del sistema y generar un pequeño informe.

```bash
#!/bin/bash

# --- Estructura secuencial: preparación inicial donde declaramos variables ---
servicios=("ssh" "cron" "nginx" "servicio_inexistente") # Lista de servicios
total_activos=0
total_caidos=0
fecha_informe=$(date "+%Y-%m-%d %H:%M")

# --- Función con parámetro posicional y valor de retorno vía return ---
comprobar_servicio() {
    local nombre="$1"
    if systemctl is-active --quiet "$nombre"; then
        return 0   # activo
    else
        return 1   # caído o inexistente
    fi
}

# --- Función que devuelve un dato mediante echo capturado ---
formatear_linea() {
    local nombre="$1"
    local estado="$2"
    echo "  - ${nombre}: ${estado}"
}

echo "== Informe de servicios (${fecha_informe}) =="

# --- Estructura repetitiva: recorre todos los servicios de la lista ---
for servicio in "${servicios[@]}"; do

    # --- Estructura condicional: decide según el resultado de la función ---
    if comprobar_servicio "$servicio"; then
        formatear_linea "$servicio" "ACTIVO"
        total_activos=$((total_activos + 1))
    else
        formatear_linea "$servicio" "CAÍDO o no instalado"
        total_caidos=$((total_caidos + 1))
    fi
done

# --- Estructura condicional final: resumen con case ---
estado_global="desconocido"
case "$total_caidos" in
    0)
        estado_global="todo correcto"
        ;;
    1|2)
        estado_global="revisar con atención"
        ;;
    *)
        estado_global="crítico, intervención urgente"
        ;;
esac

echo "----------------------------------------"
echo "Activos: $total_activos | Caídos: $total_caidos"
echo "Estado global: $estado_global"
```

Este ejemplo recorre las cuatro piezas del temario en un único script realista: 

1. La **secuencia** inicial prepara las variables.
2. El bucle **for** (repetitiva) recorre la lista de servicios.
3. Cada vuelta del for usa un **if** (condicional) para decidir qué hacer.
4. Una **función** (`comprobar_servicio`, que usa `return` para señalar éxito/fracaso, y `formatear_linea`, que usa `echo` capturado indirectamente al imprimir directamente el resultado)
5. Al final un **case** (otra estructura condicional) resume el resultado global.

!!! question "Ejercicios del 91 al 100 de la sección [Ejercicios BASH](./100-ejercicios-bash.md){:target="_blank"}" 

### Depuración
Bash incluye opciones que ayudan a detectar errores en un script sin necesidad de añadir `echo` por todos lados.

!!! tip "`bash -n script.sh`{:.yercod} → verifica sintaxis sin ejecutar."
    Analiza el script en busca de errores de sintaxis **sin ejecutarlo**. Es como un "compilador" rápido: si hay un `fi`, `done` o comilla que falta, te lo dice al momento.

    - Si todo está bien, no muestra nada y el código de salida es `0`.
    - Si hay un error, indica la línea y el tipo de problema:

!!! tip "`bash -x script.sh`{:.yercod} → modo debug (muestra ejecución línea a línea)."
    Ejecuta el script mostrando **cada línea antes de ejecutarla**, junto con el valor ya sustituido de las variables. Cada línea de traza va precedida por `+`.Esto permite ver exactamente qué comando se ejecuta, con qué valores, y en qué orden, lo cual es muy útil para detectar:

    - variables vacías o mal expandidas,
    - condiciones que no se cumplen como esperabas,
    - el punto exacto donde el script falla.

## 😾 Git
Git es un sistema de **control de versiones** diseñado para rastrear y gestionar cambios en archivos y proyectos de manera eficiente.  Este ayuda a los desarrolladores y equipos a colaborar de manera eficiente, manteniendo un registro completo de los cambios realizados en un proyecto. Es ideal para proyectos de software, pero también se puede usar para gestionar cualquier tipo de archivo, como documentos, páginas web o incluso proyectos creativos. Su uso garantiza la trazabilidad, la seguridad de los datos y la colaboración efectiva entre equipos.

Todo archivo bajo control de Git pasa por **tres áreas** conceptuales:

1. **Working directory** (directorio de trabajo): los archivos tal y como están en el disco, con los cambios que aún no se han "marcado" para guardar.
2. **Staging area** (área de preparación o índice): un espacio intermedio donde se colocan, con `git add`{: .yercod }, los cambios que se quieren incluir en el próximo commit.
3. **Repositorio local**: el historial de commits ya confirmados, almacenado en la carpeta oculta `.git/`.

> A esto se añade un cuarto elemento, el **repositorio remoto** (GitHub o GitLab), que sincroniza el historial local con una copia compartida a la que puede acceder el resto del equipo.

![Flujo de trabajo de Git: working directory, staging area, repositorio local y remoto](../assets/img/05script/git-01-flujo.svg)

### Primeros pasos
Para instalar Git, accede a la [web oficial de Git](https://git-scm.com/){target="blank"} y descárgalo según tu sistema operativo.
Es recomendable comenzar trabajando con la terminal aunque VSCode incluye una **interfaz gráfica** para Git (icono de la rama en la barra de actividad), pero entender **los comandos de Git** es lo que de verdad permite trabajar con soltura, tanto en VSCode como en cualquier servidor remoto donde solo se disponga de una terminal. Git es un sistema de control de versiones **distribuido**: cada copia local del repositorio contiene el historial completo, no solo la versión actual de los archivos, lo que permite trabajar sin conexión y sincronizar los cambios cuando se desee. Hay otras alternativas GUI como **GitKraken o SourceTree**.

Antes de comenzar comprobar la versión instalada con: `git -v`{: .yercod}. Después antes del primer commit, Git necesita saber quién eres (esta información queda registrada en cada commit que hagas):

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@ejemplo.com"

# Comprobar la configuración actual
git config --list
```

!!! note "--global frente a configuración local"
    - `--global` guarda la configuración para todos los repositorios del usuario en esa máquina (se almacena en `~/.gitconfig`). Si se omite `--global`, el ajuste solo aplica al repositorio en el que se ejecuta el comando.

#### Repositorios
Un **repositorio** en Git es una estructura que almacena el historial completo de un proyecto: cada cambio, versión y autor queda registrado mediante commits. Puede ser local (en tu equipo) o remoto (en GitHub, GitLab, etc.), permitiendo control de versiones, trabajo con ramas paralelas y colaboración distribuida entre varios desarrolladores.

| Comando | Acción |
|---------|--------|
| `git init` | Inicializa un repositorio Git en el directorio actual. Al ejecutar Git crea una nueva carpeta oculta llamada **.git**, que contiene todos los archivos y configuraciones necesarias para hacer un seguimiento del historial de versiones. A partir de este momento, el directorio se convierte en un repositorio Git, y puedes comenzar a gestionar el código dentro de él. Este es el primer paso para iniciar el control de versiones de cualquier proyecto.|
| `git clone <url>` | Descarga una copia completa de un repositorio remoto existente, con todo su historial |
| `git clone <url> <carpeta>` | Igual que el anterior, pero guardando el resultado en una carpeta con el nombre indicado |

```bash
# Crear un repositorio desde cero en la carpeta actual
git init

# Clonar un repositorio ya existente en GitHub
git clone https://github.com/usuario/proyecto.git
```

### Ciclo básico
El ciclo básico de Git consta de tres pasos: 

1. `git status`{:.yercod} para ver el estado de los archivos.
2. `git add`{:.yercod} para preparar los cambios en el área de *staging*
3. `git commit`{:.yercod} para guardarlos permanentemente en el historial con un mensaje descriptivo que documente la modificación realizada.

> Este ciclo se repite cada vez que se realiza un avance significativo en el proyecto.

| Comando | Acción |
|---------|--------|
| `git status` | Muestra estado actual de tu repositorio. Al ejecutarlo, Git te mostrará información sobre los archivos que han sido modificados, los que están en el área de preparación **(staging area)** listos para ser commiteados, y los archivos que aún no han sido añadidos. También te indicará si hay algún cambio que aún no se ha guardado en el repositorio, proporcionándote una visión clara de lo que ha ocurrido hasta el momento. |
| `git add <archivo>` | Añadir archivos individuales al área de preparación, también conocida como staging area. Esto le indica a Git que deseas incluir esos archivos modificados en el siguiente commit. Es una forma de organizar qué cambios se registrarán, permitiendo un control más detallado sobre qué se guarda en cada momento. Si tienes varios archivos modificados pero solo deseas incluir algunos en el próximo commit, puedes añadirlos todos utilizando git add.|
| `git add .` | Añade todos los archivos modificados al área de preparación. |
| `git commit -m "mensaje"` | Este comando es utilizado para guardar los cambios en el repositorio. Al ejecutar git commit, Git toma todos los archivos que han sido añadidos al área de preparación mediante git add y los almacena en el historial del repositorio, creando un nuevo commit. El mensaje que proporcionas con -m debe ser una descripción breve pero clara de los cambios realizados. Este es un paso crucial en el proceso de control de versiones, ya que permite mantener un registro detallado de cada cambio en el proyecto. |

!!! tip "Un buen **mensaje de commit** no describe *cómo* se ha programado, sino **por qué** era necesario el cambio"
      - Usa el **modo imperativo**: "Añade validación de entrada" en lugar de "Añadido" o "Añadiendo".
      - Mantén la primera línea corta (menos de 50-72 caracteres) y, si hace falta más contexto, añade un párrafo explicativo tras una línea en blanco.
      - Un commit debe representar **un cambio lógico coherente**, no una mezcla de cosas no relacionadas: es preferible hacer varios commits pequeños que uno enorme y difícil de revisar.
      - Evita mensajes genéricos como "cambios", "fix" o "wip" en el historial que se va a compartir o revisar.

        | Mensaje poco útil | Mensaje recomendado |
        |---|---|
        | `fix` | `Corrige el cálculo de la fecha de expiración del certificado` |
        | `cambios varios` | `Añade rotación de logs y elimina credenciales del script` |
        | `wip` | `Refactoriza la función de backup para aceptar rutas remotas` |


```bash
git status
git add script_backup.sh
git commit -m "Añade script de copia de seguridad diaria"
```

!!! warning "git add . añade también lo que no querías"
    `git add .` es cómodo, pero añade indiscriminadamente todo lo que encuentre en la carpeta: archivos temporales, credenciales sueltas, carpetas de entornos virtuales... Antes de usarlo, revisa siempre `git status` y asegúrate de tener un `.gitignore` bien configurado.

!!! warning ".gitignore"
    No todos los archivos de una carpeta deben quedar bajo control de versiones: credenciales, entornos virtuales, archivos temporales o binarios generados no aportan valor al historial y solo lo ensucian. El fichero `.gitignore`, en la raíz del repositorio, lista patrones de archivos y carpetas que Git debe ignorar.

    ```text
    # .gitignore para un proyecto de scripting mixto
    *.log
    *.tmp
    __pycache__/
    venv/
    .env
    .vscode/*
    !.vscode/settings.json
    ```
    Si un archivo ya se añadió a Git antes de incluirlo en `.gitignore`, seguirá controlado por Git aunque coincida con un patrón del fichero. Para dejar de rastrearlo sin borrarlo del disco: `git rm --cached archivo`{:.yercod}.

#### Historial
El **historial de Git** registra todos los commits realizados en un proyecto, permitiendo consultar quién hizo cada cambio, cuándo y por qué. Sirve para rastrear la evolución del código, recuperar versiones anteriores, identificar el origen de errores y entender el contexto de las decisiones tomadas a lo largo del desarrollo.

| Comando | Descripción |
|---|---|
| `git log` | Muestra el historial completo de commits (autor, fecha, mensaje, hash) |
| `git log --oneline` | Una línea por commit, con el hash abreviado y el mensaje |
| `git log --graph --oneline --all` | Representación visual en texto de ramas y fusiones |
| `git diff` | Muestra las diferencias entre el directorio de trabajo y el área de preparación |
| `git diff --staged` | Muestra las diferencias ya preparadas para el próximo commit |
| `git show <hash>` | Muestra el contenido completo de un commit concreto |

!!! tip "Creación de alias que muestra los logs en formato de árbol"
    `git config --global alias.tree "log --all --graph --pretty=oneline --decorate --oneline"`{:.yercod}

    - ``--all``: Muestra el historial de todas las ramas, incluidas las ramas remotas y locales.
    - ``--graph``: Representa gráficamente el historial de confirmaciones como un árbol con líneas que conectan las ramas y fusiones.
    - ``--pretty=oneline``: Muestra cada commit en una sola línea, lo que proporciona un resumen compacto del historial.
    - ``--decorate``: Añade información adicional sobre las referencias, como nombres de ramas o etiquetas, asociadas a cada commit.
    - ``--oneline``: Es un atajo para combinar --pretty=oneline y limitar la salida del identificador de cada commit a su abreviatura.
    Para ejecutarlo, usa: `git tree`{:.yercod}

    ![Alias](../assets/img/05script/git-04-alias.png)

### Ramas
Imagina que tu proyecto es un árbol, el **tronco** sería la rama principal (`main` o `master`) y cada **rama** nueva es como una rama lateral donde puedes trabajar sin tocar el código principal (línea de desarrollo independiente). Esta rama es una **copia** del estado actual del proyecto y puedes trabajar ahí sin afectar otras ramas. Se usa para:

- Probar nuevas ideas o funciones sin romper el código que ya funciona.
- Trabajar en equipo, donde cada persona trabaja en su propia rama.
- Organizar el desarrollo, separando tareas como corregir errores o añadir mejoras.

![Creación y fusión de una rama feature sobre main](../assets/img/05script/git-02-ramas.svg)

| Comando | Acción |
|---|---|
| `git branch` | Lista las ramas existentes en el repositorio local |
| `git branch <nombre>` | Crea una rama nueva a partir del commit actual, sin cambiarse a ella |
| `git branch -d <nombre>` | Elimina una rama ya fusionada |
| `git branch -D <nombre>` | Fuerza la eliminación de una rama, aunque tenga cambios sin fusionar |
| `git branch -m nuevo_nombre` | Renombrar una rama |
| `git checkout <nombre>` | Cambia a la rama indicada (comando clásico, también sirve para restaurar archivos) |
| `git switch <nombre>` | Cambia a la rama indicada (comando moderno, pensado exclusivamente para ramas) |
| `git switch -c <nombre>` | Crea la rama y se cambia a ella en un solo paso |
| `git merge nombre_rama` | Fusiona la rama indicada con la rama actual. |

#### Resolución de conflictos
`git merge`{:.yercod} integra los cambios de una rama en la rama actual. 

Si las modificaciones están en líneas diferentes del mismo archivo, Git puede fusionar sin conflicto pero si ambas ramas han modificado las mismas líneas de un mismo archivo, Git no puede decidir automáticamente qué versión conservar y se produce un **conflicto de fusión**, Git marca directamente en el archivo afectado las dos versiones en pugna:

```text
<<<<<<< HEAD
echo "Versión de la rama main"
=======
echo "Versión de la rama feature-login"
>>>>>>> feature-login
```

Pasos para resolverlo:

1. Abrir el archivo en VSCode: la extensión de Git integrada resalta el conflicto y ofrece botones para "Aceptar cambio actual", "Aceptar cambio entrante" o "Aceptar ambos".
2. Editar manualmente el archivo hasta dejar el contenido final correcto, eliminando las marcas `<<<<<<<`, `=======` y `>>>>>>>`.
3. Marcar el conflicto como resuelto añadiéndolo al área de preparación: `git add archivo_en_conflicto.sh`.
4. Completar la fusión con `git commit` (Git ya propone un mensaje por defecto para el commit de fusión).

!!! tip "Los conflictos no son un error, son una pregunta"
    Un conflicto de fusión no significa que algo se haya roto: significa que Git necesita que una persona decida entre dos cambios legítimos que no puede reconciliar por sí solo. Cuanto más pequeños y frecuentes sean los commits, y más se sincronice con `git pull` antes de empezar a trabajar, menos conflictos —y más sencillos— aparecerán.

### Remotos
Un **repositorio remoto** es una copia del proyecto alojada en un servidor externo, como GitHub o GitLab, que permite colaborar con otras personas, compartir el código y mantener una copia de seguridad fuera del equipo local. Facilita sincronizar cambios entre distintos colaboradores y dispositivos, centralizando el historial del proyecto.

- **`origin`** es el nombre por defecto que Git asigna al repositorio remoto principal cuando se clona o se vincula un proyecto. No es una palabra reservada, sino una convención: al hacer `git clone`, Git crea automáticamente ese alias apuntando a la URL remota, facilitando comandos como `git push origin main` sin escribir la URL completa cada vez.

| Comando | Acción |
|---|---|
| `git remote -v` | Muestra las URL remotas configuradas (normalmente `origin`) |
| `git remote add origin <url>` | Asocia un repositorio remoto a un repositorio local recién creado con `git init` |
| `git push` | Sube los commits locales al repositorio remoto |
| `git push -u origin <nombre rama>` | Sube la rama y establece el seguimiento (*upstream*), necesario la **primera vez** que se sube una rama nueva |
| `git push origin --delete nombre_rama` | Eliminar una rama remota |
| `git pull` | Descarga los cambios del remoto y los fusiona en la rama local (equivale a `git fetch` + `git merge`) |
| `git pull origin nombre_rama` | Traer y fusionar cambios de una rama remota a tu rama local. (**Descargar**) |
| `git fetch` | Descarga los cambios del remoto sin fusionarlos todavía, para poder revisarlos antes |

![Otigin](../assets/img/05script/git-03-origin.jpg)

!!! warning "Cuidado con git push --force"
    `git push --force` sobrescribe el historial remoto con el historial local, **incluso si eso hace desaparecer commits que ya habían subido otras personas**. Nunca debe usarse sobre una rama compartida sin avisar al equipo. La alternativa más segura es `git push --force-with-lease`, que aborta la operación si detecta que el remoto tiene commits que tu copia local no conoce todavía.

## 🐺 GitHub
Plataforma de desarrollo colaborativo basada en la web que utiliza Git como sistema de control de versiones. Permite a los desarrolladores almacenar y gestionar proyectos de software, así como colaborar con otros usuarios. GitHub ofrece un entorno donde los usuarios pueden trabajar de manera conjunta en proyectos de código abierto y privado, facilitando la administración de versiones de código y el seguimiento de cambios realizados en el repositorio a lo largo del tiempo.

![Github](../assets/img/05script/git-05.png)

1. `Overview`: **Visión general** del repositorio o perfil. En ella, puedes encontrar información importante sobre el proyecto, como una descripción, estadísticas clave, como el número de commits recientes, contribuciones y otros detalles relevantes. También puedes ver información de la comunidad y actividades recientes, como pull requests abiertos o cerrados, y issues.
2. `Repositories`: **Lista de todos los repositorios** que el usuario ha creado o en los que tiene participación. Cada repositorio se presenta con su nombre, una breve descripción, el estado actual (activo o archivado) y la fecha del último commit. Desde esta pestaña, los usuarios pueden acceder directamente a cualquiera de sus repositorios para explorar el código, realizar modificaciones o colaborar con otros.
3. `Projects`: **Gestionan los proyectos** dentro de GitHub. Los proyectos son tableros o listas de tareas que ayudan a organizar y seguir el progreso de un conjunto de issues o tareas dentro de un repositorio. Aquí, puedes crear un nuevo proyecto, añadir columnas (como "Pendiente", "En progreso", "Finalizado") y asociar issues o pull requests a esas columnas, facilitando así el seguimiento y la colaboración en tareas específicas.
4. `Packages`: **Gestionar los paquetes o dependencias** que se utilizan dentro del repositorio o que el repositorio mismo publica. GitHub permite almacenar y compartir paquetes de software, como bibliotecas o herramientas, mediante GitHub Packages. Esta sección ofrece un espacio para ver y gestionar los paquetes publicados, incluyendo las versiones disponibles y las configuraciones relacionadas con su uso.
5. `Stars`: **Repositorios que te gustan** o encuentras útiles. Al dar una estrella a un repositorio, lo estás marcando como favorito y lo añades a tu lista de repositorios favoritos. Esto sirve como una herramienta de organización personal, pero también permite a otros ver qué proyectos has encontrado interesantes o valiosos. Los repositorios con muchas estrellas suelen ser populares y bien valorados dentro de la comunidad de GitHub.

### Repositorios
Un **repositorio** es un espacio donde se guarda el código de un proyecto junto con su historial de cambios. Gracias a los repositorios, podemos llevar un control detallado de todas las versiones y colaborar con otras personas de forma ordenada. Una vez creada la cuenta en GitHub, puedes crear todos los repositorios que desees, tanto públicos como privados.

| Repositorio    | Tipo               |
|---------------|------------------------|
| Repositorio Local         | Se encuentra en tu propio ordenador. Aquí realizas tus cambios, añades archivos y guardas las versiones usando Git. Puedes trabajar sin conexión, y una vez que quieras compartir tu trabajo, sincronizas los cambios con un repositorio remoto.        |
| Repositorio Remoto        | Está alojado en un servidor, por ejemplo, en GitHub. Sirve para compartir tu proyecto con otros usuarios o para tener una copia de seguridad en la nube. Se conecta con el repositorio local para subir y descargar cambios.|
|Repositorio Principal| Con el mismo nombre que tu cuenta tiene un propósito especial, ya que puede ser utilizado para alojar una página web personal usando **GitHub Pages**, y también sirve como punto de referencia para otros proyectos que puedas tener. Además, cualquier cambio realizado en este repositorio principal se reflejará directamente en tu perfil de GitHub, lo que lo convierte en una vitrina de tu trabajo y contribuciones.  `https://github.com/<usuario>/<repositorio>`.|

La **sincronización** entre un repositorio local y su contraparte en GitHub permite mantener actualizados los cambios realizados en tu máquina con la copia almacenada en la nube, garantizando así un flujo de trabajo continuo y seguro. Este proceso facilita la colaboración entre varios desarrolladores, ya que todos pueden acceder a la última versión del proyecto y aportar modificaciones de forma coordinada. Además, ofrece ventajas como el respaldo automático de tu trabajo, la posibilidad de trabajar desde diferentes dispositivos sin perder cambios, el control de versiones para recuperar estados anteriores y la integración con herramientas de desarrollo.

#### Crear la cuenta
Crear una cuenta en GitHub es un proceso sencillo que te permite acceder a la plataforma de control de versiones y almacenamiento de código en la nube. Para ello, basta con visitar [https://github.com](https://github.com){target="_blank"} y pulsar en "**Sign up**", donde deberás proporcionar un nombre de usuario único, un correo electrónico válido y una contraseña segura. Una vez completados estos datos, GitHub te guiará a través de la verificación de tu correo electrónico y la configuración inicial de tu perfil, incluyendo opciones como la visibilidad de tus repositorios y preferencias de notificación.

### Clave SSH
La autenticación SSH con GitHub te permite establecer una conexión segura entre tu máquina local y GitHub sin necesidad de introducir tu usuario y contraseña en cada operación. Esto se logra mediante un par de claves criptográficas, una privada que se guarda en tu equipo y una pública que se asocia a tu cuenta de GitHub.

1. Para comenzar, primero verifica si ya tienes un par de claves SSH existente ejecutando el comando `ls -al ~/.ssh`{:.yercod}. Si en la salida aparecen archivos como `id_ed25519` y `id_ed25519.pub` significa que ya tienes una clave generada y podrías reutilizarla. En caso contrario, debes generar un nuevo par de claves con `ssh-keygen -t ed25519 -C "tuemail@example.com"`{:.yercod}. Este comando crea una clave segura y la asocia a tu correo electrónico de GitHub.
2. Una vez creada, es necesario añadir la clave privada al agente SSH para que se gestione automáticamente. Inicia el agente con `eval "$(ssh-agent -s)"`{:.yercod} y añade tu clave con `ssh-add ~/.ssh/id_ed25519`{:.yercod}. Después de esto, obtén el contenido de la clave pública usando `cat ~/.ssh/id_ed25519.pub`{:.yercod} y copia todo el texto que se muestre, que empezará por `ssh-ed25519`.
3. El siguiente paso es registrar esta clave pública en GitHub. Para ello, inicia sesión, entra en **Settings → SSH and GPG keys**, pulsa en **New SSH key**, escribe un título descriptivo para identificar el dispositivo y pega la clave pública en el campo correspondiente. Guarda los cambios y la clave quedará vinculada a tu cuenta.
4. Para verificar que la conexión funciona correctamente, utiliza `ssh -T git@github.com`{:.yercod}. Si todo está bien, recibirás un mensaje indicando que la autenticación fue exitosa.

![Github](../assets/img/05script/git-06.jpg)

### Subir un repositorio
Partimos de la carpeta `nombrescript` del [Hola mundo](#hola-mundo), con Git ya [configurado](#primeros-pasos_1).

#### Repositorio local y primer commit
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

#### Sincronizar con GitHub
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

#### A partir de ahora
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

### Colaborar
Conjunto de prácticas y herramientas que permiten a los desarrolladores trabajar de manera conjunta y eficiente en un proyecto, gestionando versiones, contribuciones y revisiones de código de forma ordenada. GitHub, al ser una plataforma basada en Git, facilita la colaboración en proyectos a través de repositorios remotos y diversas funcionalidades como pull requests, branches y revisiones de código. **Procedimiento:**

**1. Haz un "fork" del repositorio** 
>   Significa crear una copia del repositorio original bajo tu cuenta de GitHub. Esto te permite experimentar y hacer cambios en el código sin modificar el proyecto original. Es un paso necesario para contribuir a proyectos de código abierto donde no tienes permisos directos de escritura.

**2. Clona el fork en local** 
> Una vez que has hecho un fork, el siguiente paso es clonar el repositorio a tu máquina local con el comando `git clone`{:.yercod}. Esto crea una copia exacta de tu repositorio en tu computadora, permitiéndote realizar cambios de manera local antes de enviarlos de vuelta a GitHub.

**3. Realiza cambios, añade commits y sube los cambios con `git push`**
>Después de clonar el repositorio, puedes hacer cambios en el código. Una vez realizados los cambios, debes hacer un commit para guardarlos en tu repositorio local. Luego, subes esos cambios al repositorio remoto (tu fork) utilizando `git push`{:.yercod}. Esto permite que tus modificaciones estén disponibles en GitHub.

**4. Sincroniza el fork si hay cambios en el repositorio original**
> Si otros colaboradores han realizado cambios en el repositorio original después de hacer tu fork, es importante mantener tu fork actualizado. Esto se hace sincronizando tu fork con el repositorio original mediante comandos como `git fetch`{:.yercod} y `git merge`{:.yercod}, para que puedas integrar los cambios más recientes antes de enviar tu **pull request**.

**5. Propón cambios mediante un "pull request"**
> Una vez que hayas subido tus cambios a tu repositorio remoto, el siguiente paso es abrir un pull request (PR) en el repositorio original. Esto es una solicitud para que el propietario del repositorio revise tus cambios y los integre en el proyecto principal. El PR facilita la discusión y revisión del código propuesto.

**6. El propietario del repositorio original revisará y aceptará los cambios**
> El propietario o mantenedor del repositorio original revisará los cambios propuestos en el pull request. Si todo está correcto, lo fusionará con la rama principal del repositorio. Si es necesario, puede pedir modificaciones adicionales antes de aceptar el PR. Una vez aprobado, los cambios se incorporan oficialmente al proyecto.

#### Herramientas
**GUI**

Permiten gestionar repositorios sin usar exclusivamente la línea de comandos. Facilitan tareas como crear commits, revisar el historial, resolver conflictos, manejar ramas y sincronizar con repositorios remotos en GitHub mediante botones, menús y paneles interactivos. Ejemplos populares incluyen GitHub Desktop, Sourcetree, GitKraken o la integración gráfica que ofrecen editores como Visual Studio Code. Estas herramientas son útiles para quienes están empezando o prefieren una experiencia visual, aunque conocer los comandos básicos de Git sigue siendo esencial para un control total del flujo de trabajo.

- [GitHub Desktop](https://desktop.github.com/){target="_blank"} 
- [GitKraken](https://www.gitkraken.com/){target="_blank"} 
- [SourceTree](https://www.sourcetreeapp.com/){target="_blank"} 

### GitHub Pages
Servicio gratuito que permite crear y alojar sitios web directamente desde un repositorio de GitHub. Es ideal para proyectos personales, blogs, portafolios y documentación técnica. Basta con configurar un repositorio con archivos estáticos (HTML, CSS, JavaScript) para que GitHub Pages aloje el contenido en línea, generando una URL bajo el dominio **`github.io`**. La publicación se gestiona desde el propio repositorio, lo que facilita el control de versiones, la colaboración y la automatización del despliegue.

**Generadores de sitios estáticos compatibles**

> **Hugo**: generador de sitios estáticos de código abierto que crea sitios web rápidos y eficientes a partir de contenido escrito en Markdown. Convierte esos archivos en páginas HTML completamente funcionales, destacando por su gran velocidad de compilación. Se usa habitualmente para blogs, documentación de proyectos y sitios personales, y se integra fácilmente con GitHub Pages, sin necesidad de servidores complejos: solo hay que generar los archivos estáticos y subirlos al repositorio.

---

> **MkDocs**: generador de sitios estáticos escrito en Python, orientado específicamente a documentación técnica a partir de archivos Markdown. Es muy popular junto al tema **Material for MkDocs**, y también se despliega sin problemas en GitHub Pages.

#### GitHub Actions
Plataforma de integración y entrega continua (CI/CD) integrada directamente en GitHub que permite **automatizar** flujos de trabajo a partir de eventos del repositorio, como un `push`, un `pull request` o la creación de una nueva etiqueta. Cada flujo de trabajo se define mediante un archivo YAML ubicado en **`.github/workflows/`**, donde se especifican los eventos que lo activan (**`on`**) y la secuencia de tareas (**`jobs`**) que se ejecutan en máquinas virtuales proporcionadas por GitHub (runners).

En el contexto de sitios estáticos, GitHub Actions es especialmente útil para automatizar el proceso de compilación y despliegue: cada vez que se sube un cambio al repositorio, un workflow puede instalar las dependencias necesarias, generar el sitio (por ejemplo, con `mkdocs build` o `hugo`) y publicar el resultado automáticamente en GitHub Pages, sin necesidad de hacerlo manualmente. Esto permite mantener la documentación siempre actualizada con cada commit, integrando control de versiones y publicación en un mismo flujo.

Un ejemplo típico de workflow para desplegar un sitio MkDocs sería:

```yaml
name: Deploy MkDocs
on:
  push:
    branches:
      - main

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: 3.x
      - run: pip install mkdocs-material
      - run: mkdocs gh-deploy --force
```

## 📄 Markdown
Lenguaje de marcado ligero diseñado para ser fácil de leer y escribir, utilizado principalmente para convertir texto plano en contenido estructurado que se puede convertir a HTML. Su sintaxis es simple y consiste en una serie de símbolos y caracteres especiales que permiten dar formato al texto, como encabezados, negritas, listas, enlaces, imágenes, entre otros, sin perder la legibilidad del texto original.

Su uso es muy común en plataformas de colaboración en línea, como GitHub, Reddit, y muchas otras, donde los usuarios pueden escribir documentos, comentarios o documentación técnica de manera sencilla y efectiva. Los desarrolladores lo utilizan para escribir archivos README, documentación de proyectos o incluso para redactar mensajes en foros y blogs. La principal ventaja de Markdown es que, aunque se usa para generar contenido con formato, el texto es legible y fácilmente editable como texto plano. Además, se puede convertir de manera eficiente a otros formatos, como HTML, lo que lo convierte en una herramienta muy popular para crear contenido web.

**SINTAXIS BÁSICAS**

| Element         | Markdown Syntax                           |
|-----------------|-------------------------------------------|
| **Heading**     | `# H1` `## H2` `### H3`             |
| **Bold**        | `**bold text**`                           |
| **Italic**      | `*italicized text*`                       |
| **Blockquote**  | `> blockquote`                            |
| **Lista ordenada**| `1. First item`<br>`2. Second item`<br>`3. Third item` |
| **Lista desordenada**| `- First item`<br>`- Second item`<br>`- Third item` |
| **Código**        | `` `code` ``                              |
| **Línea Horizontal** | `---`                                  |
| **Enlace**        | `[title](https://www.example.com)`        |
| **Imagen**       | `![alt text](image.jpg)`                  |

## 🔗 Recursos

- [Programación en Bash](https://github.com/IamJony/Programacion-bash){target="_blank"}  
- [Guía de Bash scripting](https://github.com/Idnan/bash-guide){target="_blank"}
- [Web oficial Git](https://git-scm.com/){target="_blank"} 
- [Libro de Git en español](https://git-scm.com/book/es/v2){target="_blank"} 
- [Documentación de GitHub](https://docs.github.com/){target="_blank"} 
- [Configuración SSH](https://docs.github.com/es/authentication/connecting-to-github-with-ssh){target="_blank"} 
- [GitHub Pages](https://pages.github.com/){target="_blank"} 
- [GitHub Actions](https://github.com/features/actions){target="_blank"} 
- [Retos de programación de la comunidad](https://github.com/mouredev/){target="_blank"} 
- [Guía de Markdown en GitHub](https://docs.github.com/es/get-started/writing-on-github){target="_blank"} 
- [Sintaxis de Markdown](https://markdown.es/sintaxis-markdown/){target="_blank"}
