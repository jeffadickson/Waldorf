# La Cañada Flintridge • Historical relief

## Start here

Open LCF-Historic-3D.html locally in a browser with WebGL enabled. No server is needed. Choose Overhead to compare features from above or Waldorf for a closer view of the southern ridges. Hold the aerial at 1928 and move the middle slider toward the 1953 sheet. Watch how the bends in the contour lines follow the branches of the ravines. Drag to rotate or tilt, use Pan to move the scene, and use the wheel or pinch to zoom. The north arrow turns with the camera.

The bottom slider moves between an estimated early surface and a modern surface. It has no date scale. All 14 aerial stops use whichever terrain you select. This separation lets you hold a photograph fixed while inspecting the terrain. Use the 1× setting for normal proportions. The 2× setting doubles heights for visibility.

The latest Esri capture date is unknown and 2015 is the release year. See LCF-Frames.csv for the 95 historical scan links. Gaps in the aerials outside available coverage appear dark. Mosaics can shift across seams, particularly in the mountains. The marker and city boundary provide approximate orientation.

## Models

- LCF-1928.glb and LCF-Survey.glb have the same mesh with different textures. They use local ground meters with east along +X, up along +Y and north toward −Z. Height is in meters above the working sea level reference. They are open terrain surfaces. Both passed the Khronos validator with zero errors and zero warnings.
- LCF-Tabletop.usdz contains the 1928 aerial at 1 to 10,000 scale. The longest dimension is about 84 cm. OpenUSD successfully reopened the package with 148,750 vertices and resolved the embedded image. Apple Quick Look was not tested on a device.
- The grid has 350 columns and 425 rows, covering roughly 6.9 × 8.4 km at 19.75 m ground spacing. The display mesh has 295,952 triangles. The HTML, GLB and USDZ share the same estimated early heights, with minor rounding in HTML.

## What the historical ground represents

The [USGS Pasadena 1953 sheet](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/CA/24000/CA_Pasadena_293979_1953_24000_geo.pdf) is the primary historical source. Its marginal notes list plane-table surveys in 1924, 1925, 1933 and 1934, a cultural update from 1952 photography, a 1953 field check, and 5-foot and 25-foot contour intervals. The local relief has no single observation year. The [Altadena 1928](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/CA/24000/CA_Altadena_287931_1928_24000_geo.pdf) and [Pasadena 1966](https://prd-tnm.s3.amazonaws.com/StagedProducts/Maps/HistoricalTopo/PDF/CA/24000/CA_Pasadena_293982_1966_24000_geo.pdf) layers provide visual cross-checks only.

1. GDAL reprojected the georeferenced survey sheet onto the extent of the earlier USGS 3DEP city model. A brown ink mask and a structure tensor estimated local contour direction. Nearby colored symbols, lettering and roads can contaminate the signal.
2. Of 64 manually transcribed candidates, 58 printed height references found a plausible grid location. The matching step favors positions with similar modern elevation within four grid cells of the approximate label. This favors continuity and can miss real earthwork.
3. The fit used 6,552 candidate ink fragments across the full rectangle. The algorithm favors thin, connected strokes with limited modern height spread. It treats each as approximately level. Heights are inferred from the underlying modern grid, rounded to 25 feet in selected mountain zones. The strokes are fragments, not individually traced and labeled contours.
4. A least-squares fit penalizes curvature, slope along contours, and disagreement with the label heights, stroke estimates, smoothed modern grid and available Waldorf stereo reconstruction. Around Waldorf, the latter uses overlapping photographs from 1928, 1938, 1944 and 1956. The modern grid influences every cell, including the areas with historical information.
5. Within the 2024 Census city boundary, about 28% of cells contain selected stroke fragments, 79% have a usable directional weight above 0.25, and 2.5% include stereo input. These categories overlap. A model-input layer in the viewer shows these sources.

## Limits

The result is a modern-guided interpretation of old contour geometry. It can preserve modern grading and smooth away historical cuts or ridges. It cannot independently recover historical heights or measure cut and fill. With printed heights removed from the fit, the median absolute difference at their matched cells was about 6 ft and the maximum was about 90 ft. These positions were chosen using the modern terrain, so this is a sensitivity test only. No independent survey accuracy is claimed. Neither the comparison slider nor a subtraction of the two rasters provides defensible grading volumes.

## GIS data and reproducibility

All files ending in -grid.tif are georeferenced in EPSG:3857. Historic and Modern contain elevation in meters. The projected pixel spacing is about 23.89 Web Mercator meters. Reproject to a local ground coordinate system before spatial analysis. StrokeSupport is binary. OrientationWeight is a fitting weight from 0 to 1. StereoWeight runs from 0 to 3. These are diagnostic quantities. Aerial-1928.tif and Map-1953.tif share the same extent as the grids. The latter is a lossless copy of the map raster used in the fit.

To rerun the terrain fit in the archive directory, copy Map-1953.tif to s1953.tif and run buildrelief.py with Python, NumPy, SciPy, OpenCV and Pillow. Set OPENBLAS_NUM_THREADS=1 for consistent performance. The program writes temporary unreferenced TIFFs and model.npz. Use the included -grid.tif files for GIS work. The two input rasters in Research are from the earlier LCF aerial atlas. The logic for ink extraction is in alignold.py. Control-points.csv reports zero-based label and matched positions. The 2 m and 20 m column headings denote approximate ground spacing.

Photo credits include UC Santa Barbara Library, Esri and its contributors, and USDA NAIP. City outline from the 2024 US Census place file. The offline viewer uses Three.js r128 under the MIT license. See the [project archive](https://github.com/jeffadickson/Waldorf) for the earlier site study.
