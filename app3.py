import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import hashlib
wallets={"Yahya":50,"Ahmed":20,"Salma":30}
blocks=[]
prev="0"*64
def mine(tx,prev):
 n=0
 while True:
  h=hashlib.sha256(f"{tx}{prev}{n}".encode()).hexdigest()
  if h.startswith("000"): return h,n
  n+=1
for tx in ["Yahya -> Ahmed : 30 YHC","Yahya -> Salma : 20 YHC","Ahmed -> Salma : 10 YHC"]:
 h,n=mine(tx,prev);blocks.append((tx,h,n));prev=h
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  self.send_response(200);self.send_header("Content-type","text/html");self.end_headers()
  s="<html><body style='background:#0b0e11;color:white;font-family:Arial;padding:15px'><h1 style='color:#f0b90b;text-align:center'>YahyaCoin</h1><p style='text-align:center'>1 YHC = 10 DH</p>"
  for k,v in wallets.items(): s+=f"<p><b>{k}:</b> {v} YHC = {v*10} DH</p>"
  s+="<form method='POST' action='/send'><select name='sender'><option>Yahya</option><option>Ahmed</option><option>Salma</option></select><select name='receiver'><option>Ahmed</option><option>Salma</option><option>Yahya</option></select><input name='amount' type='number' placeholder='Chhal?' required><button style='background:#f0b90b;padding:12px;width:100%'>SEND & MINE</button></form>"
  for i,(tx,h,n) in enumerate(blocks): s+=f"<div style='background:#1e2329;padding:10px;margin:10px;border-left:4px solid #f0b90b'><b>Block {i+1}</b><br>{tx}<br>{h[:20]}... Nonce:{n}</div>"
  self.wfile.write((s+"</body></html>").encode())
 def do_POST(self):
  global prev
  l=int(self.headers.get('Content-Length',0));d=parse_qs(self.rfile.read(l).decode())
  se=d.get('sender',['Yahya'])[0];re=d.get('receiver',['Ahmed'])[0];am=int(d.get('amount',['0'])[0])
  if wallets.get(se,0)>=am and am>0:
   wallets[se]-=am;wallets[re]=wallets.get(re,0)+am;tx=f"{se} -> {re} : {am} YHC";h,n=mine(tx,prev);blocks.append((tx,h,n));prev=h
  self.send_response(303);self.send_header('Location','/');self.end_headers()
print("Site running")
HTTPServer(("0.0.0.0",int(os.environ.get("PORT",8000))),H).serve_forever()
