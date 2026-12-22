"""가상 자료: 파일 해시 목록과 ?v= 도장으로 바뀐 파일과 낡은 주소를 찾는다."""
import hashlib
import re
import tempfile
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(root):
    return {p.relative_to(root).as_posix(): sha(p)
            for p in sorted(root.rglob("*")) if p.is_file()}


def check(root, old):
    now = manifest(root)
    changed = [f for f in old if f in now and now[f] != old[f]]
    added = [f for f in now if f not in old]
    stale = [(rel, v, now[rel][:8]) for rel, v in
             re.findall(r'src="([^"?]+)\?v=(\w+)"', (root / "page.html").read_text("utf-8"))
             if now[rel][:8] != v]
    return f"바뀜 {changed} · 더해짐 {added} · 낡은 도장 {stale}"


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    app = root / "app.js"
    app.write_bytes(b"const rate = 1;\n")
    (root / "page.html").write_bytes(f'<script src="app.js?v={sha(app)[:8]}"></script>\n'.encode())
    old = manifest(root)
    print("처음:", check(root, old))
    app.write_bytes(b"const rate = 2;\n")            # 한 글자만 바꾼다
    (root / "note.txt").write_bytes(b"temp\n")
    print("고친 뒤:", check(root, old))
