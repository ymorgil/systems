# **🛠️ Preparar el entorno de trabajo**
Antes de escribir el primer script necesitamos montar en nuestro equipo Windows un **entorno de trabajo** completo, el mismo que usaremos durante todo el módulo:

1. **winget**: el gestor de paquetes de Windows, para instalar programas desde la terminal.
2. **Windows Terminal**: una terminal moderna con pestañas desde la que trabajaremos.
3. **WSL con Ubuntu 26.04 LTS**: un Linux real dentro de Windows, donde escribiremos y ejecutaremos scripts de Bash.
4. **Visual Studio Code**: el editor de código.
5. **Git y GitHub**: para guardar el historial de nuestros scripts y subir el trabajo a la nube.

Al terminar esta página tendrás una carpeta `nombrescript` con tu primer script **hola mundo**, vinculada a un repositorio de GitHub en el que irás subiendo el resto de tu trabajo.

!!! warning "Requisitos previos"
    - Windows 10 (versión 2004 o superior) o Windows 11, actualizado.
    - Permisos de administrador en el equipo.
    - La **virtualización** activada en la BIOS/UEFI (Intel VT-x o AMD-V). Sin ella WSL 2 no arranca.

## 📦 winget
**winget** (*Windows Package Manager*) es el **gestor de paquetes** oficial de Windows. Funciona igual que `apt` en Ubuntu: en lugar de buscar una web, descargar un instalador y pulsar *Siguiente* varias veces, se instala un programa con un único comando.

| Comando | Descripción | Ejemplo |
|---|---|---|
| `winget search <nombre>` | Busca un programa en el catálogo | `winget search vscode` |
| `winget install <id>` | Instala un programa | `winget install Microsoft.WindowsTerminal` |
| `winget list` | Lista los programas instalados | `winget list` |
| `winget upgrade` | Muestra los programas con actualizaciones<br>Actualiza todos los programas | `winget upgrade`<br>`winget upgrade --all` |
| `winget uninstall <id>` | Desinstala un programa | `winget uninstall Microsoft.VisualStudioCode` |

### Comprobar que está instalado
winget viene incluido en Windows 11 y en las versiones actuales de Windows 10 dentro del **Instalador de aplicación** (*App Installer*). Abre **PowerShell** y escribe:

```powershell
winget --version
```

Si aparece un número de versión (por ejemplo `v1.x.x`), ya lo tienes. Si el comando no se reconoce, instala o actualiza **Instalador de aplicación** desde la **Microsoft Store** y vuelve a probar.

!!! tip "Aceptar los acuerdos"
    La primera vez que uses winget te pedirá aceptar los términos del origen `msstore`. Responde `Y` y pulsa <kbd>Enter</kbd>.

## 🖥️ Windows Terminal
**Windows Terminal** es la aplicación de terminal moderna de Microsoft. Reúne en una sola ventana, con **pestañas**, todas las consolas del sistema: PowerShell, Símbolo del sistema (cmd), Azure Cloud Shell y cada distribución de Linux que instalemos con WSL. Además permite personalizar temas, fuentes, atajos de teclado y dividir la ventana en paneles.

### Instalación
En Windows 11 ya viene instalada. En Windows 10, abre PowerShell e instálala con winget:

```powershell
winget install --id Microsoft.WindowsTerminal -e
```

Ábrela desde el menú Inicio buscando **Terminal**. Con la flecha **⌄** junto a las pestañas puedes abrir una consola nueva de cualquier tipo, y desde **Configuración** puedes elegir cuál se abre por defecto (cuando tengamos Ubuntu, nos interesa que sea esa).

## 🐧 WSL
**WSL** (*Windows Subsystem for Linux*, subsistema de Windows para Linux) permite ejecutar un **Linux real** dentro de Windows sin crear una máquina virtual a mano ni reiniciar en otro sistema. La versión actual, **WSL 2**, ejecuta un núcleo Linux auténtico sobre una máquina virtual ligera que Windows gestiona por nosotros, así que los comandos y scripts de Bash funcionan exactamente igual que en un servidor Ubuntu.

Para el módulo nos aporta:

- Un terminal de **Bash** con todos los comandos de Linux (`ls`, `grep`, `chmod`, `apt`...).
- Acceso a los archivos de Windows desde Linux en `/mnt/c/` y a los de Linux desde Windows en `\\wsl$\`.
- Integración con **VS Code**: editamos en Windows y ejecutamos en Linux.

### Instalar WSL
Abre **Windows Terminal como administrador** (clic derecho sobre el icono ➜ *Ejecutar como administrador*) y ejecuta:

```powershell
wsl --install --no-distribution
```

Este comando activa las características necesarias de Windows e instala WSL 2, pero todavía ninguna distribución. **Reinicia el equipo** cuando termine.

Tras reiniciar, comprueba que todo está correcto y actualizado:

```powershell
wsl --update
wsl --version
```

### Instalar Ubuntu 26.04 LTS
La distribución que usaremos es **Ubuntu 26.04 LTS** (*Resolute Raccoon*), la versión con soporte extendido más reciente de Canonical. En WSL su nombre es `Ubuntu-26.04`. Primero lista las distribuciones disponibles para confirmar que aparece en la columna **NAME**:

```powershell
wsl --list --online
```

Después instálala:

```powershell
wsl --install Ubuntu-26.04
```

Al acabar la descarga se abrirá Ubuntu y te pedirá crear tu usuario de Linux:

1. **Nombre de usuario**: en minúsculas y sin espacios ni tildes (por ejemplo `alumno`).
2. **Contraseña**: al escribirla **no se ve nada en pantalla**, es normal. Apúntala, la necesitarás para `sudo`.

Por último, actualiza los paquetes del sistema:

```bash
sudo apt update && sudo apt upgrade -y
```

!!! note "Si `Ubuntu-26.04` no aparece en la lista"
    Si `wsl --list --online` no muestra `Ubuntu-26.04` o la instalación responde *Invalid distribution name*, ejecuta antes `wsl --update` y vuelve a probar. Como alternativa, puedes instalar **Ubuntu** desde la **Microsoft Store** o descargar la imagen `.wsl` desde [ubuntu.com/download/wsl](https://ubuntu.com/download/wsl){:target="_blank"} y abrirla con doble clic.

Comandos útiles de WSL desde PowerShell:

| Comando | Descripción |
|---|---|
| `wsl -l -v` | Lista las distribuciones instaladas, su estado y su versión de WSL |
| `wsl -d Ubuntu-26.04` | Abre una distribución concreta |
| `wsl --set-default Ubuntu-26.04` | Establece la distribución por defecto |
| `wsl --shutdown` | Apaga todas las distribuciones (útil si algo se queda colgado) |

## 📟 Visual Studio Code
**Visual Studio Code** (VS Code) es un editor de código gratuito y multiplataforma de Microsoft. Es ligero, tiene terminal integrada, resaltado de sintaxis y autocompletado, y se adapta a cada lenguaje mediante **extensiones**. Lo veremos en detalle en [VSCode y Git](01vscode-git.md); aquí solo lo instalamos y lo conectamos con WSL.

### Instalación
Desde PowerShell (no hace falta que sea como administrador):

```powershell
winget install --id Microsoft.VisualStudioCode -e
```

!!! tip "Añadir VS Code al PATH"
    Si lo instalas con el instalador descargado de [code.visualstudio.com](https://code.visualstudio.com/){:target="_blank"}, marca la casilla **"Add to PATH"**. Así podrás abrir cualquier carpeta desde la terminal con `code .`

Abre VS Code y, desde el panel de **Extensiones** (icono de piezas de puzzle o <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd>), instala la extensión **WSL** de Microsoft. Es la que permite que VS Code trabaje con los archivos y la terminal de Ubuntu.

## 👋 Primer script: hola mundo
Abre **Windows Terminal**, entra en una pestaña de **Ubuntu-26.04** y crea la carpeta del proyecto dentro de tu usuario de Linux:

```bash
cd ~
mkdir nombrescript
cd nombrescript
code .
```

La primera vez, `code .` instala automáticamente el componente **VS Code Server** en Ubuntu y abre VS Code. En la esquina inferior izquierda debe aparecer **WSL: Ubuntu-26.04**, señal de que estás trabajando dentro de Linux.

1. En el **Explorador** pulsa *Nuevo archivo* y llámalo `hola.sh`.
2. Escribe el script y guárdalo con <kbd>Ctrl</kbd>+<kbd>S</kbd>:

    ```bash
    #!/bin/bash
    # hola.sh - Mi primer script en Bash
    echo "Hola mundo"
    echo "Soy $(whoami) y hoy es $(date +%d/%m/%Y)"
    ```

3. Abre la terminal integrada (<kbd>Ctrl</kbd>+<kbd>ñ</kbd> o menú *Terminal ➜ Nuevo terminal*), dale permiso de ejecución y ejecútalo:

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

## 🐙 GitHub: subir el trabajo
**GitHub** es una plataforma en la nube que aloja repositorios **Git**. Git guarda el historial de cambios de una carpeta en tu equipo; GitHub guarda una copia en internet para que no pierdas el trabajo, puedas trabajar desde cualquier equipo y el profesorado pueda revisarlo.

### 1. Crear la cuenta
1. Entra en [github.com](https://github.com/){:target="_blank"} y pulsa **Sign up**.
2. Regístrate con tu correo, una contraseña segura y un nombre de usuario (será público, elige uno profesional).
3. Verifica el correo con el código que te envían.

!!! tip "Seguridad"
    Activa la **verificación en dos pasos** (*Settings ➜ Password and authentication*). GitHub la exige a la mayoría de cuentas que suben código.

### 2. Configurar Git en Ubuntu
Ubuntu ya trae Git. Desde la terminal de Ubuntu, indica tu nombre y el correo de tu cuenta de GitHub (solo se hace una vez):

```bash
git --version
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@ejemplo.com"
git config --global init.defaultBranch main
```

Para identificarte ante GitHub sin escribir contraseñas usaremos **GitHub CLI** (`gh`):

```bash
sudo apt install gh -y
gh auth login
```

Responde a las preguntas: **GitHub.com** ➜ **HTTPS** ➜ *Authenticate Git with your GitHub credentials?* **Yes** ➜ **Login with a web browser**. Copia el código de un solo uso que aparece, pulsa <kbd>Enter</kbd>, pégalo en la página que se abre e inicia sesión.

### 3. Crear el repositorio en GitHub
1. En GitHub pulsa **+ ➜ New repository**.
2. **Repository name**: `nombrescript`.
3. Elige **Public** o **Private** según indique el profesorado.
4. **No** marques *Add a README*, *.gitignore* ni licencia: el repositorio debe crearse vacío porque el contenido ya lo tenemos en local.
5. Pulsa **Create repository** y copia la URL HTTPS que aparece (`https://github.com/tu-usuario/nombrescript.git`).

### 4. Vincular la carpeta, commit y push
En la terminal de VS Code, dentro de `nombrescript`:

```bash
git init
git add .
git commit -m "Primer script: hola mundo"
git remote add origin https://github.com/tu-usuario/nombrescript.git
git push -u origin main
```

| Comando | Qué hace |
|---|---|
| `git init` | Convierte la carpeta en un repositorio Git |
| `git add .` | Prepara (*stage*) todos los archivos para el siguiente commit |
| `git commit -m "..."` | Guarda una instantánea de los cambios con un mensaje |
| `git remote add origin <url>` | Vincula la carpeta local con el repositorio de GitHub |
| `git push -u origin main` | Sube los commits a GitHub y deja vinculada la rama `main` |

Recarga la página del repositorio en GitHub: debe aparecer `hola.sh`.

!!! tip "Atajo con GitHub CLI"
    Los pasos 3 y 4 pueden hacerse con un solo comando desde la carpeta, tras `git init`, `git add .` y `git commit`:
    `gh repo create nombrescript --private --source=. --push`

### 5. A partir de ahora
Cada vez que termines un script o un ejercicio, súbelo con el mismo ciclo:

```bash
git add .
git commit -m "Describe brevemente el cambio"
git push
```

!!! warning "Haz commits pequeños y frecuentes"
    Un commit por ejercicio o por cambio importante, con un mensaje que explique **qué** has hecho. Así tendrás un historial claro y podrás volver atrás si algo se rompe.
