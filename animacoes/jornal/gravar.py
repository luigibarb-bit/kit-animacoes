"""Grava um modelo do kit em MP4, quadro a quadro. Nao usa IA de video e nao manda nada para a internet.
Uso:  python gravar.py dados.json saida.mp4            (video inteiro)
      python gravar.py dados.json teste.jpg --folha    (so uma folha com 6 momentos, para conferir antes)
      --rapido grava sem o desfoque de movimento. --sem-placa nao usa a placa de video.
Precisa: pip install playwright imageio-ffmpeg, e o Chrome ou o Edge instalado."""
import json, os, pathlib, shutil, subprocess, sys, tempfile, threading, time

AQUI = pathlib.Path(__file__).resolve().parent
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("Falta o Playwright. Rode: python -m pip install playwright imageio-ffmpeg")


def achar_ffmpeg():
    f = shutil.which("ffmpeg")
    if f:
        return f
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("Falta o ffmpeg. Rode: python -m pip install imageio-ffmpeg")


def caminhos(v, pasta):
    """Foto escrita como caminho relativo vira endereco completo."""
    if isinstance(v, dict):
        return {k: caminhos(x, pasta) for k, x in v.items()}
    if isinstance(v, list):
        return [caminhos(x, pasta) for x in v]
    if isinstance(v, str) and v.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
        p = (pasta / v).resolve()
        if not p.is_file():
            sys.exit(f"Nao achei a foto: {p}")
        return p.as_uri()
    return v


def abrir(p):
    for canal in ("chrome", "msedge", None):
        try:
            return p.chromium.launch(headless=True, channel=canal, args=(["--disable-gpu"] if "--sem-placa" in sys.argv else ["--ignore-gpu-blocklist"]) + ["--allow-file-access-from-files"])
        except Exception:
            pass
    sys.exit("Nao achei o Chrome nem o Edge neste computador.")


def main():
    folha = "--folha" in sys.argv
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 2:
        sys.exit(__doc__)
    arq, saida = pathlib.Path(a[0]).resolve(), pathlib.Path(a[1]).resolve()
    dados = caminhos(json.loads(arq.read_text(encoding="utf-8-sig")), arq.parent)
    ff, t0, erros = achar_ffmpeg(), time.time(), []
    saida.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        info = {}

        def parte(w, k):
            try:
                with sync_playwright() as p:
                    b = abrir(p)
                    g = b.new_page(viewport={"width": 1920, "height": 1080})
                    g.on("pageerror", lambda e: erros.append(str(e)))
                    g.add_init_script("window.DADOS=" + json.dumps(dados))
                    g.goto((AQUI / "modelo.html").as_uri())
                    g.wait_for_function("window.ok", timeout=30000)
                    n = round(g.evaluate("DUR") * 30)
                    sub = 1 if folha or "--rapido" in sys.argv else round(g.evaluate("window.SUB||1"))
                    info["n"], info["sub"] = n, sub
                    qs = [round((n - 1) * x) for x in (0, .15, .32, .5, .7, 1)] if folha else range(n * sub)
                    for j, i in list(enumerate(qs))[w::k]:
                        g.evaluate("t=>setT(t)", i / 30 if folha else (i // sub + (i % sub) / sub * .5) / 30)
                        g.screenshot(path=f"{tmp}/{j:05d}.jpg", type="jpeg", quality=95)
                    b.close()
            except SystemExit as e:
                erros.append(str(e))
            except Exception as e:
                erros.append(repr(e))
        k = 1 if folha else max(1, min(4, (os.cpu_count() or 4) // 2))
        fs = [threading.Thread(target=parte, args=(w, k)) for w in range(k)]
        [f.start() for f in fs]
        [f.join() for f in fs]
        if erros:
            sys.exit("Deu erro: " + erros[0])
        if folha:
            cmd = [ff, "-v", "error", "-y", "-i", f"{tmp}/%05d.jpg", "-vf", "scale=960:-1,tile=2x3", "-frames:v", "1", "-update", "1", str(saida)]
        else:
            s = info["sub"]
            junta = [] if s == 1 else ["-vf", f"tmix=frames={s},select='eq(mod(n,{s}),{s - 1})',setpts=N/30/TB", "-r", "30"]
            cmd = [ff, "-v", "error", "-y", "-framerate", str(30 * s), "-i", f"{tmp}/%05d.jpg", *junta, "-c:v", "libx264", "-crf", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(saida)]
        subprocess.run(cmd, check=True)
    print(f"Pronto em {time.time() - t0:.0f} segundos: {saida}" + ("" if folha else f" ({info['n']} quadros, 1920x1080, 30 por segundo)"))


if __name__ == "__main__":
    main()
