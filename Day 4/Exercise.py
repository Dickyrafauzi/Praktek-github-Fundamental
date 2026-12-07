raw_tokens = ["ai","python","data","AI", "Model","python","data","llm","ai","training"]
#task1
raw_tokens_lower = [token.lower() for token in raw_tokens]
print(raw_tokens_lower)  # Output: ['ai', 'python', 'data', 'ai', 'model', 'python', 'data', 'llm', 'ai', 'training']

#task2
removed_duplicates = set(set(raw_tokens_lower))
print(removed_duplicates)  # Output: {'ai', 'python', 'data', 'model', 'llm', 'training'}

#task3
unique_tokens = len(removed_duplicates)
print(unique_tokens)  # Output: 6