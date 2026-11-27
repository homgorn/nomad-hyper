from pathlib import Path
import base64, gzip, json
root = Path(r'H:\susa ai 500\nomad-hyper\site\dist')
files = {}
types = {
    '.html': 'text/html; charset=utf-8',
    '.css': 'text/css; charset=utf-8',
    '.txt': 'text/plain; charset=utf-8',
    '.md': 'text/markdown; charset=utf-8',
    '.xml': 'application/xml; charset=utf-8',
    '.svg': 'image/svg+xml',
}
for f in sorted(root.rglob('*')):
    if f.is_file():
        key = '/' + str(f.relative_to(root)).replace('\\', '/')
        files[key] = base64.b64encode(gzip.compress(f.read_bytes(), mtime=0)).decode()
script = """const files = %s;
const types = %s;
async function unpack(b64) {
  const bin = atob(b64);
  const bytes = Uint8Array.from(bin, (c) => c.charCodeAt(0));
  const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
  return await new Response(stream).arrayBuffer();
}
export default {
  async fetch(request) {
    const url = new URL(request.url);
    let path = url.pathname;
    if (path === '/' || path === '/index') path = '/index.html';
    if (path.endsWith('/')) path += 'index.html';
    const key = Object.keys(files).find((k) => k === path) || '/404.html';
    const ext = key.slice(key.lastIndexOf('.'));
    const body = await unpack(files[key]);
    return new Response(body, { headers: { 'content-type': types[ext] || 'application/octet-stream', 'cache-control': 'public, max-age=3600' } });
  }
};
""" % (json.dumps(files), json.dumps(types))
p = Path(r'H:\susa ai 500\nomad-hyper\site\worker.generated.mjs')
p.write_text(script, encoding='utf-8')
print('worker bytes', len(script.encode()))
print('worker base64 length', len(base64.b64encode(script.encode())))
Path(r'H:\susa ai 500\nomad-hyper\site\worker.b64.txt').write_text(base64.b64encode(script.encode()).decode(), encoding='utf-8')
