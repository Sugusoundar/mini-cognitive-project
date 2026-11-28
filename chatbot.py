!pip install transformers accelerate -q
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
model_name=""
tokenizer=AutoTokenizer.from_pretrained(model_name)
model=AutoModelForCausalLM.from_pretrained(model_name)
device="cuda" if torch.cuda is_available() else "cpu"
model.to(device)
def chat(prompt):
  inputs=tokenizer(prompt,return_tensors='pt').to(device)
  output=model.generate(
    **inputs,
    max_new_tokens=100,
    do_sample=True,
    top_k=50,
    top_p=0.95,
    temperature=0.7,
    pad_token_id=tokenizer.eos_token_id
  )
  response=tokenizer.decode(output[0],skip_special_tokens=True)
  return response.replace(prompt,"").strip()
user_question="What is Apple?"  
response=chat(user_question)
print("Bot:",response)
    
