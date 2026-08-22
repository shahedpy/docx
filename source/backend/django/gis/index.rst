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
   :alt: Convert a Line into a Polygon showing LineString, Inspect endpoints, Close the ring, Build Polygon, Validate
   :align: center
   :width: 100%
   :class: topic-infographic

   A polygon exterior is a closed linear ring, so its first and last coordinates must match.

.. literalinclude:: examples/line_to_polygon.py
   :language: python
