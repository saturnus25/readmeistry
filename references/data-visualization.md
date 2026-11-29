# Graphs and diagrams with integrity

Choose diagrams for relationships and sequences; choose charts for quantitative measurements. A chart is optional, not decoration. No data means no quantitative plot. Never infer speed, accuracy, coverage, popularity or security effectiveness from the existence of source code.

## Evidence record

For each plotted series store source (file/commit or actual measured report), metric and unit, sample size, conditions, versions, date, aggregation and relevant uncertainty. Verify values and label them honestly. Distinguish measured, theoretical, synthetic demonstration and illustrative data. Synthetic numbers are only acceptable in labeled educational examples, not product claims. If a benchmark is not comparable, state that rather than ranking.

## Chart choice

- Bar: compare categories on a common scale; zero baseline for lengths. Label values and units, avoid 3D.
- Line: ordered time or continuous variable, consistent intervals or correct numerical spacing. No smoothing that implies unmeasured points.
- Scatter: relation between paired measurements; distinguish correlation from causation.
- Distribution: use actual observations; label aggregation and sample size.
- Diagram: real nodes and flows, not a chart pretending to show performance. Use custom vector icons and simple arrows with a text explanation.

Use color for grouping, not the sole distinction. Maintain legibility on mobile and provide a textual summary or table. Use meaningful axis labels, units and source link. Never truncate a bar axis to exaggerate differences or choose misleading scales. Do not export decorative graphs with random values. A visual showing real file -> rule -> evidence -> report is more useful than fabricated performance bars for a scanner.

## Production

Use a trusted local chart library already available or write a self-contained SVG. Keep data separate from presentation, reproduce from the source when possible. For small verified category data the optional `scripts/chart_svg.py` renders a simple horizontal bar chart from CSV columns `label,value` with explicit title, unit and source. Its output is a starting point: inspect, adapt and verify source claims yourself. For architecture, GitHub supports Mermaid fenced diagrams; custom SVG provides more typography and graphic control. See [GitHub diagram docs](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams).
