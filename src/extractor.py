import os
import time
import polars as pl


class Extractor:
    def __init__(self, config: dict):
        self.dataset = config['dataset']
        self.overwrite = config['overwrite']
    
    def ingest(self) -> pl.DataFrame:
        """Download data if not already present, and store in the bronze layer."""
        print(f'ingesting...')
        t = time.time()

        raw_data_filepath = os.path.join('data', 'bronze', 'data.csv')

        if not (os.path.exists(raw_data_filepath) and not self.overwrite):
            print(f'Dataset is not downloaded, downloading...')

            import kagglehub

            # Download latest version
            print(f'Downloading kaggle dataset from {self.dataset}...')
            path = kagglehub.dataset_download(self.dataset)
            print('Path to dataset files:', path)

            # Move downloaded data to the bronze layer
            print(f'Writing raw dataset to the bronze layer: {raw_data_filepath}')
            filepath = os.path.join(path, 'data.csv')
            os.popen(f'mv {filepath} {raw_data_filepath}')
        else:
            print(f'Dataset is already downloaded.')
        
        df = pl.read_csv(raw_data_filepath)
        print(f'DataFrame shape: {df.shape[0]:,} rows; {df.shape[1]:,} columns')
        print(f'DataFrame size: {df.estimated_size('gb'):.3f} GB')

        print(f'ingesting... DONE [{time.time() - t:.2f} s]')
        return df
