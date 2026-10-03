PostGIS
=======

PostGIS extends PostgreSQL with powerful spatial capabilities, enabling
you to store, query, and manipulate geospatial data. Below are some
commonly used PostGIS functions categorized by their purpose:

1. Geometry and Geography Functions
-----------------------------------

- **ST_AsText(geometry):** Converts geometry to a human-readable text
  (WKT format).
- **ST_AsGeoJSON(geometry):** Converts geometry to GeoJSON format.
- **ST_GeomFromText(WKT):** Creates a geometry from Well-Known Text
  (WKT).
- **ST_Buffer(geometry, radius):** Creates a buffer area around a
  geometry.
- **ST_Transform(geometry, SRID):** Transforms geometry to a different
  spatial reference system.

2. Spatial Relationships
------------------------

.. figure:: assets/postgis-topic-map.svg
   :alt: A polygon region contains one point and excludes another. An overlapping polygon
         illustrates intersection. PostGIS tests containment, intersection, or distance after
         confirming compatible spatial reference systems. Measurements depend on geometry/geography
         and coordinate units; outputs can be geometry, GeoJSON, WKT, or scalars.
   :align: center
   :width: 100%
   :class: topic-infographic

   Use compatible coordinates before testing or measuring geometry.

- **ST_Intersects(geomA, geomB):** Checks if two geometries intersect.
- **ST_Contains(geomA, geomB):** Checks if one geometry contains
  another.
- **ST_Within(geomA, geomB):** Checks if one geometry is within another.
- **ST_Distance(geomA, geomB):** Calculates the distance between two
  geometries.

3. Measurement Functions
------------------------

- **ST_Length(geometry):** Calculates the length of a geometry (e.g., a
  line).
- **ST_Area(geometry):** Calculates the area of a polygon.
- **ST_Perimeter(geometry):** Calculates the perimeter of a polygon.
- **ST_HausdorffDistance(geomA, geomB):** Measures similarity between
  two geometries.

4. Raster Functions
-------------------

- **ST_Value(raster, x, y):** Retrieves the value of a raster at a
  specific point.
- **ST_Clip(raster, geom):** Clips a raster using a geometry.
- **ST_Union(rasterA, rasterB):** Merges two rasters into one.

5. Aggregation Functions
------------------------

- **ST_Union(geometry):** Combines multiple geometries into one.
- **ST_Collect(geometry):** Aggregates geometries into a collection.

6. Utility Functions
--------------------

- **ST_SRID(geometry):** Returns the Spatial Reference Identifier (SRID)
  of a geometry.
- **ST_IsValid(geometry):** Checks if a geometry is valid.
- **ST_Centroid(geometry):** Returns the centroid of a geometry.

These functions make PostGIS a versatile tool for geospatial data
analysis and management. If you’re new to PostGIS, experimenting with
these functions in a test database can help you understand their
capabilities better!
