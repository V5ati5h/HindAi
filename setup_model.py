import os
from huggingface_hub import hf_hub_download

def download_models():
    # 1. Directory setup
    os.makedirs("models", exist_ok=True)
    
    # 2. Download a high-quality, lightweight Hindi-capable GGUF
    # Using Qwen2.5-3B-Instruct because it has excellent multitasking and Hindi support, 
    # and 3B fits easily in 4GB RAM typical of "free local" setups.
    # Q4_K_M is a good balance of speed and quality.
    repo_id = "Qwen/Qwen2.5-3B-Instruct-GGUF"
    filename = "qwen2.5-3b-instruct-q4_k_m.gguf"
    
    print(f"Downloading {filename} from {repo_id}...")
    try:
        model_path = hf_hub_download(
            repo_id=repo_id, 
            filename=filename, 
            local_dir="models", 
            local_dir_use_symlinks=False
        )
        print(f"Successfully downloaded model to: {model_path}")
        
        # Rename to standardized name if desired, or keep original. 
        # App will look for specific path or we configure it.
        # Let's clean it up to 'hindi-model.gguf' for simplicity in app.py
        dest_path = os.path.join("models", "hindi-model.gguf")
        
        # Remove old if exists
        if os.path.exists(dest_path):
            os.remove(dest_path)
            
        os.rename(model_path, dest_path)
        print(f"Renamed to {dest_path} for easy usage.")
        
    except Exception as e:
        print(f"Error downloading model: {e}")

if __name__ == "__main__":
    download_models()
