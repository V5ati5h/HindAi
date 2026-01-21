from transformers import AutoTokenizer, AutoModel
import torch

class Embeddings:
    def __init__(self):
        model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModel.from_pretrained(model_name)
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model.to(self.device)

    def embed(self, text):
        # encryption/padding might be needed for batch, but specific single text is fine
        tokens = self.tokenizer(text, return_tensors="pt", truncation=True, padding=True).to(self.device)
        with torch.no_grad():
            outputs = self.model(**tokens)
            # Use pooler_output if available, else mean pooling
            if hasattr(outputs, 'pooler_output') and outputs.pooler_output is not None:
                out = outputs.pooler_output
            else:
                out = outputs.last_hidden_state.mean(dim=1)
                
        return out.cpu().numpy()[0]
