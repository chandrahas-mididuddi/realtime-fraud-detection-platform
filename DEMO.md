# Live demo

**https://chandrahas-mididuddi.github.io/realtime-fraud-detection-platform/** — interactive browser demo (synthetic data), deployed free on GitHub Pages from `docs/index.html`.

# Live demo

![Architecture](docs/architecture.svg)

## Run locally (2 minutes)
```bash
pip install -r requirements.txt
python example.py  # or python demo.py where present
```

## Streamlit UI
```bash
pip install streamlit
streamlit run demo_app.py
```

## Docker
```bash
docker build -t realtime-fraud-detection-platform . && docker run --rm -p 8000:8000 realtime-fraud-detection-platform
```
Deploy the Streamlit app free on Streamlit Community Cloud / Hugging Face Spaces pointing at `demo_app.py` for a public live link, then add that URL at the top of README.
