import json
from http.server import BaseHTTPRequestHandler

from bot import get_bot_reply


class handler(BaseHTTPRequestHandler):
    def _set_headers(self, status: int = 200) -> None:
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        # If you ever host the frontend on a different domain, widen this origin or
        # make it dynamic. For same-origin Vercel deployment this is not required,
        # but it is harmless.
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.end_headers()

    def do_OPTIONS(self) -> None:  # noqa: N802 (name required by BaseHTTPRequestHandler)
        self._set_headers(204)

    def do_POST(self) -> None:  # noqa: N802 (name required by BaseHTTPRequestHandler)
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0

        raw_body = self.rfile.read(length) if length > 0 else b""

        try:
            data = json.loads(raw_body.decode("utf-8")) if raw_body else {}
        except json.JSONDecodeError:
            data = {}

        user_input = (data.get("message") or "").strip()

        if not user_input:
            self._set_headers(400)
            body = {
                "intent": "Unknown",
                "reply": "الرجاء إدخال سؤالك الطبي.",
            }
            self.wfile.write(json.dumps(body, ensure_ascii=False).encode("utf-8"))
            return

        intent, reply = get_bot_reply(user_input)

        self._set_headers(200)
        body = {
            "intent": intent,
            "reply": reply,
        }
        self.wfile.write(json.dumps(body, ensure_ascii=False).encode("utf-8"))

