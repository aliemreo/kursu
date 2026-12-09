"""Show how each candidate's chat template wraps a short conversation (thinking off), and whether the
prompt-with-generation-prompt is a prefix of the full conversation."""
from transformers import AutoTokenizer

MSGS = [{"role": "system", "content": "SYS"}, {"role": "user", "content": "USER"},
        {"role": "assistant", "content": "ANSWER"}]
for repo in ["unsloth/Qwen3.5-9B", "unsloth/gemma-4-12b-it", "unsloth/gemma-4-E4B-it"]:
    tok = AutoTokenizer.from_pretrained(repo)
    full = tok.apply_chat_template(MSGS, tokenize=False, enable_thinking=False)
    prompt = tok.apply_chat_template(MSGS[:2], tokenize=False, add_generation_prompt=True, enable_thinking=False)
    print(f"== {repo}\n-- full:\n{full!r}\n-- prompt:\n{prompt!r}\n-- prompt is prefix of full: {full.startswith(prompt)}")
    print("-- eos:", tok.eos_token, "| pad:", tok.pad_token, "| bos:", tok.bos_token)
