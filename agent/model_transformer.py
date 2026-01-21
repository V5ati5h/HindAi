from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
from .base import BaseHindiModel

class TransformerHindiModel(BaseHindiModel):
    def __init__(self):
        # Qwen2.5-1.5B-Instruct is small, fast, and excellent at Hindi
        model_name = "Qwen/Qwen2.5-1.5B-Instruct"
        print(f"Loading Transformer Model: {model_name} ...")
        
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name, 
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
            device_map="auto"
        )
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def generate(self, prompt: str, max_new_tokens=200) -> str:
        messages = [
            {"role": "system", "content": "You are a helpful Hindi AI assistant."},
            {"role": "user", "content": prompt}
        ]
        text = self.tokenizer.apply_chat_template(
            messages, 
            tokenize=False, 
            add_generation_prompt=True
        )
        model_inputs = self.tokenizer([text], return_tensors="pt").to(self.device)

        generated_ids = self.model.generate(
            model_inputs.input_ids,
            max_new_tokens=max_new_tokens,
            temperature=0.7,
            top_p=0.9
        )
        
        generated_ids = [
            output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
        ]

        response = self.tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]
        return response
