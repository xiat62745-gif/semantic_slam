
class Memory:
    def __init__(self):
        self.logs = []

    def add(self, role, content):
        self.logs.append({"role": role, "content": content})

    def context(self):
        return "\n".join([f"{i['role']}: {i['content']}" for i in self.logs[-25:]])

memory = Memory()
