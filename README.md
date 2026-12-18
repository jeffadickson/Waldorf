# Waldorf Road | A hillside history

[CalCivic survey, DWG and slope analysis](Fieldwork/Waldorf/CalCivic/README.md) · [Five corners and power pole](Fieldwork/Waldorf/Waldorf-Corners.jpg)

[Waldorf iron pipes and orchard bolts](Fieldwork/Orchard/Monuments.md) · [26 verified county scans](Fieldwork/Orchard/Survey-Index.md)

[Orchard, Rustic Lane and the Columbo house](Fieldwork/Orchard/README.md) · [1928 aerial and recorded map](Fieldwork/Orchard/Flintridge-Orchard-1928.pdf)

Run `python3 restore.py --orchard` from the repository root for the orchard atlas and map archives alone. The `--fieldwork` option includes them too.

**La Cañada Flintridge and Glendale, California · 1914–2026**

## Foothill and Waldorf fieldwork

[Golf courses, riding trails and freeway photographs](Fieldwork/README.md) · [1922 golf map](Fieldwork/Golf/Flintridge-Park-1922.jpg) · [Original 1920 promotion](Fieldwork/Golf/Flintridge-1920.pdf) · [Waldorf survey guide](Fieldwork/Waldorf/Waldorf-Survey-Guide.pdf) · [1999 survey](Surveys/RS168-019.pdf)

Run `python3 restore.py --fieldwork` after cloning to assemble the full photo atlas, 1966 map and research ZIP and verify the Fieldwork files.

In the 1938 aerial, two pale lines approach the present end of Waldorf Road. One sweeps west toward a hairpin on St. Katherine Drive. The other is barely visible in the brush. It bends toward Waldorf near 807. Why is it so hard to match either line to the neighborhood today?

[Read the investigation](FINDINGS.md) · [Sources and map sheets](REFERENCES.md) · [Records still needed](NEXT-STEPS.md) · [Flight index](Sources.csv)

![The two traces on the 1938 aerial](Views/page-101.jpg)

## See the 210 take shape

Download [Freeway.html](LCF/Freeway.html) using GitHub’s **Download raw file** button and open it in a browser. Start at the western grading site. Choose **Compare with 1968** and drag the divider across the March 1971 frame. Then select **Full corridor** and May 1975 to follow the completed route through town.

![1968, 1971 and 1976 on the western approach](LCF/210-sequence.jpg)

The broad diagonal clearing cuts through the street grid on the western approach. [UCSB flight TG-2755, frame 29-53](https://mil.library.ucsb.edu/ap_images/tg-2755/tg-2755_29-53.tif) ends west of the central tunnel. For views inside La Cañada during the gap, the [Lanterman House exhibit](https://www.lantermanhouse.org/freeway-exhibit) documents the tunnel work, demolition and opening on November 30, 1972. The viewer links directly to the Valley Sun images. [Freeway frame index](LCF/Freeway-frames.csv) · [Construction and terrain notes](LCF/README.md)

## Explore La Cañada Flintridge in 3D

[Download the compact viewer](LCF/LCF-Explore.html) and open the saved file locally. Use **Overhead** to compare maps, **Waldorf** for the ridge or **Orbit** for a rotating view. The middle slider fades the 1953 survey sheet over any photograph. **Modern contours** selects the updated lidar surface.

| Question | Best starting point |
|---|---|
| How did development spread from 1928 onward? | [City aerial timeline](LCF/LCF-Timeline.html) · [95 source frames](LCF/LCF-Frames.csv) |
| How does the terrain look in a 3D application? | [1928 aerial](LCF/LCF-1928.glb) · [1953 survey](LCF/LCF-Survey.glb) · [Modern contours](LCF/LCF-Modern.glb) · [Tabletop USDZ](LCF/LCF-Tabletop.usdz) |
| What changed near 807? | [Ridge timeline and cut/fill view](LCF/Waldorf-Timeline.html) · [Interpretation](LCF/Read-me.md) |
| Did a bridle path cross Lot 35? | [Compare two historic map fits](LCF/Bridle-Paths.html). The same ink shifts roughly 1,200 feet near 807, so the crossing remains unresolved. |
| Which elevations can I inspect in GIS? | [Early estimate](LCF/Historic-grid.tif) · [Recent 4 m grid](LCF/Recent-4m.tif) · [100 ft contours](LCF/Recent-100ft.gpkg) · [Tile sources](LCF/Lidar-sources.json) |

**Read the dates separately.** The 1953 Pasadena sheet combines field surveys from 1924, 1925, 1933 and 1934. The estimated early mesh uses those contours, modern elevation guidance and local stereo estimates. The updated modern mesh uses USGS lidar products published in 2025. Moving the terrain slider blends two surfaces. No survey establishes the intermediate heights or a precise volume of earth moved. [Model method and limitations](LCF/LCF-Guide.md)

### Restore the large downloads

For the new models and videos only, extract the repository ZIP or clone it and run `python3 restore.py --lcf` from the repository root. On Windows use `py restore.py --lcf`. No third-party packages or network connection are required for this step. It assembles the original high-resolution viewer, survey raster and videos from numbered files and verifies the new collection. The standalone HTML links above work without restoration.


## Fly around the ridge

[Watch the 30-second orbit](Waldorf-Orbit.mp4) or explore the interactive model.

[Open the 3D viewer](Flyaround.html) by downloading the raw HTML and opening it locally. Drag to orbit and tilt. Switch between the historical reconstruction, current imagery and street map. The gold marker locates 807 and the compass shows north. [How the surface was estimated](Research/README.md).

![Orbit facing south](Views/Orbit.jpg)

[Looking south in 1914](Views/South-1914.png) is an AI-generated interpretation. The vegetation, clearing and visibility in 1914 are unknown. The flyaround uses a real 1928 aerial instead.

## Open the collection

- **Quick comparison** — Download [the smaller standalone viewer](Compare.html) and open it in a browser. The historical layers are approximate. The original viewer preserves the higher resolution images.
- **Read the new work** — [Terrain and drainage study, atlas pages 99–107](Terrain-study.pdf). The maps include modern parcel boundaries and the 1949 drainage line.
- **Full archive** — Download the repository ZIP from GitHub's Code menu and extract it, or clone this repository. In that folder run `python3 restore.py` (Windows users can run `py restore.py`). The 2008 TIFF is retrieved from UCSB when missing, so an internet connection is needed for that scan. No extra Python packages are needed. This joins large files stored in numbered parts and checks their SHA-256 hashes. Open **Waldorf-Ridge-Atlas.pdf** and **Waldorf-Time-Machine.html**.
- **Already have the assembled ZIP?** The PDF, original scans and full viewer are ready to open after extraction. No script is needed.

## Guide to the 107-page atlas

| Pages | Material |
|---|---|
| 2–7 | Possible crossing, original ridge boundary, clearing, hotel and riding map |
| 8–23 | Photograph and aligned views |
| 24–37 | Full frames, UCSB index and registration notes |
| 38–98 | County records, including 1914 Lot 35 on page 56 |
| 99–103 | Historical and modern terrain, profiles and stereo estimates |
| 104–107 | Drainage records, terrain reversal and alignment sensitivity |

**Aerials** contains aligned images, previews and 11 full TIFF scans after restoration keyed by the ID in Sources.csv. **Surveys** contains county map sets and the city trails plan. **Views** includes individual comparisons. **Earlier editions** preserves superseded interpretations, including an earlier road alignment. **Research** contains working scripts and selected data. **Reference** holds additional background scans.

The original records and images retain their source rights. No blanket license is asserted. These reconstructions cannot establish a boundary, easement, fill depth beneath a structure or a safe engineering grade.
