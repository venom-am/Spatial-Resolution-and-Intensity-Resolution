This repository demonstrates a simple pipeline for converting images to numeric matrices and reconstructing them back to images. It contains four small scripts that together illustrate how spatial resolution and intensity resolution can be represented, encoded, decoded, and finally reassembled into a visual image.

## Quick start

```bash
# create and activate virtual environment (Linux/macOS)
python3 -m venv venv
source venv/bin/activate

# (Windows PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# install dependencies
pip install -r requirements.txt
```

## Run pipeline
### Using script (recommended)
script folder contains run.sh script to ease your work

```bash
# run full pipeline (interactive encoder step will prompt for choices)
bash scripts/run.sh all

# run only the converter
bash scripts/run.sh convert

# run encoder only
bash scripts/run.sh encoder
```

### Manual execution
You can also run each script manually in sequence as follows:

```bash
# run pipeline
python3 convert_image.py
python3 encoder.py
python3 decoder.py
python3 matrix_to_image.py
```
