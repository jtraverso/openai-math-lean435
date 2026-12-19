"""Port the selected openai/math modules to the Lean module system (Lean v4.35.0-rc3).

Input: the copy of the upstream files kept in the Paper IV release (its `OAI/` tree), where the
`import Mathlib` umbrella was already replaced by selected imports.  Only headers change here:
a provenance comment, `module`, `public import` and `@[expose] public section`.  Everything after
the import block is copied unchanged, with LF line endings.  Writes scripts/PORT-RECORD.json.
usage: python -I -X utf8 scripts/port.py SRC_LEAN_DIR PLAN_JSON
"""
import hashlib, json, os, re, sys

SRC, PLAN = sys.argv[1:3]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMMIT = 'd8a83e95f2784780115951f4e26343f0de305676'
IMP = re.compile(r'^import\s+(.+?)\s*$')
NOTE = '''/-! Local modification: replace the full Mathlib umbrella by selected imports.
Upstream source and Apache-2.0 license are retained in runtime/matching-route. -/'''
IMPORT_EDITS = {
    'OAI.Combinatorics.KMedianRecovery.Recovery.CommonDen':
        'OAI.MatchingDependencies and Mathlib.Data.Int.NatAbs instead of Mathlib',
    'OAI.Combinatorics.KMedianRecovery.Recovery.Pack':
        'OAI.MatchingDependencies and Mathlib.Data.List.TakeWhile instead of Mathlib',
    'OAI.Combinatorics.KMedianRecovery.Recovery.RealVector':
        'OAI.MatchingDependencies and Mathlib.LinearAlgebra.Matrix.AbsoluteValue instead of '
        'Mathlib',
    'OAI.Combinatorics.PerfectMatching.CompletePairs':
        'imports OddCuts and Model instead of DyadicEntropy',
    'OAI.Combinatorics.PerfectMatching.FeasibilityRepair':
        'adds OAI.Combinatorics.PerfectMatching.Polytope',
    'OAI.Combinatorics.PerfectMatching.Polytope':
        'adds Mathlib.Combinatorics.SimpleGraph.Tutte and Mathlib.Analysis.Convex.KreinMilman',
    'OAI.Computability.MatchingCount.UnitFlow':
        'imports OAI.MatchingDependencies instead of ListNumeric and PerfectMatching.Main',
}
# Proof changes forced by the module system (definitions of Mathlib whose bodies are not exposed
# cannot be unfolded by `rfl` from another module). Each entry: module -> [(old, new, reason)].
PROOF_EDITS = {
    'OAI.Combinatorics.KMedianRecovery.Recovery.Freeze': [
        ('  | zero => rfl\n  | succ k => simp only [determinant,BirdDet.Spec.birdDetSpec_succ,iterate_eq]',
         '  | zero => simp [determinant]\n  | succ k => simp only [determinant,BirdDet.Spec.birdDetSpec_succ,iterate_eq]',
         'determinant_eq, case n = 0: `rfl` replaced by `simp [determinant]` (the body of '
         'Mathlib\'s BirdDet.Spec.birdDet is not exposed to other modules)')],
    'OAI.Combinatorics.KMedianRecovery.Recovery.Iterate': [
        ('  | zero => rfl\n  | succ k => simp only [determinant,BirdDet.Spec.birdDetSpec_succ,iterate]',
         '  | zero => simp [determinant]\n  | succ k => simp only [determinant,BirdDet.Spec.birdDetSpec_succ,iterate]',
         'determinant_eq, case n = 0: `rfl` replaced by `simp [determinant]` (the body of '
         'Mathlib\'s BirdDet.Spec.birdDet is not exposed to other modules)')],
}
LOCAL = 'OAI.MatchingDependencies'
mods = json.load(open(PLAN))['oai']
files = []
for m in mods:
    rel = m.replace('.', '/') + '.lean'
    text = open(os.path.join(SRC, rel), 'rb').read().decode('utf-8').replace('\r\n', '\n')
    lines = text.split('\n')
    i, imps = 0, []
    while i < len(lines) and (IMP.match(lines[i]) or not lines[i].strip()):
        k = IMP.match(lines[i])
        if k:
            imps += k.group(1).split()
        i += 1
    rest = '\n'.join(lines[i:])
    assert imps and 'import ' not in rest[:20], m
    if m == LOCAL:
        head = ('/-\nNot an upstream file: a list of Mathlib imports added for the Paper IV release of\n'
                'jtraverso/lovasz-theta, replacing the `import Mathlib` of the openai/math files.\n-/\n')
    else:
        what = IMPORT_EDITS.get(m, 'none' if 'OAI.MatchingDependencies' not in imps else
                                'OAI.MatchingDependencies instead of Mathlib')
        head = (f'/-\nFrom openai/math (https://github.com/openai/math), file lean/{rel},\n'
                f'commit {COMMIT}. Upstream authors: OpenAI.\n'
                'Released under the Apache License 2.0 as described in the file LICENSE.\n\n'
                'MODIFIED FILE: header ported to the Lean module system; import changes: '
                f'{what}.\n' + ('Proof changes: ' + '; '.join(w for _, _, w in PROOF_EDITS[m]) + '.\n'
                                if m in PROOF_EDITS else 'The declarations and proofs are unchanged.\n')
                + '-/\n')
    rest = rest.replace(NOTE, '').strip('\n') + '\n'
    body_release = rest
    for old, new, why in PROOF_EDITS.get(m, []):
        assert rest.count(old) == 1, (m, old)
        rest = rest.replace(old, new)
    if m == LOCAL:
        out = head + 'module\n\n' + ''.join(f'public import {x}\n' for x in imps) + '\n' + rest
    else:
        out = (head + 'module\n\n' + ''.join(f'public import {x}\n' for x in imps)
               + '\n@[expose] public section\n\n' + rest)
    dst = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8', newline='\n').write(out)
    files.append({'module': m, 'upstream_path': None if m == LOCAL else 'lean/' + rel,
                  'release_sha256_lf': hashlib.sha256(text.encode()).hexdigest(),
                  'body_sha256_lf': hashlib.sha256(body_release.encode()).hexdigest(),
                  'shipped_sha256_lf': hashlib.sha256(out.encode()).hexdigest(),
                  'proof_edits': [w for _, _, w in PROOF_EDITS.get(m, [])],
                  'imports': imps})
json.dump({'upstream': 'https://github.com/openai/math', 'commit': COMMIT, 'modules': len(files),
           'body': 'text after the import block, without the release note on selected imports and '
                   'surrounding blank lines',
           'files': files}, open(os.path.join(ROOT, 'scripts', 'PORT-RECORD.json'), 'w',
                                newline='\n'), indent=1)
print(len(files), 'files')
