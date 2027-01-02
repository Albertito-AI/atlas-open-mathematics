"""Regenerate the local verification data from the adjacent C++ searches."""
import argparse
import base64
import hashlib
from pathlib import Path
import subprocess
import tempfile
import textwrap

HERE = Path(__file__).resolve().parent


def run(root, tmp, name, stem, expected, insertion=None):
    # Build in a temporary directory. No change to the three published sources.
    source = (root / name / (stem + '.cpp')).read_text()
    if insertion:
        anchor, groups = insertion
        if source.count(anchor) != 1:
            raise ValueError('Cannot locate the unique recording point in ' + stem)
        extra = ['printf("P");']
        for words, offset in zip(groups, (0, 81, 162)):
            extra.append('for(int term : ' + words + ') printf(" %d",term+' + str(offset) + ');')
        extra.append(r'printf("\n");')
        source = source.replace(anchor, anchor + '\n            ' + '\n            '.join(extra))
    file = tmp / (stem + '.cpp')
    file.write_text(source)
    binary = tmp / stem
    print('Compiling and running', stem, flush=True)
    # Do not enable OpenMP. Lines written from a parallel loop could interleave.
    subprocess.run(['g++', '-O3', '-std=c++17', str(file), '-o', str(binary)], check=True)
    args = [] if insertion else ['--list']
    output = subprocess.check_output([str(binary), *args], text=True)
    transcript = []
    records = []
    for line in output.splitlines(keepends=True):
        if not line.startswith('P '):
            transcript.append(line)
            continue
        terms = sorted(map(int, line.split()[1:]))
        if len(terms) != 16 or len(set(terms)) != 16 or terms[0] < 0 or terms[-1] > 242:
            raise ValueError('Invalid term list in ' + stem)
        records.append(bytes(terms))
    summary = stem + '.txt' if insertion else 'summary.txt'
    if ''.join(transcript) != (root / name / summary).read_text():
        raise ValueError('Transcript differs for ' + stem)
    if len(records) != expected or len(set(records)) != expected:
        raise ValueError('Unexpected record or distinct support count for ' + stem)
    print(stem, len(records), 'records. Transcript reproduced.', flush=True)
    return b''.join(sorted(records))


def generate(root):
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        # Each insertion just prints the current support after the final
        # initial singleton test, immediately before the last rank test.
        a = run(root, tmp, 'sixteen7', 'seven', 1360)
        b = run(root, tmp, 'sixteen664', 'split664', 931,
                ('stats[4]++;', ('p.a', 'q.a', 'c')))
        c = run(root, tmp, 'sixteen655', 'sixteen655', 8082,
                ('stats.global++;', ('a.words', 'b.words', 'c')))
    return a + b + c


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=HERE.parent,
                        help='directory containing sixteen7, sixteen664 and sixteen655')
    parser.add_argument('--output', type=Path, default=HERE / 'last16.js')
    args = parser.parse_args()
    raw = generate(args.root)
    print('SHA-256 of packed support bytes', hashlib.sha256(raw).hexdigest(), flush=True)
    template = (HERE / 'checker.js.in').read_text()
    if template.count('@SUPPORTS@') != 1:
        raise ValueError('Missing or duplicate data placeholder')
    packed = base64.b64encode(raw).decode('ascii')
    args.output.write_text(template.replace('@SUPPORTS@', '\n'.join(textwrap.wrap(packed, 96))))
