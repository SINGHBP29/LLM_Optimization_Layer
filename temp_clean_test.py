from src.prompt_compiler.core.cleaning.service import PromptCleaningService
from src.prompt_compiler.core.cleaning.domain import CleaningPolicy

prompt = 'Hi, I am currently trying to learn Retrieval Augmented Generation and I was wondering if you could please explain to me in detail how RAG works, because I am a beginner. Also, could you please explain how the retrieval process works and give me a simple Python example? Finally, please compare RAG with fine-tuning, but don\'t make the explanation too complicated'

service = PromptCleaningService()
policy = CleaningPolicy(remove_safe_filler_prefixes=True, remove_duplicate_sentences=True)
result = service.clean(prompt, policy)

print('--- Original ---')
print(result.original)
print('--- Cleaned ---')
print(result.cleaned)