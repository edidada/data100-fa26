import json,doctest,os
from pathlib import Path
import nbformat
from nbclient import NotebookClient
root=Path.cwd();path=root/'hw/hw01/hw01.ipynb';original=nbformat.read(path,as_version=4)
nb=nbformat.from_dict(original)
# Export requires human PDF/submission steps; run all learning/test cells but not that delivery cell.
nb.cells=[c for c in nb.cells if not(c.cell_type=='code' and 'grader.export(' in c.source)]
tests=original.metadata.otter.tests
strict = "import doctest\n_original_tests = " + repr(dict(tests)) + "\n" + """
_failures=0
_attempted=0
for _name,_test in _original_tests.items():
 for _suite in _test['suites']:
  assert _suite.get('type') == 'doctest'
  for _index,_case in enumerate(_suite['cases']):
   _runner=doctest.DocTestRunner(verbose=True)
   _doc=doctest.DocTestParser().get_doctest(_case['code'],globals(),_name+str(_index),None,0)
   _result=_runner.run(_doc)
   _failures+=_result.failed;_attempted+=_result.attempted
assert _failures==0, (_failures,_attempted)
print('DATA100_HW01_PUBLIC_TESTS_PASSED',_attempted)
print('MISSING_POSTAL_BUSINESSES',bus_missing.select(['name','address']).head(25).to_dicts())
"""
nb.cells.append(nbformat.v4.new_code_cell(strict))
try:
 NotebookClient(nb,timeout=180,kernel_name='python3',resources={'metadata':{'path':str(path.parent)}}).execute()
finally:
 (root/'output').mkdir(exist_ok=True)
 nbformat.write(nb,root/'output/hw01-executed.ipynb')
for c in nb.cells:
 for out in c.get('outputs',[]):
  if out.output_type=='stream':print(out.text)
print('DATA100_HW01_EXECUTION_PASSED; written Q2d/Q5/Q6 and formal submission remain unverified')
