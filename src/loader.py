import polars as pl


class Loader:
    def __init__(self, config: dict):
        self.config = config
    
    @staticmethod
    def write(
        df: pl.DataFrame,
        path: str,
        format: str = 'parquet',
    ) -> None:
        print(f'Writing DataFrame to file {path}...')
        
        if format == 'parquet':
            df.write_parquet(path)
        elif format == 'csv':
            df.write_csv(path)
        
        print(f'Writing DataFrame to file {path} DONE')
