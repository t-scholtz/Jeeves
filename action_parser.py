
# The LLMs output is passed to this function, which extracts any code actions the LLM asekd to do, and sends that to a scheduler
def parse_action(text):