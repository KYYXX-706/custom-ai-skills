---
name: printable-math-maps
description: Create and revise printable Chinese junior-high math mind maps with formula and PDF quality checks.
---

# Printable math maps
- Build a tree before styling: root → short branch heading → individual labeled leaves. Use whitespace to separate branches and align edge anchors. Default to black ink on white. Distinguish branches by spacing, line weight and hierarchy. Use color only when requested. Connect headings rather than enclosing paragraphs in boxes. No checkboxes.
- For landscape A4, fit the overview on one page. Add detail pages only when needed and within the requested page count. Prefer orderly page rhythm (large page title, underlined branch headers, explicit indented leaf relationships). Keep main text 11 pt or larger. A diagram must explain a mathematical relation, not decorate.
- Prefer native MathML for stacked fractions, full radical spans, superscripts, subscripts and complex equations; no download or remote runtime. Verify symbol meanings and constraints separately from glyphs. Use consistent triangle, parallel and perpendicular glyphs and verify actual PDF.
- Keep full source coverage, with a stable key per point; verify uniqueness, page count, paper size, non-clipping, replacement glyphs and visible symbols. Inspect the rendered PDF at high zoom for clipped fraction bars, radical spans and branch labels. For black-and-white output, check for stray color.
- Design references, not dependencies: https://github.com/markmap/markmap (hierarchy separated from presentation), https://github.com/KaTeX/KaTeX (structured, print-quality math).

交付前打开导出的导图，检查中文文件名、节点标题、图例和图中文字是否使用简体中文；公式、字母及有意保留的外文术语不改写。
