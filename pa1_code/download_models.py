from huggingface_hub import snapshot_download

import time
from requests.exceptions import HTTPError
from huggingface_hub.utils import HfHubHTTPError
import os

import os
import certifi

# Force HTTPS certificate path
os.environ["SSL_CERT_FILE"] = certifi.where()


# Basispfad zum Speichern der Modelle
HF_MODELS_DIR = "./hf_models"

# Liste der Modelle, die du installieren willst
model_names = [
    #"sentence-transformers/all-MiniLM-L6-v2", 
    #"Qwen/Qwen3-Embedding-0.6B",
    #"Qwen/Qwen3-Embedding-4B", 
    #"Qwen/Qwen3-Embedding-8B", 
    #"intfloat/multilingual-e5-large", 
    #"BAAI/bge-large-en",
    #"intfloat/e5-mistral-7b-instruct",
    #"jinaai/jina-embeddings-v3",
    #"sentence-transformers/all-mpnet-base-v2",
    #"BAAI/bge-m3-retromae",
    #"thenlper/gte-large",
    #"bigscience/sgpt-bloom-7b1-msmarco",
    #"sentence-transformers/all-MiniLM-L12-v2",
    #"sentence-transformers/sentence-t5-base",
    #"thenlper/gte-base",
    #"intfloat/e5-large-v2",
    "thenlper/gte-small",
    #"Alibaba-NLP/gte-Qwen2-1.5B-instruct",
    #"intfloat/e5-large-v2",
    

    #"Qwen/Qwen3-0.6B",
    #"Qwen/Qwen3-4B",
   #"Qwen/Qwen3-14B",
   #"microsoft/phi-4",
   #"Qwen/Qwen3-30B-A3B",
   #"meta-llama/Llama-3.1-8B-Instruct"
]

# Retry-Logik: max. 5 Versuche mit exponentiellem Backoff
def download_with_retry(model, local_dir, retries=50,base_delay=3):
    for attempt in range(retries):
        try:
            snapshot_download(
                repo_id=model,
                local_dir=local_dir,
                local_dir_use_symlinks=False,
                max_workers=4,
                token=None,
                resume_download=True
            )
            print(f"✅ Erfolgreich geladen: {model}")
            time.sleep(60)
            return
        
        except (HTTPError, HfHubHTTPError, OSError) as e:
            wait_time = base_delay * (2 ** attempt)
            print(f"⚠️ Fehler beim Laden von {model} (Versuch {attempt + 1}/{retries}): {e}")
            if attempt < retries - 1:
                print(f"⏳ Warte {wait_time} Sekunden vor erneutem Versuch ...")
                time.sleep(wait_time)
            else:
                print(f"❌ Abbruch: Modell {model} konnte nach {retries} Versuchen nicht geladen werden.")

# Lade alle Modelle, wenn nicht vorhanden
for model in model_names:
    model_id = model.split("/")[-1]
    local_dir = os.path.join(HF_MODELS_DIR, model_id)

    if os.path.exists(local_dir) and os.listdir(local_dir):
        print(f"✅ Modell {model} bereits vorhanden in {local_dir}. Überspringe Download.")
        continue

    print(f"📥 Lade {model} nach {local_dir} ...")
    download_with_retry(model, local_dir)
