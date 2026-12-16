# Research files

Scripts are working notes from the map and aerial analysis. Several expect local caches or working filenames. Run them from a separate scratch copy. The collected files do not form a one-command build of every historical edition.

## Flyaround

The interactive scene uses a 300 by 200 terrain mesh sampled at approximately four meters. Its center is the neighborhood of the county assessor reference point for 807. The point marker is approximate. Azimuth is clockwise from north. The compass turns opposite to camera heading.

The early layer uses frame K-249 as its texture. Elevation is a reconstruction from four stereo pairs (1928, 1938, 1944 and 1956), using available terrain around the study area as a reference. The modern surface is corrected using smoothed local differences. A single contributing pair gets half weight. Gaps retain modern relief. This is a visualization of the pre-grading landscape, not a measured terrain model of a single year. Historical photographs retain relief displacement and registration errors.

The modern terrain uses USGS 3DEP. The Esri images include rooftops and trees but the mesh models the land surface. The vertical scale is not exaggerated. All surfaces are clipped to the same study area.

- terrain.npz contains early and modern elevations in feet and the number of contributing stereo pairs in support. current.tif is the cropped, reprojected USGS model in meters.
- To rebuild the HTML using Python 3, NumPy and Pillow, copy the Aerials/Aligned image for 1928 to frame34.jpg and copy Imagery.jpg and Street_Map.jpg from Views beside generateflight.py. Run generateflight.py from that folder with flight.tpl, terrain.npz and an empty Waldorf output directory.
- For video, install Playwright with Chromium and FFmpeg, then run renderflight.py video after building the HTML.
- To repeat the four-pair model run rebuild.py with SciPy and OpenCV installed. Supply the numbered scans 34, 3, 8, 13, 20, 17, 2 and 6 from Sources.csv as ID.tif in this folder. The auxiliary scans can be retrieved using grab.py 3 13 17 6. Use the supplied current.tif or provide the two linked 3DEP tiles as z38.tif and z39.tif with GDAL tools available. The larger historical analysis in the atlas used additional pairs.
