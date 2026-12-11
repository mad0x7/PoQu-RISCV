"""Collect the five lab bundles and verify both the archives and their members."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import shutil
import subprocess
import tarfile


ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / 'fpga/programming'
OUTPUT = ROOT / 'build/board-archives'
FROZEN = {'secure-boot-trace.tar.xz', 'secure-boot-earlier.tar.xz'}


def checksums(text):
    entries = {}
    for line in text.splitlines():
        digest, name = line.split(maxsplit=1)
        path = Path(name)
        if not re.fullmatch('[0-9a-f]{64}', digest) or path.is_absolute() or '..' in path.parts or name in entries:
            raise ValueError(f'Invalid checksum entry: {name}')
        entries[name] = digest
    return entries


def bundle_bytes(name, revision):
    path = LIBRARY / name
    if path.is_file() or name not in FROZEN:
        return path.read_bytes()
    try:
        return subprocess.check_output(['git', 'cat-file', 'blob', f'{revision}:fpga/programming/{name}'],
                                       cwd=ROOT, stderr=subprocess.DEVNULL)
    except (FileNotFoundError, subprocess.CalledProcessError):
        raise SystemExit(f'{name} is not available locally. Use a full clone or download the bundle '
                         'into fpga/programming/ as described in its README.') from None


def verify_bundle(name, data, digest):
    if sha256(data).hexdigest() != digest:
        raise ValueError(f'Archive checksum mismatch: {name}')
    with tarfile.open(fileobj=BytesIO(data), mode='r:xz') as archive:
        expected = checksums(archive.extractfile('SHA256SUMS').read().decode('ascii'))
        members = [member for member in archive if member.name != 'SHA256SUMS']
        if sorted(member.name for member in members) != sorted(expected):
            raise ValueError(f'Archive contents do not match manifest: {name}')
        for member in members:
            if not member.isfile() or sha256(archive.extractfile(member).read()).hexdigest() != expected[member.name]:
                raise ValueError(f'Invalid member: {name}: {member.name}')
    return len(members)


def main():
    revision = (LIBRARY / 'RECORDED_REVISION').read_text().strip()
    manifest = LIBRARY / 'SHA256SUMS'
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, digest in checksums(manifest.read_text()).items():
        if Path(name).name != name or not name.endswith('.tar.xz'):
            raise ValueError(f'Invalid bundle name: {name}')
        data = bundle_bytes(name, revision)
        count = verify_bundle(name, data, digest)
        (OUTPUT / name).write_bytes(data)
        print(f'{name}: verified archive and {count} members')
    shutil.copyfile(manifest, OUTPUT / manifest.name)
    print('Ready in build/board-archives/')


if __name__ == '__main__':
    main()
