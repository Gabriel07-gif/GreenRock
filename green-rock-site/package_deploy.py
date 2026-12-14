"""Build and package only the public static files for a manual deployment."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import subprocess
import sys
import json

root = Path(__file__).resolve().parent
subprocess.run([sys.executable, str(root / 'build.py')], cwd=root, check=True)
output = root.parent / 'Green_Rock_Deploy.zip'
with ZipFile(output, 'w', ZIP_DEFLATED) as archive:
    for file in sorted((root / 'dist').rglob('*')):
        if file.is_file():
            archive.write(file, file.relative_to(root / 'dist').as_posix())
with ZipFile(output) as archive:
    assert archive.testzip() is None
    assert 'index.html' in archive.namelist()
print(f'Deploy ZIP: {output}')
print('Canonical origin: ' + json.loads((root / 'site-config.json').read_text(encoding='utf-8'))['origin'])
