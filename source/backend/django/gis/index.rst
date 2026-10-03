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
