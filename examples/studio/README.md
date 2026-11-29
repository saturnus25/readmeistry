<h1 align="center">✦ The visual studio</h1>
<p align="center"><strong>One source. Different art directions. Real depth.</strong></p>
<p align="center"><img src="assets/scene-ribbons.png" width="880" alt="Synthetic dark green workspace floating over intersecting green and teal ribbons, with a soft shadow outside the backdrop"></p>

> [!NOTE]
> All interface and terminal images on this page are synthetic design fixtures. They do not represent a released application, a verified command or an actual scan. The source images are available below for inspection. No third-party screenshot is redistributed.

## 🎨 One image, three treatments

The same synthetic UI is the subject in each treatment. The renderer changes the environment, not the software, displayed records or interface colors.

<p align="center"><img src="assets/scene-contours.png" width="880" alt="The same workspace over a dark blue-green background with curved contours, a dotted pattern and external shadow"></p>

**Technical contours.** Signal-inspired arcs, off-axis light and a restrained dot pattern. The accent geometry is visible in the margins, while the actual interface remains the focal point.

<p align="center"><img src="assets/scene-floating.png" width="880" alt="The same workspace on a transparent canvas with a dark diffuse shadow under it and a subtle edge"></p>

**Transparent floating.** No colored frame at all. The scene uses the page as its backdrop and keeps contact and ambient shadows separate. View on both light and dark backgrounds; a dark shadow has lower contrast on a dark page.

| | Treatment | How it is built |
| :--: | :-- | :-- |
| ◇ | **Layered ribbons** | Custom geometry, independent radial lights and a centered subject. |
| 🔎 | **Contours** | Signal-like pattern, asymmetric lighting and restrained accent shapes. |
| ✦ | **Floating** | Transparent outer canvas, fine rim, broad shadow and tighter contact shadow. |

## 🧩 Extend the composition

<p align="center"><img src="assets/scene-terminal.png" width="880" alt="Synthetic terminal transcript over contrasting lavender and peach color fields with external shadow"></p>

The terminal treatment uses a different palette and geometry. No fake platform title bar is added. Its text is explicitly synthetic.

<p align="center"><img src="assets/scene-pair.png" width="880" alt="A synthetic workspace and terminal illustration positioned side by side on an abstract backdrop"></p>

A multi-subject composition can explain two views together. At narrow widths, embed the relevant individual screenshot instead of relying on the small combined view for essential information.

## 🛠️ Reproduce or redesign

<p align="center"><img src="assets/layer-map.svg" width="880" alt="Four stages: design the backdrop, add independent ambient and contact shadows, preserve the subject, and composite the final scene on a separate canvas"></p>


From the root of Readmeistry, with Python and Pillow available:

```shell
python scripts/compose_scene.py examples/studio/assets/scene-ribbons.json new-presentation.png
```

The JSON defines the image canvas, backdrop lights and shapes, the foreground size and the independent shadows. A single subject is centered by default; the paired scene explicitly selects free placement. Adjust the configuration to your own project; use a different local output filename to avoid overwriting existing files.

| Resource | Purpose |
| --- | --- |
| [UI fixture](assets/fixture-ui.png) and [terminal fixture](assets/fixture-terminal.png) | Original synthetic source files, without presentation framing |
| [Ribbons configuration](assets/scene-ribbons.json) | Custom shape and lighting example |
| [Contours configuration](assets/scene-contours.json) | Technical pattern example |
| [Floating configuration](assets/scene-floating.json) | Transparent canvas and two independent shadows |
| [Terminal configuration](assets/scene-terminal.json) | Custom contrasting composition |
| [Pair configuration](assets/scene-pair.json) | Multiple independently placed subjects |
| [Fixture generator](make_fixtures.py) | Recreate synthetic originals; installed font availability affects results |

[Backdrop design guide](../../references/backdrops-and-depth.md) · [Scene format reference](../../references/scene-compositor.md) · [Art direction workbench](../../references/art-direction-workbench.md)
