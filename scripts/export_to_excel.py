import psycopg2
import pandas as pd
from datetime import datetime


def establish_connection():
    try:
        conn = psycopg2.connect(
            host='localhost',
            dbname='DATABASE_NAME',
            user='postgres',
            password='PASSWORD',
            port=5432
        )
        return conn
    except psycopg2.Error as e:
        print("Error while connecting to PostgreSQL:", e)
        return None


def convert_timezone_aware_to_unaware(data):
    converted_data = []
    for row in data:
        converted_row = list(row)
        for i, value in enumerate(row):
            if isinstance(value, datetime) and value.tzinfo is not None:
                converted_row[i] = value.replace(tzinfo=None)
        converted_data.append(tuple(converted_row))
    return converted_data


def export_table_to_excel(table_name):
    connection = establish_connection()
    if connection:
        try:
            with connection:
                with connection.cursor() as cursor:
                    cursor.execute(f"SELECT * FROM {table_name};")
                    data = cursor.fetchall()

                    if data:
                        # Convert timezone-aware datetime
                        # values to timezone-unaware
                        data = convert_timezone_aware_to_unaware(data)

                        df = pd.DataFrame(data, columns=[desc[0] for desc in cursor.description]) # noqa
                        excel_file_name = f"{table_name}.xlsx"
                        df.to_excel(excel_file_name, index=False)
                        print(f"Data exported to '{excel_file_name}' successfully.") # noqa
                    else:
                        print(f"No data found in the table '{table_name}'.")
        except psycopg2.Error as e:
            print("Error while exporting data:", e)
        finally:
            connection.close()


if __name__ == "__main__":
    print("-" * 20)
    table_name = input("Enter the table name: ")
    export_table_to_excel(table_name)
