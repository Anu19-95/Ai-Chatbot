from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

# Load a small open-source model (distilGPT2)
tokenizer = AutoTokenizer.from_pretrained("distilgpt2")
model = AutoModelForCausalLM.from_pretrained("distilgpt2")

def load_persona(persona_name):
    personas = {
        "Friendly Assistant": "You are a friendly, helpful assistant.",
        "Health Expert": "You are a knowledgeable health expert.",
        "Language Tutor": "You are a patient language tutor."
    }
    return personas.get(persona_name, personas["Friendly Assistant"])

def get_bot_response(message, history, persona):
    # Build prompt with history and persona
    prompt = persona + "\n"
    for turn in history[-5:]:
        prompt += f"User: {turn['user']}\nBot: {turn['bot']}\n"
    prompt += f"User: {message}\nBot:"
    inputs = tokenizer.encode(prompt, return_tensors="pt")
    outputs = model.generate(inputs, max_length=inputs.shape[1]+50, pad_token_id=tokenizer.eos_token_id)
    reply = tokenizer.decode(outputs[0][inputs.shape[1]:], skip_special_tokens=True)
    return reply.strip() or "I'm here to help!"
