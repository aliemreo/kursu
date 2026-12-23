"""A controllable OpenAI-compatible server for the black box tests: a valid judge and opponent,
or a chosen fault. POST /mode {"mode": "..."} switches it."""

import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

STATE = {"mode": "ok", "calls": 0}


def judge(data):
    mode = STATE["mode"]
    if "metric_rules" in data:  # stage 2
        metrics = {}
        for name, rule in data["metric_rules"].items():
            low, high = rule["allowed_change"]
            size = rule["typical_change"]
            change = min(high, size) if high > 0 else max(low, -size) if low < 0 else 0
            metrics[name] = {"reason": "Politikanın etkisi.", "change": change}
        if mode == "stage2_over":
            metrics[next(iter(metrics))]["change"] = 99
        return {"policy": "Test politikası.", "metrics": metrics}
    winner = data.get("winner", "for")  # "winner" is given only for a rewritten verdict
    effects = data["metric_effects"][winner]
    categories = {}
    for name, options in data["category_options"].items():
        sign = {"main_benefit": "+", "main_cost": "-"}.get(name)
        allowed = effects[sign] if sign and effects[sign] else options
        categories[name] = {"choice": allowed[0], "explanation": None}
    if mode == "other":
        categories["most_affected"] = {"choice": "other", "explanation": "Listede olmayan sonuç."}
    turn = data["debate"][0]
    good = dict.fromkeys(("reasoning", "support", "rebuttal", "clarity"), 8)
    weak = dict.fromkeys(("reasoning", "support", "rebuttal", "clarity"), 5)
    answer = {
        "assessment": "Test.",
        "scores": {"for": good, "against": weak},
        "winner": winner,
        "narrative": "Lehte taraf daha tutarlı konuştu.",
        "categories": categories,
        "evidence": [{"turn": turn["turn"], "quote": turn["text"][:40]}],
    }
    if mode == "stage1_invalid":
        answer["evidence"] = [{"turn": "T99", "quote": "Dökümde olmayan bir söz."}]
    return answer


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def answer(self, status, body):
        raw = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/mode":
            STATE["mode"] = body["mode"]
            return self.answer(200, STATE)
        STATE["calls"] += 1
        is_judge = body["model"] == "fake-judge"
        if STATE["mode"] == "opponent_down" and not is_judge:
            return self.answer(500, {"error": {"message": "down"}})
        if is_judge:
            text = json.dumps(
                judge(json.loads(body["messages"][-1]["content"])), ensure_ascii=False
            )
        else:
            text = "Bu görüşe katılmıyorum. Kendi tarafımın gerekçesi daha güçlüdür."
        self.answer(
            200,
            {
                "id": "x",
                "object": "chat.completion",
                "created": 0,
                "model": body["model"],
                "choices": [
                    {
                        "index": 0,
                        "finish_reason": "stop",
                        "message": {"role": "assistant", "content": text},
                    }
                ],
                "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
            },
        )


ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), Handler).serve_forever()
