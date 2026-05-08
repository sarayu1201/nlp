BLOOM_LEVELS = {
    "remembering": "Recall facts and basic concepts",
    "understanding": "Explain ideas or concepts",
    "applying": "Use information in new situations",
    "analyzing": "Draw connections among ideas",
    "evaluating": "Justify a stand or decision",
    "creating": "Produce new or original work"
}

def get_bloom_instruction(level: str) -> str:
    level = level.lower()
    description = BLOOM_LEVELS.get(level, "Generate an appropriate level question.")
    return f"Bloom's Taxonomy Level: {level.capitalize()} ({description})."