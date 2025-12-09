# Troubleshooting Guide

psql:Downloads/dphe_pedp_db_2025_11_10_11_42.psql:2957213: error: invalid command \unrestrict
```
sed -i '' '/\\unrestrict/d' Downloads/dphe_pedp_db_2025_11_10_11_42.psql
```

if not installing requirements
```
pip install 'setuptools<60'
```
