from dataclasses import dataclass

@dataclass
class ModelConfig:
    model: str
    temperature: float = 0.5
    top_p: float = 0.9
    num_predict: int = 2048