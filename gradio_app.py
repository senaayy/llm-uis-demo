# llm-uis-demo/gradio_app.py

import gradio as gr
from transformers import pipeline

# Metin üretim pipeline'ı oluştur
# DEĞİŞİKLİK BURADA: model="distilgpt2" ve max_new_tokens değerini küçülttük
gen = pipeline("text-generation", model="distilgpt2", max_new_tokens=50, device='cpu')

def chatbot(history, msg):
    if not msg:
        return history, "" 

    history = history or [] 
    
    out = gen(msg)[0]['generated_text']
    
    history.append((msg, out))
    return history, "" 

with gr.Blocks() as demo:
    gr.Markdown("# Basit Chat (Demo)") 
    chatbot_gr = gr.Chatbot() 
    msg = gr.Textbox(placeholder="Mesajınızı yazınız...") 
    
    msg.submit(chatbot, [chatbot_gr, msg], [chatbot_gr, msg])

demo.launch(server_name="0.0.0.0", server_port=7861)