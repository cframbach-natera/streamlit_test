# Patient Count Demo (Streamlit)

A tiny Streamlit app to **validate the handshake** by loading a CSV and showing a single number: the total unique patient count.

## Expected Input

CSV with exactly one required column:

```
casebundling_id
```

The sample data in this repo matches that schema.

## Run Locally

```bash
git clone https://github.com/<your-org>/streamlit-patient-count-demo.git
cd streamlit-patient-count-demo

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy (optional)

- Use Streamlit Community Cloud (free): connect the public GitHub repo and deploy.

## Notes

- The **Upload** tab lets you upload a CSV or use the bundled sample.
- The **Patient Count** tab shows the unique count of `casebundling_id` (ignoring nulls) and surfaces duplicate IDs if any.
