import pandas as pd
from sqlalchemy import create_engine

# Create a connection to your PostgreSQL database
engine = create_engine('postgresql://postgres:Tpl123#@localhost:5432/dphe_cms_db') # noqa

# Execute your query and store the result in a DataFrame
df = pd.read_sql_query('SELECT * FROM public."DPHE_CMS_Project_contractor"', engine) # noqa

# Convert timezone-aware datetimes to timezone-naive
df['created_at'] = df['created_at'].dt.tz_localize(None)
df['last_updated'] = df['last_updated'].dt.tz_localize(None)
df['deleted_at'] = df['deleted_at'].dt.tz_localize(None)


# Write the DataFrame to an Excel file
df.to_excel('/home/shahed/Desktop/pyex/contractors.xlsx', index=False)
