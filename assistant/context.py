class ContextManager:
    def __init__(self):
        self.last_topic = None
        self.memory = []
    def update(self, topic):
        self.last_topic = topic
        self.memory.append(topic)
    def get_last_topic(self):
        return self.last_topic
    def clear(self):
        self.last_topic = None
        self.memory = []
context_manager = ContextManager() 