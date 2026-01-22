import os
os.path.join('src')

import time
from config import read_config
from extractor import Extractor
from transformer_silver import SilverTransformer
from transformer_gold import GoldTransformer
from loader import Loader


CONFIG_FILEPATH = 'config.yaml'


def run():
    """Execute the full pipeline."""
    t = time.time()

    config = read_config(CONFIG_FILEPATH)
    print(f'Config: \n{config}')

    extractor = Extractor(config['extractor'])
    silver_transformer = SilverTransformer(config['transformer'])
    gold_transformer = GoldTransformer(config['transformer'])
    loader = Loader(config['loader'])

    # ---------- Bronze layer ----------
    df = extractor.ingest()

    # ---------- Silver layer ----------
    df = silver_transformer.create_silver_layer(df)
    loader.write(df, os.path.join('data', 'silver', 'data.parquet'))

    # ---------- Gold layer ----------
    dim_date = gold_transformer.compute_dim_date(df)
    loader.write(dim_date, os.path.join('data', 'gold', 'dim_date.parquet'))
    
    daily_facts = gold_transformer.aggregate_daily_facts(df)
    loader.write(daily_facts, os.path.join('data', 'gold', 'daily_facts.parquet'))
    
    monthly_facts = gold_transformer.aggregate_monthly_facts(df)
    loader.write(monthly_facts, os.path.join('data', 'gold', 'monthly_facts.parquet'))
    
    tips_per_vendor = gold_transformer.compute_tips(df)
    loader.write(tips_per_vendor, os.path.join('data', 'gold', 'tips_per_vendor.parquet'))

    print(f'Pipeline finished successfully! [{time.time() - t:.2f} s]')


if __name__ == '__main__':
    run()
