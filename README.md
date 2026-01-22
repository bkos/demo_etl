# Demo ETL project

This is a simple example for ETL (Extract, Transform, Load) data pipeline based on a kaggle dataset https://www.kaggle.com/datasets/diishasiing/revenue-for-cab-drivers. It is NYC Taxi Fare Dataset. It contains one file: data.csv (593.61 MB).

## Usage

Navigate to the repo and do the following steps.

### Create Python environment

It uses UV, the lock file is present.

```bash
uv sync
```

### Activate Python environment

Mac/Linux:

```bash
. .venv/bin/activate
```

Windows:

```bash
.venv/Scripts/activate
```

### Dataset

Dataset is too large to upload to the repo, but it should be automatically downloaded in the pipeline if not present. Otherwise it should be downloaded manually and placed in `data/bronze/data.csv`.

### Run pipeline

```bash
python src/pipeline.py
```
