<p align="center">
  <img src="assets/readme/hero.svg" alt="Ilustración editorial abstracta en lavanda y coral" width="880">
</p>

<h1 align="center">Readmeistry</h1>
<p align="center"><a href="README.md">English</a> · Español</p>
<p align="center"><strong>Del repositorio al README que apetece leer.</strong></p>
<p align="center">Una skill de Codex para escribir documentación verificable, visualmente expresiva y fácil de utilizar.</p>
<p align="center">
  <a href="references/catalog.md"><img src="assets/readme/references.svg" alt="Referencias"></a>
  <a href="references/structure.md"><img src="assets/readme/structures.svg" alt="14 estructuras"></a>
  <a href="scripts/check_readme.py"><img src="assets/readme/validator.svg" alt="Validador local"></a>
</p>
<p align="center">
  <a href="#instalacion"><strong>⚡ Instalar</strong></a> ·
  <a href="#uso">Primer README</a> ·
  <a href="#diseno">Diseño</a> ·
  <a href="#recursos">Referencias</a>
</p>

---

## ✦ Qué hace

Readmeistry inspecciona el código antes de escribir. Combina una dirección visual adaptada al proyecto con instrucciones reproducibles y controles técnicos.

| | Enfoque | Resultado buscado |
| :--: | :-- | :-- |
| 🎨 | **Identidad visual** | Color, símbolos, composición y una portada propia. |
| 🔍 | **Evidencia** | Comandos y capacidades respaldados por el repositorio. |
| 🧩 | **Estructura** | Secciones adaptadas a CLI, GUI, bibliotecas y otros proyectos. |
| 🛡️ | **Revisión** | Errores bloqueantes y afirmaciones sin verificar detectados antes de entregar. |

<a name="instalacion"></a>

## ⚡ Instalación

**Requisito:** Codex con soporte para skills. No necesitas instalar dependencias para usar sus instrucciones.

Extrae el ZIP y copia la carpeta `readmeistry` dentro de:

```text
%USERPROFILE%\.agents\skills\
```

La estructura debe quedar así:

```text
.agents/
└── skills/
    └── readmeistry/
        ├── SKILL.md
        ├── assets/
        ├── references/
        ├── evals/
        └── scripts/
```

> [!TIP]
> Para instalarla únicamente en un proyecto, utiliza `.agents/skills/readmeistry/` en la raíz del repositorio. Consulta la [documentación oficial de Codex](https://developers.openai.com/codex/skills).

<a name="uso"></a>

## 🪄 Tu primer README

Abre el repositorio en Codex y solicita:

```text
$readmeistry Analiza el repositorio y reescribe README.md.
Crea una identidad visual propia con colores, símbolos y emojis.
Verifica comandos, requisitos y funcionalidades antes de entregar.
```

**Inspección → Dirección visual → Redacción → Verificación**

La skill debe respetar la marca existente, adaptar el diseño al proyecto y explicar qué comprobaciones ha realizado.

<a name="diseno"></a>

## ✨ Arte real, no solo texto organizado

Las creaciones y reescrituras completas utilizan Showcase por defecto. Se exige una portada con identidad, una segunda pieza visual informativa e iconografía expresiva adaptada al proyecto. La skill genera SVG locales y verifica que estén realmente incorporados al README. Consulta el [ejemplo completo](examples/showcase/README.md) y el [proceso de producción](references/visual-production.md).

<p align="center"><img src="assets/readme/process.svg" width="880" alt="Proceso de inspección, diseño, escritura y revisión"></p>

## 🎨 Diseño con personalidad

No todos los proyectos necesitan la misma estética. La paleta, los símbolos y la composición deben responder a su propósito.

| Tipo de proyecto | Dirección visual |
| :-- | :-- |
| 🖥️ Aplicación de escritorio | Identidad de producto, capturas reales y descarga visible. |
| ⌨️ Herramienta CLI | Estética técnica, ejemplos breves y comandos copiables. |
| 🛡️ Seguridad | Contraste, advertencias claras y lenguaje preciso. |
| 📦 Biblioteca | Tipografía limpia, ejemplos de código y badges útiles. |

[Guía de dirección visual](references/visual-direction.md) · [Iconografía](references/iconography.md) · [Componentes y plantillas](assets/layouts.md)

<a name="recursos"></a>

## 📚 Una biblioteca de referencias

Referencias de proyectos y guías analizados como referencias editoriales, no como plantillas para copiar.

| Referencia | Qué aporta |
| :-- | :-- |
| [Ripgrep](https://github.com/BurntSushi/ripgrep) | Comparativas y límites técnicos. |
| [PowerToys](https://github.com/microsoft/PowerToys) | Identidad visual y organización. |
| [Zoxide](https://github.com/ajeetdsouza/zoxide) | Ejemplos concisos y primer uso. |
| [Diátaxis](https://diataxis.fr/) | Arquitectura de documentación. |

[Explorar el catálogo completo →](references/catalog.md)

<details>
<summary><strong>Ver todos los recursos de la skill</strong></summary>

- [Instrucciones principales](SKILL.md)
- [Estructuras por tipo de proyecto](references/structure.md)
- [Diseño editorial](references/editorial-design.md)
- [Verificación técnica](references/verification.md)
- [Control de calidad](references/quality-gate.md)
- [Escenarios de regresión propuestos](evals/scenarios.md)

</details>

## 🖼️ Del marco plano a una composición con profundidad

<p align="center"><img src="examples/studio/assets/scene-ribbons.png" width="880" alt="Interfaz sintética en verde oscuro que flota sobre geometrías en verde y azul, con sombra exterior suave"></p>

**El fondo es un escenario, no un marco.** Crea composiciones con iluminación, geometrías, capas de color y texturas opcionales. Separa las sombras ambientales y de contacto de la captura y del fondo; también puedes prescindir completamente del fondo y hacer que la imagen flote sobre el README.

[Explorar cinco composiciones visuales](examples/studio/README.md) · [Formato de escenas](references/scene-compositor.md)

La imagen anterior es una interfaz sintética de enseñanza, no una captura de software real. [Traceglass](examples/traceglass/README.md) demuestra una estética expresiva basada en la identidad de un proyecto. La skill permite tratar capturas reales sin cambiar sus datos, componer SVG propios y crear gráficos a partir de datos verificables. Las metáforas describen sensaciones, no objetos que deban aparecer.

[Interpretación del brief](references/brief-translation.md) · [Capturas](references/screenshots.md) · [Fondos y profundidad](references/backdrops-and-depth.md) · [Dirección artística](references/art-direction-workbench.md) · [Recursos gráficos](references/asset-recipes.md) · [Lenguaje gráfico](references/graphic-language.md) · [Gráficos](references/data-visualization.md) · [Revisión renderizada](references/render-review.md)

El compositor opcional utiliza Python 3.9+ y Pillow 10.1+. No es necesario instalar Pillow para utilizar las instrucciones de la skill.


## ✦ Atelier: diseño sin depender de plantillas

<p align="center"><img src="examples/atelier/assets/prism.svg" width="880" alt="Interfaz sintética flotando sobre curvas de color esmeralda y azul, con sombra exterior"></p>

La versión 1.6.1 trata la composición como un lenguaje visual abierto, con capturas individuales centradas por defecto. La [galería Atelier](examples/atelier/README.md) compara un escenario curvo, una ventana flotante transparente y una composición de terminal asimétrica. Son interfaces sintéticas de enseñanza; los efectos están integrados en los recursos reales.

| Taller | Qué aporta |
| :-- | :-- |
| 🎨 [Gramática visual](references/visual-grammar.md) | Formas originales, iluminación, tipografía y ritmo. |
| 🧰 [Producción](references/production-playbook.md) | Elegir el medio adecuado o crear un procedimiento propio. |
| 🪟 [Laboratorio de recursos](references/asset-lab.md) | SVG híbridos, inspección de recursos y comparación en ambos temas. |
| 🧭 [Composición de página](references/page-patterns.md) | Diseñar la lectura completa, no solo el banner. |
| 🎞️ [Movimiento y medios](references/motion-and-medium.md) | Demostraciones reales, secuencias y alternativas estáticas. |
| 🔍 [Revisión creativa](references/creative-review.md) | Comparar direcciones artísticas y corregir defectos. |

Las herramientas son opcionales; no delimitan la creatividad. Consulta [compatibilidad y accesibilidad](references/delivery-and-accessibility.md) para conservar la funcionalidad de GitHub y el texto nativo.

## ◇ Equilibrio sin monotonía

Una captura individual queda centrada en ambos ejes respecto a su fondo. La geometría del fondo puede ser asimétrica y la sombra exterior es independiente. Las composiciones editoriales descentradas y con varias imágenes siguen disponibles mediante `layout: free`. Consulta la [guía de alineación](references/alignment-and-balance.md).

## ✅ Control de calidad

El objetivo editorial es **90/100**, con un mínimo visual de **48/55** para el perfil expresivo y ningún error bloqueante. Una presentación bonita no compensa datos falsos; unos datos correctos tampoco justifican un diseño genérico.

Puedes ejecutar el validador opcional con Python 3 desde la carpeta de la skill:

```powershell
python scripts/check_readme.py README.md
```

> [!NOTE]
> El validador local comprueba enlaces relativos simples, anclas aproximadas, jerarquía, HTML y residuos de plantillas. No comprueba enlaces externos ni demuestra que los comandos funcionen. Los escenarios de regresión son especificaciones, no pruebas ejecutadas en Codex.

## 🤝 Contribuir

[Ejemplos](examples/README.md) · [Contribuciones](CONTRIBUTING.md) · [Licencia MIT](LICENSE) · [Cambios](CHANGELOG.md)

---

<p align="center"><strong>✦ Diseño que invita a leer. Documentación que sirve para actuar. ✦</strong></p>
