import time
import polars as pl


class GoldTransformer:
    def __init__(self, config: dict):
        self.config = config
    
    def compute_dim_date(self, df: pl.DataFrame) -> pl.DataFrame:
        print(f' . compute_dim_date...')
        t = time.time()
        
        dim_date = (
            df
            .select(
                date=pl.col('tpep_pickup_datetime').dt.date()
            )
            .unique()
            .with_columns(
                year=pl.col('date').dt.year(),
                month=pl.col('date').dt.month(),
                day=pl.col('date').dt.day(),
                dow=pl.col('date').dt.weekday(),
                quarter=pl.col('date').dt.quarter(),
            )
            .sort('date')
        )

        print(f' . compute_dim_date... DONE [{time.time() - t:.2f} s]')
        return dim_date

    def aggregate_daily_facts(self, df: pl.DataFrame) -> pl.DataFrame:
        print(f' . aggregate_daily_facts...')
        t = time.time()

        daily_values = (
            df
            .with_columns(
                date=pl.col('tpep_pickup_datetime').dt.date(),
                trip_duration=(pl.col('tpep_dropoff_datetime') - pl.col('tpep_pickup_datetime')).dt.total_seconds(),
            )
            .group_by('date')
            .agg(
                trip_count=pl.len(),
                avg_distance=pl.mean('trip_distance'),
                total_distance=pl.sum('trip_distance'),
                avg_duration=pl.mean('trip_duration'),
                total_duration=pl.sum('trip_duration'),
            )
            .sort('date')
        )

        print(f' . aggregate_daily_facts... DONE [{time.time() - t:.2f} s]')
        return daily_values
    
    def aggregate_monthly_facts(self, df: pl.DataFrame) -> pl.DataFrame:
        print(f' . aggregate_monthly_facts...')
        t = time.time()

        monthly_values = (
            df
            .with_columns(
                month=pl.col('tpep_pickup_datetime').dt.month(),
                trip_duration=(pl.col('tpep_dropoff_datetime') - pl.col('tpep_pickup_datetime')).dt.total_seconds(),
            )
            .group_by('month')
            .agg(
                trip_count=pl.len(),
                avg_distance=pl.mean('trip_distance'),
                total_distance=pl.sum('trip_distance'),
                avg_duration=pl.mean('trip_duration'),
                total_duration=pl.sum('trip_duration'),
            )
            .sort('month')
        )

        print(f' . aggregate_monthly_facts... DONE [{time.time() - t:.2f} s]')
        return monthly_values
    
    def compute_tips(self, df: pl.DataFrame) -> pl.DataFrame:
        print(f' . compute_tips...')
        t = time.time()

        tips_per_vendor = (
            df
            .group_by('VendorID')
            .agg(
                trip_count=pl.len(),
                avg_tip=pl.mean('tip_amount'),
                total_tip=pl.sum('tip_amount'),
            )
            .sort('VendorID')
        )

        print(f' . compute_tips... DONE [{time.time() - t:.2f} s]')
        return tips_per_vendor
