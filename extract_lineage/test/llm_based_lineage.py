import os
from openai import OpenAI

# api key
#client = OpenAI()

client = OpenAI(api_key="szKvrVvTTH***************************IWYsg7yzMA"
)

# ---------- CONFIG ----------
SQL_FILE_PATH = "test.sql"

# read sql
def read_sql_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        sql_text = f.read()
    return sql_text

# extract lineage from llm
def extract_lineage_with_llm(sql_text):



    prompt = f"""
        You are an expert in SQL data lineage and ETL analysis.
            Analyze the following SQL stored procedure and return lineage details in JSON format.

            For each part of the procedure, identify:
        1. Input tables (source tables read from)
        2. Output tables (final target tables written to)
        3. Intermediate tables or temporary tables (if any)
            4. Columns involved (important columns only)

    SQL Stored Procedure:{sql_text}Return a valid JSON with keys:
    input_tables, output_tables, intermediate_tables, columns."""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.0,
    )

    lineage_json = response.choices[0].message.content.strip()
    return lineage_json


def extract_complete_lineage_with_llm(sql_text):

    prompt = f"""
        You are an expert in SQL data lineage and ETL analysis.
            Analyze the following SQL stored procedure and return lineage details in JSON format.

            For each part of the procedure, identify:
        1. Input tables (source tables read from)
        2. Output tables (final target tables written to)
        3. Intermediate tables or temporary tables (if any)
            4. Columns involved (important columns only)

    SQL Stored Procedure:{sql_text}Return a valid JSON with keys:
    input_tables, output_tables, intermediate_tables, columns.

lets create complete flow of lineage in json format 
1) CMD script calling stored procedure : test_CMD_Script 
2) Stored procedure is reading data from table and populating some columns : test.sql
3) the output of stored procedure is written in text file : BUSINESS_OUTPUT_FILE

please take some time, think and create lineage flow including test_CMD script call -> test stored procedure -> BUSINESS_OUTPUT_FILE
I have attached both the file test_CMD_Script and test.sql
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.0,
    )

    lineage_json = response.choices[0].message.content.strip()
    return lineage_json


# main class
if __name__ == "__main__":
    sql_text = read_sql_file("/Files/test/test.sql")
    lineage = extract_lineage_with_llm(sql_text)

    print("lineage generated")
    print(lineage)

    output_json_file= "/Files/test/test.json"
    # Open a file in write mode
    with open(output_json_file, "w") as f:
        f.write(lineage)