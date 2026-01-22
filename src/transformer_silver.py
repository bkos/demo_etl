import time
import polars as pl


class SilverTransformer:
    def __init__(self, config: dict):
        self.config = config
        self.errors = None
    
    @staticmethod
    def select_columns(df: pl.DataFrame) -> pl.DataFrame:
        print(f' . select_columns...')
        t = time.time()

        # For simplicity, only a subset of columns will be used for this test case
        df = df.select(
            'VendorID',
            'tpep_pickup_datetime',
            'tpep_dropoff_datetime',
            'passenger_count',
            'trip_distance',
            'payment_type',
            'tip_amount',
        )

        print(f' . select_columns... DONE [{time.time() - t:.2f} s]')
        return df
    
    @staticmethod
    def handle_schema(df: pl.DataFrame) -> pl.DataFrame:
        print(f' . handle_schema...')
        t = time.time()

        # DataFrame schema - use appropriate data types to minimize storage and improve efficiency
        schema = {
            'VendorID': pl.Int16,
            # 'tpep_pickup_datetime': pl.Datetime('ms'),
            # 'tpep_dropoff_datetime': pl.Datetime('ms'),
            'passenger_count': pl.Int16,
            'trip_distance': pl.Float32,
            'payment_type': pl.Int16,
            'tip_amount': pl.Float32,
        }

        # Timestamp format
        dt_format = '%Y-%m-%d %H:%M:%S'
        
        df = (
            df
            # Cast all except timestamp columns, they need to be done in a different way
            .cast(schema)
            # Handle timestamps
            .with_columns(
                tpep_pickup_datetime=pl.col('tpep_pickup_datetime').str.strptime(pl.Datetime('ms'), format=dt_format),
                tpep_dropoff_datetime=pl.col('tpep_dropoff_datetime').str.strptime(pl.Datetime('ms'), format=dt_format),
            )
        )

        print(f' . handle_schema... DONE [{time.time() - t:.2f} s]')
        return df
    
    @staticmethod
    def remove_duplicates(df: pl.DataFrame) -> pl.DataFrame:
        print(f' . remove_duplicates...')
        t = time.time()

        # Remove duplicated rows in the DataFrame
        # We can also log duplicates in the errors DataFrame
        print(f'No. of rows: {df.shape[0]:,}')
        print(f'No. of duplicate rows: {int(df.filter(df.is_duplicated()).shape[0] / 2):,}')
        df = df.unique()
        print(f'No. of rows after deduplication: {df.shape[0]:,}')

        print(f' . remove_duplicates... DONE [{time.time() - t:.2f} s]')
        return df
    
    @staticmethod
    def remove_nulls(df: pl.DataFrame) -> pl.DataFrame:
        print(f' . remove_nulls...')
        t = time.time()

        # Drop rows with nulls when nulls are not acceptable, e.g. VendorID just for the exercise
        print(f'No. of rows: {df.shape[0]:,}')
        print(f'No. of rows with null VendorID: {df.filter(pl.col('VendorID').is_null()).shape[0]:,}')
        df = df.drop_nulls('VendorID')
        print(f'No. of rows after removing nulls: {df.shape[0]:,}')

        print(f' . remove_nulls... DONE [{time.time() - t:.2f} s]')
        return df
    
    @staticmethod
    def do_checks(df: pl.DataFrame) -> pl.DataFrame:
        print(f' . do_checks...')
        t = time.time()

        df = (
            df
            .filter(
                pl.col('passenger_count') > 0,
            )
        )

        print(f' . do_checks... DONE [{time.time() - t:.2f} s]')
        return df

    def create_silver_layer(self, df: pl.DataFrame) -> pl.DataFrame:
        df = self.select_columns(df)
        df = self.handle_schema(df)
        df = self.remove_duplicates(df)
        df = self.remove_nulls(df)
        df = self.do_checks(df)
        return df
    