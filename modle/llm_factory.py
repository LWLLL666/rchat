from langchain_ollama import ChatOllama

def create_llm(cfg):
    return ChatOllama(
        model=cfg.model,
        temperature=cfg.temperature,
        top_p=cfg.top_p,
        num_predict=cfg.num_predict
    )