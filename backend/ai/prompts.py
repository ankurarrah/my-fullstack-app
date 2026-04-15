from typing import List

def get_prompts() -> List[str]:
    return [
        "What is your name?",
        "How can I assist you today?",
        "Tell me about your favorite hobby.",
        "What is your goal for today?",
        "How do you feel about learning new things?"
    ]

def get_prompt_by_index(index: int) -> str:
    prompts = get_prompts()
    if 0 <= index < len(prompts):
        return prompts[index]
    return "Prompt not found."