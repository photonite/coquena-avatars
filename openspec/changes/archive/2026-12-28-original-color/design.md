# Design

## Context

Each drawing is made of named parts, such as `head` or `bill`. Each facet has a tone, light to dark, on one paper color, or is white or ink. The library stores one drawing and a list of values per color.

## Goals / Non-Goals

**Goals:** natural colors for all 58 animals in all styles, from the same drawings.

**Non-Goals:** redrawing markings, or variants by sex, age or season.

## Decisions

**One table of natural colors, `tools/drawing-source/original.py`.** Each animal has a body color, a background and colors for the parts that differ, such as the toucan's bill. Tones work as before, so folds and shading stay. Alternative: hand-color each SVG. Rejected, because that means 174 files to keep in step.

**The seed never picks `original`.** Existing avatars stay the same, and a list of users keeps its bright, easily told apart colors. Alternative: make it a ninth choice for seeds. Rejected, because it would change the color of most seeds.

**It is a normal color value in the API** (`color: "original"`), with no new option.

## Risks / Trade-offs

- [A color may be wrong for a species] → The owner reviews a sheet of all 58; a fix is one line in the table.
- [Larger files] → Measured, and the README sizes updated.
