GIS
===

Django GIS notes and geospatial helper snippets.

Common GIS File Formats
-----------------------

Choose a geospatial format based on how the data will be exchanged, queried,
and rendered.

.. list-table::
   :header-rows: 1

   * - Format
     - Typical Use
   * - Shapefile (``.shp``, ``.shx``, ``.dbf``)
     - Legacy vector data exchange with geometry and attributes split across
       multiple files.
   * - GeoJSON (``.geojson``)
     - Web-friendly vector features encoded as JSON.
   * - KML/KMZ (``.kml``, ``.kmz``)
     - Google Earth and map-overlay exchange.
   * - GeoPackage (``.gpkg``)
     - Modern single-file SQLite-based container for vector and raster data.
   * - CSV (``.csv``)
     - Tabular data that may include latitude and longitude columns.
   * - GPX (``.gpx``)
     - GPS tracks, routes, and waypoints.
   * - GeoTIFF (``.tif``, ``.tiff``)
     - Georeferenced raster imagery.
   * - File Geodatabase (``.gdb``)
     - Esri geodatabase folder format for spatial datasets.
   * - SpatiaLite (``.sqlite``)
     - SQLite database with spatial extensions.
   * - PostGIS (PostgreSQL database)
     - Spatial data stored and queried inside PostgreSQL.
   * - WKT/WKB (``.wkt``, ``.wkb``)
     - Text or binary geometry representations often used in databases and
       APIs.
   * - NetCDF (``.nc``)
     - Multidimensional scientific and climate data.

Line To Polygon Helper
----------------------

Use this helper when the vertices already describe a polygon boundary. It
closes the ring, preserves the SRID, and rejects invalid or zero-area results.
For exactly two points, it creates a rectangle with the requested width.

Width is in coordinate units: degrees for EPSG:4326, not metres. For a corridor
around an arbitrary route, transform to a suitable projected CRS and use a
buffer instead. Closing a route does not necessarily define a useful boundary.

.. figure:: assets/gis-topic-map.svg
   :alt: An open LineString follows four vertices. Appending the first coordinate closes the ring. A
         Polygon fills that closed boundary. The example requires enough distinct points and a
         non-self-intersecting ring; preserve its spatial reference and validate the geometry.
   :align: center
   :width: 100%
   :class: topic-infographic

   Closing a boundary is necessary, but geometry validity still needs checking.

.. literalinclude:: examples/line_to_polygon.py
   :language: python

Verification
------------

With Django and GEOS installed, import the helper from its application module:

.. code-block:: python

   from django.contrib.gis.geos import LineString
   from myapp.geometry import line_to_polygon

   boundary = LineString((0, 0), (2, 0), (2, 2), (0, 2), srid=3857)
   polygon = line_to_polygon(boundary)
   assert polygon.valid and polygon.area == 4 and polygon.srid == 3857
   assert line_to_polygon(LineString((0, 0), (1, 1), (2, 2))) is None
   assert line_to_polygon(LineString((0, 0), (2, 2), (0, 2), (2, 0))) is None

See the `GeoDjango GEOS API <https://docs.djangoproject.com/en/5.2/ref/contrib/gis/geos/>`__
for validity, buffer, and coordinate transformation operations.
