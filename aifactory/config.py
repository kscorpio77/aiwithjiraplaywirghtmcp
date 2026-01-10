class ModelConfig:
    def __init__(self, model, timeout=120, max_retries=1):
        self.model = model
        self.timeout = timeout
        self.max_retries = max_retries