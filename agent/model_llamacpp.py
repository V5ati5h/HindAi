from llama_cpp import Llama
from .base import BaseHindiModel
import os

class LlamaCppHindiModel(BaseHindiModel):
    def __init__(self, model_path="models/hindi-model.gguf", n_ctx=4096):
        self.model_path = model_path
        
        if not os.path.exists(model_path):
             print(f"Warning: GGUF model not found at {model_path}")
             print("Please run 'python setup_model.py' to download the model.")
             self.llm = None
             return

        # n_ctx=4096 is good for Qwen2.5
        # n_gpu_layers=-1 attempts to use GPU if available, else CPU
        self.llm = Llama(
            model_path=model_path, 
            n_ctx=n_ctx, 
            n_gpu_layers=-1, 
            verbose=False
        )

    def generate(self, prompt: str, max_new_tokens=200) -> str:
        if not self.llm:
            return "त्रुटि: मॉडल लोड नहीं हुआ। कृपया 'python setup_model.py' चलाएं।"
        
        # Qwen/Llama chat compliant formatting is usually handled by the model or prompt template.
        # Simple Qwen prompt structure: <|im_start|>user\n{msg}<|im_end|>\n<|im_start|>assistant\n
        
        formatted_prompt = f"<|im_start|>system\nYou are a helpful Hindi AI assistant.<|im_end|>\n<|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n"
        
        output = self.llm(
            formatted_prompt,
            max_tokens=max_new_tokens,
            temperature=0.7,
            top_p=0.9,
            stop=["<|im_end|>"]
        )
        return output["choices"][0]["text"].strip()
