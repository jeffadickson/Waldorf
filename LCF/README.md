# La Cañada Flintridge • City and freeway archive

Save the raw HTML before opening it. The imagery is embedded. The three-dimensional viewers require WebGL.

## Follow the 210

[Freeway comparison](Freeway.html) · [Scan sources and registration](Freeway-frames.csv) · [Full-resolution grading crop](1971-grading.jpg)

![Three views of the western grading site](210-sequence.jpg)

The same intersection is visible in all three images. In 1968 a residential street crosses the future alignment. By March 1971 there is a broad construction strip. The 1976 image shows the finished carriageways with a crossing over them. Choose **Compare with 1968** and slide the divider across the 1971 or 1976 photograph. Switch to **Full corridor** and step from 1968 to 1975 to see the interchange and route through town.

| Catalog date | Evidence | Coverage |
|---|---|---|
| March 2, 1968 | [TG-2400, 1-78](https://mil.library.ucsb.edu/ap_images/tg-2400/tg-2400_1-78.tif) | Before the tunnel work. Some neighborhood changes had already begun. |
| March 2, 1971 | [TG-2755, 29-53](https://mil.library.ucsb.edu/ap_images/tg-2755/tg-2755_29-53.tif) | Western grading site near Montrose and La Crescenta. The scan ends west of the central tunnel. |
| May 6, 1975 | [AMI-LA-75, 7525](https://mil.library.ucsb.edu/ap_images/ami-la-75/ami-la-75_7525.tif) | Central corridor and interchange after opening. |
| February 2, 1976 | [TG-7600, 14-6](https://mil.library.ucsb.edu/ap_images/tg-7600/tg-7600_14-6.tif) | Follow-up at the western grading site. |

The [Lanterman House exhibition](https://www.lantermanhouse.org/freeway-exhibit) places the start of tunnel construction in summer 1969 and the local opening on November 30, 1972. Its Valley Sun images include excavation, bridge work and the opening celebration. Those images are linked from the viewer and remain at the archive. The UCSB aerials are separate sources. Catalog dates can apply to a flight as a whole.

The freeway viewer also adds 1981, 1989, 1994 and 2002 imagery to the existing timeline. Black is missing coverage. The three detailed western frames use a 1,025 × 1,000 crop covering x = 0–205 and y = 790–990 on the 1,680 × 2,040 mosaic. The 1968 and 1976 source scans were separately matched to the 1971 frame using local features. The fit retained 154 and 19 matches respectively. Inlier counts describe match support and do not establish positional accuracy. The remaining dates use lower resolution crops. Perspective and mosaic distortion can shift roads between frames.

## How recent are the contours?

[Updated viewer](LCF-Explore.html) · [Modern GLB](LCF-Modern.glb) · [Contour image](Modern-contours.jpg) · [GIS contours](Recent-100ft.gpkg) · [USGS tile metadata](Lidar-sources.json)

The historical sheet dates and terrain dates are different. The 1953 Pasadena sheet draws on 1924–34 surveys. The 1928 partial sheet and 1966 map provide additional visual references. The updated viewer uses the original early model and a newer modern endpoint. Select **Modern contours** to load that endpoint. The lines stay fixed to the modern elevation values even if you then move the surface slider. The contours are computed from a raster, not a field survey of individual lines.

The two USGS Los Angeles B23 tiles were published August 11, 2025. A post-fire C25 tile published September 16, 2025 takes precedence where valid. The C25 tile covers about 18% of the area inside the 2024 Census city outline. B23 covers the rest. Publication dates do not imply a uniform 2025 capture date.

| File | Interpretation |
|---|---|
| [Recent-4m.tif](Recent-4m.tif) | USGS 1 m bare-earth products averaged to roughly 4 m ground spacing. Elevations in meters, horizontal CRS EPSG:3857. |
| [Recent-source.tif](Recent-source.tif) | Cell sources. 1 is B23 west, 2 is C25, 3 is B23 east. 0 marks fallback to the earlier modern grid on the northern fringe outside the city. |
| [Recent-20m.tif](Recent-20m.tif) | Five-by-five averages for the updated interactive and modern GLB meshes. |
| [Recent-100ft.gpkg](Recent-100ft.gpkg) | Contours at 30.48 m intervals. The meters field stores elevation in meters. Brown index lines on the rendered texture are spaced 500 ft apart. |

The newer terrain does not supply missing historical surfaces. Modern data already guided the early estimate, so subtraction cannot independently measure freeway excavation or fill. See the [original model guide](LCF-Guide.md) and [aerial and bridle notes](Read-me.md).

## Original files and reproducibility

Run `python3 restore.py --lcf` in the repository root. The originals from both ZIP packages are stored unpacked here, with shared files included once. Large originals use the existing numbered-parts scheme.

| Restored filename | Contents |
|---|---|
| LCF-Historic-3D.html | Original high-resolution city viewer with the earlier modern endpoint |
| Map-1953.tif | Georeferenced source map for the historical fit |
| LCF-Flight.mp4 | City flight, 24 seconds |
| LCF-Time-Lapse.mp4 | Citywide aerial progression |
| Waldorf-Transition.mp4 | Fixed comparison, orbit and aerial sequence near Waldorf |

For the updated grid, download the three tiles in [Lidar-sources.json](Lidar-sources.json) in order as dem0.tif, dem1.tif and dem2.tif. Run lidar.py inside this directory. Run the historical fit as described in the model guide to create model.npz, then modern.py to build the updated viewer and modern GLB. Use a scratch copy for rebuilding. Python requires NumPy, Pillow, SciPy and OpenCV, plus GDAL command-line tools. The optional packing scripts are working files. Regenerating the original full HTML from scratch also needs Three.js r128 and the 1928, 1953 and 1966 map rasters warped to the study extent. The restored HTML works without them. The tabletop exporter requires OpenUSD.

Original imagery and map rights remain with their respective holders.
