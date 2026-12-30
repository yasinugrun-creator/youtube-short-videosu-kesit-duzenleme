"""Uzun oyun videosu: intro + bos yerleri kes + komik anlari not al -> 1080p.
  python uzun.py analiz VIDEO            -> VIDEO_ADI_kesim.txt ve VIDEO_ADI_komik.txt (masaustu)
  python uzun.py yap VIDEO [--intro-an 00:12:30]  -> VIDEO_ADI_hazir.mp4 (masaustu)
Orijinal video hicbir zaman degistirilmez. Gerekli: ffmpeg, pip install faster-whisper numpy"""
import argparse, os, re, shutil, subprocess as sp, sys
from pathlib import Path
import numpy as np
SR = 16000
INTRO = Path(__file__).resolve().parent.parent / 'intro' / 'yugrun_intro_yesil.mp4'

def masaustu():
    for p in (os.environ.get('OneDrive'), str(Path.home())):
        if p and (Path(p) / 'Desktop').is_dir(): return Path(p) / 'Desktop'
    return Path.home()
def sa(t): t = max(0, t); return f'{int(t//3600):02d}:{int(t%3600//60):02d}:{t%60:04.1f}'
def sn(s):
    r = 0.0
    for p in s.strip().replace(',', '.').split(':'): r = r * 60 + float(p)
    return r
def sure(v): return float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(v)]))
def ses(v, a=0, n=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(a)] + (['-t', str(n)] if n else []) + ['-i', str(v), '-vn', '-ac', '1', '-ar', str(SR), '-f', 's16le', '-']
    return np.frombuffer(sp.run(c, stdout=sp.PIPE, check=True).stdout, np.int16).astype(np.float32) / 32768

def analiz(a):
    from faster_whisper.vad import VadOptions, get_speech_timestamps
    D = sure(a.video); konus = []; db = []
    for t in range(0, int(D) + 1, 600):                       # 10 dakikalik parcalar: bellek dolmasin
        x = ses(a.video, t, 600)
        if len(x) < SR: continue
        konus += [(t + s['start'] / SR, t + s['end'] / SR) for s in get_speech_timestamps(x, VadOptions(min_silence_duration_ms=500))]
        k = x[:len(x) // SR * SR].reshape(-1, SR)
        db += list(20 * np.log10(np.sqrt((k ** 2).mean(1)) + 1e-5))
        print(f'  {sa(min(t+600, D))} / {sa(D)}', flush=True)
    db = np.array(db); yuksek = np.percentile(db, 97)
    canli = konus + [(i, i + 1) for i in np.where(db >= yuksek)[0]]   # kahkaha/patlama da korunur
    tut = []
    for s, e in sorted(canli):
        s, e = max(0, s - a.pay), min(D, e + a.pay)
        if tut and s - tut[-1][1] < a.bosluk: tut[-1][1] = max(tut[-1][1], e)
        else: tut.append([s, e])
    if not tut: sys.exit('Konusma bulunamadi.')
    kalan = sum(e - s for s, e in tut)
    with open(a.kesim, 'w', encoding='utf-8') as f:
        f.write(f'# KALACAK bolumler. Istemedigin satiri sil, saati degistirebilirsin.\n# Once {sa(D)}, sonra {sa(kalan)}\n')
        for s, e in tut: f.write(f'{sa(s)} - {sa(e)}\n')
    puan = np.convolve(db, np.ones(4) / 4, 'same'); an = []
    for i in np.argsort(-puan):
        if all(abs(i - j) > 45 for j in an): an.append(int(i))
        if len(an) >= a.adet: break
    model = None
    if a.yazi:
        from faster_whisper import WhisperModel
        try: model = WhisperModel(a.yazi, device='cuda', compute_type='float16'); list(model.transcribe(np.zeros(SR, np.float32), language='tr')[0])
        except Exception: model = WhisperModel(a.yazi, device='cpu', compute_type='int8')
    with open(a.komik, 'w', encoding='utf-8') as f:
        f.write('# KOMIK OLABILECEK anlar (ses yukselmesine gore, once en gucluler; izleyip sec)\n')
        for i in an:
            y = ''
            if model:
                g, _ = model.transcribe(ses(a.video, max(0, i - 12), 20), language='tr', vad_filter=True, condition_on_previous_text=False)
                y = ' | ' + ' '.join(q.text.strip() for q in g)
            f.write(f'{sa(max(0, i-8))}{y}\n')
    print(f'Once {sa(D)}, sonra {sa(kalan)}\n{a.kesim}\n{a.komik}')

def kodlayici():
    for k in (['h264_nvenc', '-preset', 'p5', '-cq', '21', '-b:v', '0'], ['h264_amf', '-rc', 'cqp', '-qp_i', '20', '-qp_p', '22'], ['h264_qsv', '-global_quality', '21']):
        if sp.run(['ffmpeg', '-v', 'quiet', '-f', 'lavfi', '-i', 'color=s=640x360:d=0.2', '-pix_fmt', 'yuv420p', '-c:v', *k, '-f', 'null', '-']).returncode == 0: return k
    return ['libx264', '-preset', 'veryfast', '-crf', '20']

def yap(a):
    if not a.kesim.exists(): sys.exit('Once "analiz" calistir.')
    par = [(sn(x), sn(y)) for x, y in (l.split(' - ') for l in open(a.kesim, encoding='utf-8') if re.match(r'\s*\d', l))]
    if not par: sys.exit('Kesim listesi bos.')
    if a.cikti.exists(): sys.exit(f'{a.cikti} zaten var, uzerine yazmiyorum.')
    gec = a.cikti.with_name(a.cikti.stem + '_gecici'); gec.mkdir(exist_ok=True)
    if shutil.disk_usage(gec).free < sum(e - s for s, e in par) * 5e6: sys.exit('Diskte yeterli bos yer yok.')
    K = kodlayici(); print('Kodlayici:', K[0], '|', len(par), 'parca', flush=True)
    son = ['-r', '60', '-c:v', *K, '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2']
    dos = []
    def calis(ad, arg):
        o = gec / ad; dos.append(o)
        if o.exists(): return                                  # yarida kalirsa kaldigi yerden
        t = gec / ('_' + ad); sp.run(['ffmpeg', '-v', 'error', '-y', *arg, *son, str(t)], check=True); t.rename(o)
    if not a.introsuz:
        an = sn(a.intro_an) if a.intro_an else next((sn(l.split('|')[0]) for l in open(a.komik, encoding='utf-8') if re.match(r'\d', l)), par[0][0])
        an = max(0, min(an, sure(a.video) - 20)); x, y, w, h = (float(q) for q in a.kamera.split(','))
        f = (f'[0:v]crop=iw*{w}:ih*{h}:iw*{x}:ih*{y},scale=1110:624:force_original_aspect_ratio=increase:flags=lanczos,crop=1110:624,fps=60,setsar=1[c];'
             'color=black:s=1920x1080:r=60:d=20[k];[k][c]overlay=405:200:eof_action=repeat[b];[1:v]chromakey=0x00FF00:0.12:0.04[i];[b][i]overlay=shortest=1[v];'
             '[0:a]apad=whole_dur=20[s];[s][1:a]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.95[a]')
        calis('0000_intro.mkv', ['-ss', str(an), '-t', '20', '-i', str(a.video), '-i', str(INTRO), '-filter_complex', f, '-map', '[v]', '-map', '[a]', '-t', '20'])
    for n, (s, e) in enumerate(par, 1):
        d = e - s
        calis(f'{n:04d}.mkv', ['-ss', f'{s:.2f}', '-t', f'{d:.2f}', '-i', str(a.video), '-vf', 'scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,pad=1920:1080:-1:-1,setsar=1',
              '-af', f'aresample=async=1,afade=t=in:d=0.02,afade=t=out:st={max(0, d-.02):.2f}:d=0.02', '-map', '0:v:0', '-map', '0:a:0'])
        print(f'\r  {n}/{len(par)}', end='', flush=True)
    (gec / 'liste.txt').write_text(''.join(f"file '{d.name}'\n" for d in dos), encoding='utf-8')
    sp.run(['ffmpeg', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'liste.txt', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', str(a.cikti.resolve())], check=True, cwd=gec)
    for d in dos: d.unlink()
    (gec / 'liste.txt').unlink(); gec.rmdir(); print(f'\nHazir: {a.cikti} ({sa(sure(a.cikti))})')

p = argparse.ArgumentParser(); p.add_argument('is_', choices=['analiz', 'yap']); p.add_argument('video', type=Path)
p.add_argument('--klasor', type=Path, default=masaustu()); p.add_argument('--bosluk', type=float, default=12, help='bu kadar saniyeden uzun konusmasiz yer kesilir')
p.add_argument('--pay', type=float, default=2); p.add_argument('--adet', type=int, default=25); p.add_argument('--yazi', default='small', help='whisper modeli, kapatmak icin ""')
p.add_argument('--kamera', default='0.772,0.723,0.226,0.277', help='kameranin yeri: x,y,en,boy (0-1)'); p.add_argument('--intro-an'); p.add_argument('--introsuz', action='store_true')
if __name__ == '__main__':
    a = p.parse_args(); b = a.klasor / a.video.stem
    a.kesim, a.komik, a.cikti = (Path(f'{b}{s}') for s in ('_kesim.txt', '_komik.txt', '_hazir.mp4'))
    analiz(a) if a.is_ == 'analiz' else yap(a)
