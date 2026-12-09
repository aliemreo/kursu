"""The base model as a zero-shot yes/no judge: P(yes) from the next-token probabilities of "yes"/"no" after a
question (thinking off, one forward pass per item, logits only at the last position). Same method as
scripts/v4_judge.py and scripts/explore/llm_pair_judge.py; shared by the v5 and v6 scripts.

    judge = YesJudge()
    judge.score([(key, prompt), ...], results_dict, save_path)   # fills results_dict[key] = P(yes), resumable
    judge.use_answers(("A",), ("B",))                            # pairwise questions: P(A) instead of P(yes)
"""
import time

from common import load_model, save_json

BATCH = 6  # peak ~9.6 GB with logits_to_keep=1 (scripts/explore/llm_pair_judge.py)
# Padded tokens per batch. A fixed batch of 6 reached 11,132 MiB on long items (opponent + 300-word reply,
# scripts/explore/stance_check.py); 6 x 700 tokens is the size the 9.6 GB measurement was made with.
TOKEN_BUDGET = 4200


class YesJudge:
    def __init__(self, repo="unsloth/Qwen3.5-9B", max_seq_length=1536):
        self.model, self.tok, cls = load_model(repo, max_seq_length=max_seq_length)
        cls.for_inference(self.model)
        self.tok.padding_side = "left"
        self.use_answers(("yes", "Yes"), ("no", "No"))

    def use_answers(self, positive, negative):
        """The answer words whose next-token probabilities are compared; score() returns P(positive)."""
        first = lambda w: self.tok(w, add_special_tokens=False)["input_ids"][0]  # noqa: E731
        self.yes_ids = {first(w) for w in positive}
        self.no_ids = {first(w) for w in negative}
        assert not self.yes_ids & self.no_ids, (positive, negative)

    def batches(self, todo):
        """Consecutive batches of at most BATCH items and TOKEN_BUDGET padded tokens (todo sorted by length)."""
        texts = [self.tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False,
                                              add_generation_prompt=True, enable_thinking=False) for _, p in todo]
        lens = [len(self.tok(t, add_special_tokens=False)["input_ids"]) for t in texts]
        start = 0
        while start < len(todo):
            end = start + 1
            while end < len(todo) and end - start < BATCH and lens[end] * (end + 1 - start) <= TOKEN_BUDGET:
                end += 1
            yield todo[start:end], texts[start:end]
            start = end

    def score(self, items, results, save_path, every=20):
        """items: [(key, prompt)]; skips keys already in results; saves every `every` batches and at the end."""
        import torch
        todo = sorted([it for it in items if it[0] not in results], key=lambda it: len(it[1]))
        print(f"{len(todo)} judgements to run ({len(items) - len(todo)} cached)", flush=True)
        t0, done, mass = time.time(), 0, 0.0
        for nb, (batch, texts) in enumerate(self.batches(todo)):
            enc = self.tok(texts, add_special_tokens=False, return_tensors="pt", padding=True).to("cuda")
            with torch.no_grad():
                p = torch.softmax(self.model(**enc, logits_to_keep=1).logits[:, -1, :].float(), -1)
            for (key, _), row in zip(batch, p):
                y = sum(row[t].item() for t in self.yes_ids)
                n = sum(row[t].item() for t in self.no_ids)
                results[key] = round(y / (y + n), 4) if y + n > 0 else 0.0
                mass += y + n
            done += len(batch)
            if nb % every == 0 or done == len(todo):
                save_json(save_path, results)
                # answer mass: probability on the two answer words (low = the model wants to answer differently)
                print(f"{done}/{len(todo)} in {time.time() - t0:.0f} s, peak "
                      f"{torch.cuda.max_memory_reserved() / 2**20:.0f} MiB, answer mass {mass / done:.2f}", flush=True)
        return results
