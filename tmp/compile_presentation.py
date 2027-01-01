from pathlib import Path
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

root = Path(__file__).resolve().parent.parent
env = dict(os.environ)
env['TECTONIC_CACHE_DIR'] = str(root / 'tmp/tex-cache')
with (root / 'tmp/compile.log').open('w', encoding='utf-8') as log:
    result = subprocess.run(
        [env['CODEX_TECTONIC_PATH'], '--keep-logs', '--keep-intermediates',
         '-o', str(root / 'tmp'), str(root / 'prezentacja_nasdaq100.tex')],
        env=env, stdout=log, stderr=subprocess.STDOUT,
    )
print((root / 'tmp/compile.log').read_text(encoding='utf-8'))
raise SystemExit(result.returncode)
