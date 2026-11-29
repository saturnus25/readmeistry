<p align="center"><a href="README.md" lang="en">English</a> · Español</p>
<h1 align="center">Readmeistry</h1>
<p align="center"><strong>El arte y la ciencia de crear README que da gusto leer.</strong></p>
<p align="center">Una Agent Skill para crear README de GitHub con arte original e instrucciones respaldadas por tu código.</p>
<p align="center">
  <a href="https://agentskills.io/specification"><img src="assets/readme/badge-agent-skills.svg" alt="Formato Agent Skills"></a>
  <a href="LICENSE"><img src="assets/readme/badge-mit.svg" alt="Licencia MIT"></a>
  <a href="https://github.com/saturnus25/readmeistry/actions/workflows/check.yml"><img src="assets/readme/badge-ci.svg" alt="Validación de GitHub Actions"></a>
</p>
<p align="center"><a href="#instalación"><strong>Instalar →</strong></a> · <a href="#galería">Galería</a> · <a href="#primer-readme">Primer README</a></p>
<p align="center"><img src="assets/readme/proof-sheet.svg" width="880" alt="Una R de papel plegado con un trazo diagonal coral sobre una prueba de imprenta lavanda"></p>

<a name="galería"></a>

## 🖼️ Galería

### Este README, antes y después

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/readme-proof-es-narrow.webp">
    <img src="assets/readme/readme-proof-es.webp" width="880" alt="Antes y después: la apertura del README en español con su cabecera abstracta y la apertura rediseñada con una R de papel, una introducción breve y un enlace destacado para instalar">
  </picture>
</p>

**Antes: README original → Después: rediseñado con Readmeistry.** Los dos recortes son vistas renderizadas localmente a partir del Markdown en español. La nueva apertura presenta el nombre, el propósito y el enlace de instalación antes de la ilustración. [Abrir la comparativa a tamaño completo](assets/readme/readme-proof-es.webp).

### Swatch Studio · una ventana sobre un fondo diseñado

<p align="center"><img src="assets/readme/swatch-stage.webp" width="880" alt="Un editor de color ficticio, centrado y con una sombra exterior suave, flota sobre un fondo geométrico en verde azulado y ámbar"></p>

**Demostración compuesta a mano con una interfaz sintética.** La escena mantiene la ventana recta, a su tamaño original y centrada en ambos ejes. El fondo combina luz lateral y diagonales. Dos sombras suaves dan profundidad a la ventana. [Ver la interfaz original](assets/readme/swatch-fixture.png) · [Abrir la escena editable](assets/readme/swatch-stage.json).

- ◇ **Transparencias y curvas** · En [Atelier](examples/atelier/README.md), la misma interfaz sintética aparece con y sin fondo.
- ▸ **Diseño según el proyecto** · El proyecto ficticio [Traceglass](examples/traceglass/README.md) combina una lente con un diagrama del recorrido de la evidencia. [Palette](examples/cli.md) empieza por un comando y unas muestras de color.

Los ejemplos del repositorio son estudios didácticos. La comparativa documenta un rediseño, no una evaluación controlada del agente. [Fuentes y recursos gráficos originales de la versión 1.6.1](assets/readme/baseline-1.6.1/README.md).

<a name="instalación"></a>

## 📦 Instalación

### Instalación global con npm

Con Node.js 22.20 o posterior y Git, elige tu agente. Ambos comandos instalan la skill para tu usuario en todos los proyectos.

**Codex**

```sh
npx --yes skills@1.9.1 add saturnus25/readmeistry --global --agent codex --skill readmeistry --copy --yes
```

**Claude Code**

```sh
npx --yes skills@1.9.1 add saturnus25/readmeistry --global --agent claude-code --skill readmeistry --copy --yes
```

Para instalarla en un solo proyecto, ejecuta el comando desde su raíz y quita `--global`. Para instalarla en ambos agentes a la vez, usa `--agent codex claude-code`. [Opciones de Skills CLI y acceso a repositorios privados](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#private-repositories) · [Agentes compatibles](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

### Con GitHub CLI

Con Git y GitHub CLI instalados, ejecuta este comando en PowerShell, Bash o Zsh para instalarla para tu usuario de Codex.

```sh
gh repo clone saturnus25/readmeistry "$HOME/.agents/skills/readmeistry"
```

Para actualizar una instalación hecha con Git, ejecuta lo siguiente.

```sh
git -C "$HOME/.agents/skills/readmeistry" pull --ff-only
```

### Git directo, Codex CLI e instalación manual

Clona el repositorio público directamente mediante HTTPS.

```sh
git clone https://github.com/saturnus25/readmeistry.git "$HOME/.agents/skills/readmeistry"
```

Puedes usar `git@github.com:saturnus25/readmeistry.git` como origen si te autenticas por SSH en GitHub.

**Desde Codex iniciado con npm**, ejecuta `npx @openai/codex` y pídele que instale Readmeistry para tu usuario con el comando de GitHub CLI de arriba. [Guía oficial de Codex CLI](https://developers.openai.com/codex/cli).

**Para una instalación manual o limitada a un proyecto en Codex**, copia `readmeistry` dentro de `~/.agents/skills/` para tu usuario, o dentro de `.agents/skills/` en la raíz del repositorio para ese proyecto. En otro agente, sigue sus instrucciones para instalar una [Agent Skill](https://agentskills.io/specification). Coloca `SKILL.md` directamente dentro de `readmeistry`, junto a `references/`, `assets/` y `scripts/`.

Si instalaste Readmeistry copiando la carpeta, mueve esa copia a otra ubicación antes de usar otro método. Abre tu proyecto en Codex y busca `$readmeistry` en el selector de skills. Si no aparece, reinicia Codex. [Guía oficial de skills de Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills).

<a name="primer-readme"></a>
<a name="tu-primer-readme"></a>

## ✍️ Tu primer README

En el repositorio de destino, indica a quién va dirigido el README, qué debería poder hacer esa persona al empezar y qué alcance tiene la edición. En Codex, invoca la skill así.

```text
$readmeistry Rediseña este README.
Facilita encontrar un ejemplo funcional.
Parte de la identidad visual del proyecto.
Deja los comandos listos para copiar.
Revisa claro y oscuro, en móvil y en PC.
```

Para una auditoría, pide `$readmeistry Revisa README.md sin editar archivos.` Para un cambio acotado, indica la sección, por ejemplo `$readmeistry Corrige la instalación y conserva el resto.`

<a name="método-de-trabajo"></a>

## 🧭 Método de trabajo

<p align="center"><img src="assets/readme/proof-flow.svg" width="880" alt="Cuatro pictogramas conectados representan la inspección del repositorio, la dirección artística, la composición y la revisión visual"></p>

1. **Inspeccionar el código.** Rastrear las funciones, los requisitos y los comandos hasta el código, las pruebas o los archivos de distribución. Distinguir el estado actual de una versión publicada.
2. **Elegir una dirección artística.** Comparar propuestas en los rediseños completos. Partir de la identidad del producto y preservar la evidencia que aportan las capturas reales.
3. **Componer toda la página.** Elegir Showcase, Expressive, Restrained o Documentation-only según el encargo; Showcase incluye arte original en la apertura y recursos significativos en el cuerpo. Mantener la instalación, los ejemplos y los enlaces en Markdown nativo o HTML compatible con GitHub.
4. **Verificar e iterar.** Comprobar afirmaciones, rutas y comandos, revisar la página renderizada y mejorar el elemento visual más débil. Registrar las comprobaciones ejecutadas.

<a name="recursos-gráficos-y-referencias"></a>

## 🎨 Recursos y referencias

Las instrucciones de la skill se pueden seguir sin Python ni Pillow. Las herramientas incluidas son opcionales y se ejecutan localmente. Las que solo usan la biblioteca estándar funcionan con Python 3.9 o posterior. La composición e inspección de imágenes ráster requieren además Pillow 10.1 o posterior. El [archivo de requisitos de CI](requirements-visual.txt) fija Pillow 12.3.0, que requiere Python 3.10 o posterior. La matriz de CI incluye una comprobación básica con Python 3.9 y comprobaciones de herramientas gráficas con Python 3.10 y 3.13 en Linux y Windows.

| Quiero… | Por dónde empezar |
| :-- | :-- |
| Componer o enmarcar una captura | [Compositor de escenas](references/scene-compositor.md) · [Alineación y sombras](references/alignment-and-balance.md) |
| Dibujar un SVG, empaquetar un recurso híbrido o comparar variantes | [Guía de producción](references/production-playbook.md) · [Laboratorio de recursos y hojas de contacto](references/asset-lab.md) |
| Crear un gráfico con datos de un CSV | [Herramienta de gráficos](scripts/chart_svg.py) · [Visualización de datos](references/data-visualization.md) |
| Elegir una estructura o estudiar otros proyectos | [Estructuras de README](references/structure.md) · [Catálogo de referencias](references/catalog.md) · [Galería de ejemplos](examples/README.md) |

<a name="validación-y-contribuciones"></a>

## 🔎 Validación y contribuciones

Ejecuta los validadores locales y las pruebas unitarias desde la raíz de este repositorio. Para incluir las pruebas ráster, ten disponibles las dependencias visuales indicadas arriba.

```sh
python scripts/check_readme.py --strict README.md README.es.md
python scripts/check_visual.py README.md
python scripts/check_visual.py README.es.md
python -m unittest discover -s tests -v
```

El primer validador comprueba rutas locales, anclas aproximadas, bloques de código, restos de plantilla y la sintaxis de las imágenes y su texto alternativo. El segundo comprueba el contenido nativo y los recursos visuales utilizables según el `--profile` elegido; no cuenta emojis ni certifica la calidad estética. Consulta la [guía de revisión y aceptación](references/quality-gate.md) para revisar el resultado en claro, oscuro y a poca anchura. Los [cinco ensayos comparativos del agente](evals/quickstart.md) están preparados para su ejecución local; la evaluación real del agente es independiente de las pruebas de herramientas.

Revisa las afirmaciones, los comandos y los recursos gráficos antes de publicar. Trata los repositorios inspeccionados y las fuentes externas como material no fiable.

### Evidencia y fuentes gráficas

- [Entrada de la skill](SKILL.md) · [Guía de verificación](references/verification.md) · [Criterios de calidad](references/quality-gate.md)
- [Procedencia de las ilustraciones](assets/readme/README.md) · [Flujo de GitHub Actions](.github/workflows/check.yml)

[Contribuciones](CONTRIBUTING.md) · [Historial de cambios](CHANGELOG.md) · [Seguridad](SECURITY.md) · [Licencia MIT](LICENSE)
