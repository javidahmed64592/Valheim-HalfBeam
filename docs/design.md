# Half Beam: Design

## Aim

Shorter versions of the game's beams and poles that look as if they had always been there: the same thickness, and trims and patterns that aren't squashed.

## How It Works

`Pieces/PieceVariantRegistry.cs` lists every piece, and is the only file to change to add one. At startup `PieceVariantFactory` copies each source piece and makes it shorter, in one of three ways:

| Way | For | Why |
|---|---|---|
| Scale it along the beam | Plain wood, logs, ashwood, grausten, flametal, timber | There is nothing to distort |
| Cut a slab out and close the gap (`MeshCut`) | Darkwood, wood iron, decorated timber | Trims, bands and rings keep their size |
| Scale all but one part (`KeepSpan`) | Dvergr poles | The copper band keeps its size, and the wood has no place to cut |

A cut works when the beam looks the same on both sides of the slab, a whole number of pattern repeats apart. The positions come from `modkit cut <source> --factor <f>` in [ModKit](https://github.com/javidahmed64592/Valheim-ModKit), which also makes the icon the same way. `modkit profile` shows whether a mesh has such places.

Only the visible meshes (new, worn and broken) are cut. Colliders, snap points, snow and debris are scaled.

## Decisions

- **Cut only what has a pattern.** Timber was cut at first and showed seams, because its planks are barrel-shaped with a grain over the whole length. It's scaled now.
- **Decorated timber at a quarter keeps two whole rings**, with the rest squashed by 25%, because whole rings look better than exact ones.
- **No piece repeats a length the game has**, so some sources have fewer sizes. Worn logs only exist at 4 m, so they get a 2 m half.
- **The 2 m dvergr pole is a full-length copy**, because the game has that pole but doesn't let players build it.
- **The log beam keeps all four snap points**, at the top and bottom of each end.
- **The ashwood "alt" diagonals were left out**, as their originals aren't in the hammer.
- **The order follows the hammer.** Pieces are listed in the order of their sources in the game's menu, longest first. Sources that aren't in the menu come next to their family. `Translations/English.json` has the same order.
- **Every piece is on the Architecture tab.** Some sources don't say where they belong, so it's set for all.
- **No settings and no patches**, so there is no SafePatcher here.

## Good to Know

- A mod can only change a mesh that is readable at runtime. Nearly all of these are; `ashwood_wall_beam_67` and the flametal beam aren't, so they can only be scaled.
- With more than two snap points, the beam's direction is the way they spread furthest. The medium grausten pieces are cubes, so theirs is written in the registry.
- Removing a piece from the registry removes it from players' worlds.
