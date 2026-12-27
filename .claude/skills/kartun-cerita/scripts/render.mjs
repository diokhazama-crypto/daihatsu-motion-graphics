#!/usr/bin/env node
// node render.mjs <folder_kerja> cek            -> cek.png (2 gambar per adegan; lihat ini SEBELUM render penuh)
// node render.mjs <folder_kerja> cek 3,7        -> hanya adegan 3 dan 7
// node render.mjs <folder_kerja> video [hasil.mp4] [mulai-akhir detik]
import { createRequire } from 'module'; import http from 'http'; import fs from 'fs'; import path from 'path'; import os from 'os';
import { spawn, execSync } from 'child_process'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), cache = process.env.KARTUN_CACHE || path.join(os.homedir(), '.cache/kartun-cerita');
let pw; for (const b of [path.join(cache, 'x.js'), path.join(execSync('npm root -g').toString().trim(), 'x.js')]) try { pw ||= createRequire(b)('playwright'); } catch { }
if (!pw) { console.error('Playwright belum ada: jalankan scripts/siapkan.sh'); process.exit(1); }
const [kerja, mode = 'cek', arg3, arg4] = process.argv.slice(2), K = path.resolve(kerja), D = JSON.parse(fs.readFileSync(path.join(K, 'timeline.json')));
const total = Math.round(D.total * D.fps), wait = new Map(), mime = { '.js': 'text/javascript', '.json': 'application/json', '.html': 'text/html' };
const srv = http.createServer((q, r) => {
  const u = decodeURIComponent(q.url.split('?')[0]);
  if (q.method === 'POST') { const b = []; q.on('data', c => b.push(c)).on('end', () => { wait.get(+u.split('/').pop())?.(Buffer.concat(b)); r.end(); }); return; }
  const root = u.startsWith('/nm/') ? path.join(cache, 'node_modules') : u.startsWith('/engine/') ? path.join(here, '../assets') : u.startsWith('/data/') ? K : null;
  const f = root ? path.join(root, u.replace(/^\/\w+\//, '')) : path.join(here, '../assets/index.html');
  if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': mime[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(0, '127.0.0.1'); await new Promise(r => srv.on('listening', r));
const n = Math.max(1, Math.min(+process.env.PEKERJA || os.cpus().length, 8)), brs = [], buka = () => pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
// satu browser per pekerja: proses GPU Chromium hanya memakai satu inti, jadi berbagi browser = 4x lebih lambat
async function hal() { const br = await buka(); brs.push(br); const p = await br.newPage({ viewport: { width: 540, height: 960 } }); let bad; p.on('pageerror', e => { bad = e; }); await p.goto(`http://127.0.0.1:${srv.address().port}/`); await p.waitForFunction('window.siap', null, { timeout: 60000 }).catch(e => { throw bad || e; }); return p; }
const ambil = async (p, i) => { let ok; const b = new Promise(r => ok = r); wait.set(i, ok); await p.evaluate(i => window.jpg(i), i); wait.delete(i); return b; };
const ff = a => { const c = spawn('ffmpeg', ['-y', '-v', 'error', ...a], { stdio: ['pipe', 'inherit', 'inherit'] }); c.done = new Promise((r, j) => c.on('close', k => k ? j(new Error('ffmpeg ' + k)) : r())); return c; };
const t0 = Date.now();
try {
  if (mode === 'cek') {
    const pilih = arg3 ? arg3.split(',').map(Number) : null, jobs = [];
    D.adegan.forEach((a, i) => { if (!pilih || pilih.includes(i + 1)) for (const k of pilih ? [.08, .35, .65, .95] : [.4, .92]) jobs.push(Math.min(total - 1, Math.round((a.mulai + a.durasi * k) * D.fps))); });
    const img = Array(jobs.length); let c = 0; await Promise.all(Array.from({ length: Math.min(n, jobs.length) }, async () => { const p = await hal(); while (c < jobs.length) { const j = c++; img[j] = await ambil(p, jobs[j]); } }));
    const col = pilih ? 4 : 8, f = ff(['-f', 'image2pipe', '-c:v', 'mjpeg', '-i', '-', '-vf', `scale=${pilih ? 440 : 230}:-1,tile=${col}x${Math.ceil(jobs.length / col)}:padding=4`, '-frames:v', '1', '-update', '1', path.join(K, 'cek.png')]); f.stdin.on('error', () => { }); for (const b of img) f.stdin.write(b); f.stdin.end(); await f.done; console.log(path.join(K, 'cek.png'), `${jobs.length} gambar`);
  } else {
    const [A, B] = arg4 ? arg4.split('-').map(x => Math.round(x * D.fps)) : [0, total], end = Math.min(B, total), hasil = path.resolve(arg3 || path.join(K, 'hasil.mp4')), seg = path.join(K, 'seg'); fs.mkdirSync(seg, { recursive: true });
    // potongan kecil dibagikan ke semua pekerja, supaya adegan ramai tidak menahan satu pekerja
    const L = 48, parts = []; for (let s = A; s < end; s += L) parts.push([s, Math.min(end, s + L)]); let c = 0, done = 0;
    await Promise.all(Array.from({ length: Math.min(n, parts.length) }, async () => { const p = await hal(); while (c < parts.length) { const j = c++, [s, e] = parts[j]; const f = ff(['-f', 'image2pipe', '-framerate', D.fps, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-vf', 'scale=in_range=pc:out_range=tv', '-r', D.fps, path.join(seg, `${String(j).padStart(4, '0')}.mp4`)]); for (let i = s; i < e; i++) f.stdin.write(await ambil(p, i)); f.stdin.end(); await f.done; done += e - s; console.log(`${done}/${end - A} frame  ${((Date.now() - t0) / 1000).toFixed(0)}s`); } }));
    const list = path.join(seg, 'daftar.txt'); fs.writeFileSync(list, parts.map((_, j) => `file '${String(j).padStart(4, '0')}.mp4'`).join('\n')); fs.mkdirSync(path.dirname(hasil), { recursive: true });
    await ff(['-f', 'concat', '-safe', '0', '-i', list, '-ss', A / D.fps, '-t', (end - A) / D.fps, '-i', path.join(K, 'audio.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', hasil]).done; console.log(hasil, `${((Date.now() - t0) / 1000).toFixed(0)} detik`);
  }
} catch (e) { console.error('GAGAL:', e.message || e); process.exitCode = 1; } finally { await Promise.all(brs.map(b => b.close())); srv.close(); srv.closeAllConnections?.(); }
