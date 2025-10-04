import duckdb
import pandas as pd

class SQLTool:
    def __init__(self, df: pd.DataFrame):
        self.con = duckdb.connect()
        self.con.register("t", df)
    def run(self, query: str):
        return self.con.execute(query).fetch_df()
