class Prompt:
        def __init__(self, role, task):
                self.role = role
                self.task = task
        def render(self):
                return f"You are a {self.role}. {self.task}"

role = "Software Developer"
task = "Explain Hallucination"
p = Prompt(role, task)
print(p.render())