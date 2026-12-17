"""Run synthetic scale trials on Linux. Fixtures stay in a temporary directory."""
import json
import resource
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from foundry import index, resolve

ROOT = Path.cwd()


def fixture(size, folder):
    records = list(json.loads(index.read_text()).values())
    (folder / 'catalog').mkdir()
    # Stream the fixture in a separate process from memory measurements.
    with (folder / index).open('w') as out:
        out.write('{')
        for i in range(size):
            if i:
                out.write(',')
            record = dict(records[i % len(records)])
            record['dependencies'] = [f'synthetic.{i-1}'] if i % 10 else []
            record['tags'] = record['tags'] + [f'needle-{i:05d}']
            out.write(f'"synthetic.{i}":')
            json.dump(record, out, indent=2)
        out.write('}')


def measure(folder):
    path = folder / index
    start = time.perf_counter()
    db = json.loads(path.read_text())
    elapsed = time.perf_counter() - start
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    key = f'synthetic.{len(db)-1}'
    samples = []
    for _ in range(50):
        start = time.perf_counter()
        selection = list(resolve(db, [key]))
        samples.append(time.perf_counter() - start)
    if len(selection) != 10 or selection[-1] != key:
        raise ValueError('Incorrect closure')
    print(json.dumps(dict(load_ms=elapsed*1000, peak_mib=peak/1024,
                          resolve_us=statistics.median(samples)*1e6,
                          payload_bytes=sum((ROOT / db[k]['file']).stat().st_size for k in selection))))


def trial(size):
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        fixture(size, folder)
        loads, searches = [], []
        for _ in range(5):
            result = subprocess.check_output([sys.executable, '-m', 'tools.benchmark', tmp])
            loads.append(json.loads(result))
            start = time.perf_counter()
            found = subprocess.check_output([
                sys.executable, str(ROOT / 'foundry.py'), 'search',
                f'needle-{size-1:05d}', '--limit', '1'], cwd=folder, text=True)
            searches.append((time.perf_counter() - start)*1000)
            if not found.startswith(f'synthetic.{size-1} '):
                raise ValueError('Search failed')
        medians = {k: round(statistics.median(row[k] for row in loads), 2) for k in loads[0]}
        print("Scale results", size, "records", (folder / index).stat().st_size, "bytes",
              medians, "search_cli_ms", round(statistics.median(searches), 2), flush=True)


if __name__ == '__main__':
    if len(sys.argv) == 2:
        measure(Path(sys.argv[1]))
    else:
        for count in (1000, 10000):
            trial(count)
