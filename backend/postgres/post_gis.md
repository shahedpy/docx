# PostGIS

PostGIS extends PostgreSQL with powerful spatial capabilities, enabling you to store, query, and manipulate geospatial data. Below are some commonly used PostGIS functions categorized by their purpose:

## 1. Geometry and Geography Functions

- **ST_AsText(geometry):** Converts geometry to a human-readable text (WKT format).
- **ST_AsGeoJSON(geometry):** Converts geometry to GeoJSON format.
- **ST_GeomFromText(WKT):** Creates a geometry from Well-Known Text (WKT).
- **ST_Buffer(geometry, radius):** Creates a buffer area around a geometry.
- **ST_Transform(geometry, SRID):** Transforms geometry to a different spatial reference system.

## 2. Spatial Relationships

- **ST_Intersects(geomA, geomB):** Checks if two geometries intersect.
- **ST_Contains(geomA, geomB):** Checks if one geometry contains another.
- **ST_Within(geomA, geomB):** Checks if one geometry is within another.
- **ST_Distance(geomA, geomB):** Calculates the distance between two geometries.

## 3. Measurement Functions

- **ST_Length(geometry):** Calculates the length of a geometry (e.g., a line).
- **ST_Area(geometry):** Calculates the area of a polygon.
- **ST_Perimeter(geometry):** Calculates the perimeter of a polygon.
- **ST_HausdorffDistance(geomA, geomB):** Measures similarity between two geometries.

## 4. Raster Functions

- ST_Value(raster, x, y): Retrieves the value of a raster at a specific point.
- ST_Clip(raster, geom): Clips a raster using a geometry.
- ST_Union(rasterA, rasterB): Merges two rasters into one.

## 5. Aggregation Functions

- **ST_Union(geometry):** Combines multiple geometries into one.
- **ST_Collect(geometry):** Aggregates geometries into a collection.

## 6. Utility Functions

- **ST_SRID(geometry):** Returns the Spatial Reference Identifier (SRID) of a geometry.
- **ST_IsValid(geometry):** Checks if a geometry is valid.
- **ST_Centroid(geometry):** Returns the centroid of a geometry.

These functions make PostGIS a versatile tool for geospatial data analysis and management. If you're new to PostGIS, experimenting with these functions in a test database can help you understand their capabilities better!

------------------------

- `ST_GeomFromGeoJSON(geojson)`: Creates a geometry from GeoJSON.
- `ST_MakePoint(x, y)`: Creates a point geometry from X and Y coordinates.
- `ST_MakeLine(geometry1, geometry2)`: Creates a line geometry from two geometries.
- `ST_MakePolygon(geometry)`: Creates a polygon geometry from a line geometry.
- `ST_Transform(geometry, srid)`: Transforms a geometry to a different spatial reference system.
- `ST_SetSRID(geometry, srid)`: Sets the spatial reference identifier (SRID) for a geometry.
- `ST_SRID(geometry)`: Returns the SRID of a geometry.
- `ST_IsValid(geometry)`: Checks if a geometry is valid.
- `ST_IsEmpty(geometry)`: Checks if a geometry is empty.
- `ST_Dimension(geometry)`: Returns the topological dimension of a geometry.
- `ST_NPoints(geometry)`: Returns the number of points in a geometry.
- `ST_NumGeometries(geometry)`: Returns the number of geometries in a geometry collection.
- `ST_GeometryType(geometry)`: Returns the type of a geometry (e.g., POINT, LINESTRING, POLYGON).
- `ST_Envelope(geometry)`: Returns the minimum bounding rectangle of a geometry.
- `ST_Centroid(geometry)`: Returns the centroid of a geometry.
- `ST_Area(geometry)`: Returns the area of a polygon geometry.
- `ST_Length(geometry)`: Returns the length of a line geometry.
- `ST_Distance(geometry1, geometry2)`: Returns the minimum distance between two geometries.
- `ST_Intersects(geometry1, geometry2)`: Returns true if two geometries intersect.
- `ST_Contains(geometry1, geometry2)`: Returns true if geometry1 contains geometry2.
- `ST_Within(geometry1, geometry2)`: Returns true if geometry1 is within geometry2.
- `ST_Touches(geometry1, geometry2)`: Returns true if two geometries touch at their boundaries.
- `ST_Overlaps(geometry1, geometry2)`: Returns true if two geometries overlap.
- `ST_Crosses(geometry1, geometry2)`: Returns true if two geometries cross each other.
- `ST_Union(geometry1, geometry2)`: Returns the union of two geometries.
- `ST_Intersection(geometry1, geometry2)`: Returns the intersection of two geometries.
- `ST_Difference(geometry1, geometry2)`: Returns the difference between two geometries.
- `ST_SymDifference(geometry1, geometry2)`: Returns the symmetric difference between two geometries.
- `ST_Buffer(geometry, distance)`: Returns a geometry that represents all points within a given distance from the input geometry.
- `ST_Simplify(geometry, tolerance)`: Simplifies a geometry using the Douglas-Peucker algorithm.
- `ST_ConvexHull(geometry)`: Returns the convex hull of a geometry.
- `ST_LineMerge(geometry)`: Merges a collection of line geometries into a single line geometry.
- `ST_Dump(geometry)`: Returns a set of geometries from a geometry collection.
- `ST_Collect(geometry1, geometry2)`: Returns a geometry collection from two geometries.
- `ST_MakeValid(geometry)`: Attempts to create a valid geometry from an invalid one.
- `ST_Snap(geometry1, geometry2, tolerance)`: Snaps the vertices of geometry1 to geometry2 within a given tolerance.
- `ST_ClusterKMeans(geometrys, k)`: Clusters geometries into k clusters using the K-Means algorithm.
- `ST_ClusterDBSCAN(geometrys, eps, minpoints)`: Clusters geometries using the DBSCAN algorithm.
- `ST_ClusterWithin(geometrys, distance)`: Clusters geometries that are within a specified distance of each other.
- `ST_ClusterIntersecting(geometrys)`: Clusters geometries that intersect each other.
- `ST_ClusterByDistance(geometrys, distance)`: Clusters geometries based on a specified distance threshold.
