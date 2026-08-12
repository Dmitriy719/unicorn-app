import http.server

PAGE = '''<html><body style="font-size:24px;font-family:sans-serif">
<h2>Загрузка иконки</h2>
<input type="file" id="f">
<button onclick="up()" style="font-size:22px;padding:10px 24px">Загрузить</button>
<script>
async function up(){
  const file = document.getElementById('f').files[0];
  if(!file){ alert('Выбери файл!'); return; }
  const buf = await file.arrayBuffer();
  const r = await fetch('/upload', {method:'POST', body: buf});
  alert(await r.text());
}
</script></body></html>'''

class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(PAGE.encode('utf-8'))

    def do_POST(self):
        n = int(self.headers['Content-Length'])
        data = self.rfile.read(n)
        open('/home/userland/unicorn-app/icon.png', 'wb').write(data)
        self.send_response(200)
        self.end_headers()
        self.wfile.write('OK! Файл сохранён'.encode('utf-8'))

http.server.HTTPServer(('0.0.0.0', 8000), H).serve_forever()
