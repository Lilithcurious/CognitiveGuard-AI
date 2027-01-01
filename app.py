"""Local JSON workbench: CLI and browser interface, no remote services."""
import argparse, html, json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs
from engine import run
ROOT=Path(__file__).resolve().parent
TITLE='CognitiveGuard AI'
TAG='Learning reflection and calibration tracker'
def render(raw,result="",error=""):
    return """<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>"""+html.escape(TITLE)+"""</title>
<style>body{margin:0;background:#101821;color:#e9f2f6;font:16px system-ui,sans-serif}main{max-width:1250px;margin:auto;padding:36px 22px}h1{font-size:clamp(28px,4vw,48px);letter-spacing:-1.5px;margin:10px 0}p{color:#acbcc9;line-height:1.5}.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:28px}section{min-width:0;background:#172532;border:1px solid #304353;padding:20px;border-radius:16px}h2{margin-top:0;font-size:19px}textarea,pre{box-sizing:border-box;width:100%;height:450px;overflow:auto;white-space:pre-wrap;overflow-wrap:anywhere;background:#0c141b;color:#d2e4ec;border:1px solid #304353;border-radius:10px;padding:14px;font:13px ui-monospace,monospace}button{background:#38d8a4;border:0;padding:13px 22px;border-radius:9px;color:#071a13;font-weight:800;font-size:15px;cursor:pointer}small{color:#38d8a4}.error{color:#ffb5a7}@media(max-width:800px){.grid{grid-template-columns:1fr}textarea,pre{height:310px}}</style>
<main><small>LOCAL WORKBENCH · MVP 0.1</small><h1>"""+html.escape(TITLE)+"""</h1><p>"""+html.escape(TAG)+"""</p><p>Edite o exemplo fictício e execute a análise. Os dados não são enviados a um serviço externo.</p><div class="grid"><section><h2>Entrada JSON</h2><form method="post" action="/"><label for="data">Dados e premissas</label><textarea id="data" name="data" required>"""+html.escape(raw)+"""</textarea><button type="submit">Executar análise</button></form></section><section><h2>Relatório gerado</h2><p class="error" role="alert">"""+html.escape(error)+"""</p><pre>"""+html.escape(result or "Execute a análise para visualizar o resultado.")+"""</pre></section></div></main></html>"""
class Handler(BaseHTTPRequestHandler):
    def reply(self,body,status=200):
        data=body.encode(); self.send_response(status); self.send_header("Content-Type","text/html; charset=utf-8"); self.send_header("Content-Length",str(len(data))); self.send_header("Cache-Control","no-store"); self.send_header("Content-Security-Policy","default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'"); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path!="/": self.send_error(404); return
        self.reply(render((ROOT/"example.json").read_text(encoding="utf-8")))
    def do_POST(self):
        if self.path!="/": self.send_error(404); return
        raw=""
        try:
            size=int(self.headers.get("Content-Length","0"))
            if size<1 or size>1000000: self.send_error(413); return
            raw=parse_qs(self.rfile.read(size).decode("utf-8"),keep_blank_values=True)["data"][0]
            result=json.dumps(run(json.loads(raw)),ensure_ascii=False,indent=2,allow_nan=False)
            self.reply(render(raw,result))
        except (ValueError,TypeError,KeyError,AttributeError,ArithmeticError,UnicodeError) as e: self.reply(render(raw,error="Entrada inválida: "+str(e)),400)
    def log_message(self,*args): pass

def main():
    parser=argparse.ArgumentParser(description=TITLE)
    parser.add_argument("input",nargs="?",default=str(ROOT/"example.json"))
    parser.add_argument("--serve",action="store_true")
    parser.add_argument("--host",default="127.0.0.1")
    parser.add_argument("--port",type=int,default=8000)
    args=parser.parse_args()
    if args.serve:
        print(f"Open http://{args.host}:{args.port}",flush=True)
        with ThreadingHTTPServer((args.host,args.port),Handler) as server: server.serve_forever()
    else: print(json.dumps(run(json.loads(Path(args.input).read_text(encoding="utf-8"))),ensure_ascii=False,indent=2,allow_nan=False))
if __name__=="__main__": main()
