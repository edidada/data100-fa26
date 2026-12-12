import json
from pathlib import Path
import nbformat
from nbclient import NotebookClient
root=Path.cwd();path=root/'hw/hw02/hw02.ipynb';original=nbformat.read(path,as_version=4)
selected={'q1a','q1b','q2a','q2b','q5a','q5b','q6','q7','q8','q4c','q4a','q4b','q4f'}
nb=nbformat.from_dict(original)
# Execute the original assignment through all programming questions.
nb.cells=[c for i,c in enumerate(nb.cells) if i<=98]
tests={k:v for k,v in original.metadata.otter.tests.items() if k in selected}
assert set(tests)==selected==set(original.metadata.otter.tests)
strict="import doctest\n_original_tests="+repr(tests)+"\n"+"""
_failures=0
_attempted=0
for _name,_test in _original_tests.items():
 for _suite in _test['suites']:
  assert _suite.get('type')=='doctest'
  for _index,_case in enumerate(_suite['cases']):
   _runner=doctest.DocTestRunner(verbose=True)
   _doc=doctest.DocTestParser().get_doctest(_case['code'],globals(),_name+str(_index),None,0)
   _result=_runner.run(_doc);_failures+=_result.failed;_attempted+=_result.attempted
assert _failures==0,(_failures,_attempted)
print('DATA100_HW02_PROGRAMMING_SUBSET_PASSED',_attempted)
"""
import re
cells=[]
for cell in nb.cells:
 if cell.cell_type=='code' and "school_enrollment = (" in cell.source:
  cells.append(nbformat.v4.new_code_cell("""_school_totals=q4c.filter((pl.col('AggregateLevel')=='S') & (pl.col('ReportingCategory')=='TA'))
print('CDE_DUPLICATE_SCHOOL_KEYS',_school_totals.filter(pl.col('SchoolCode').is_duplicated()).group_by('SchoolCode','SchoolName').len().to_dicts())
"""))
 cells.append(cell)
 if cell.cell_type=='code' and "q4f = (" in cell.source:
  cells.append(nbformat.v4.new_code_cell("""print('CDE_UNMATCHED_CODES',school_translator.join(school_enrollment,on='SchoolCode',how='anti').select('school','SchoolCode','SchoolName').to_dicts())
print('CDE_NAME_JOIN_ROWS',q4b.join(school_translator,on=['school','city','county'],how='inner').join(q4c.filter((pl.col('AggregateLevel')=='S') & (pl.col('ReportingCategory')=='TA')),on='SchoolName',how='inner').height)
"""))
 if cell.cell_type=='code':
  match=re.search(r'grader\.check\(["\']([^"\']+)["\']\)',cell.source)
  if match and match.group(1) in tests:
   single={match.group(1):tests[match.group(1)]}
   source=strict.replace(repr(tests),repr(single))
   cells.append(nbformat.v4.new_code_cell(source))
nb.cells=cells
try:NotebookClient(nb,timeout=240,kernel_name='python3',resources={'metadata':{'path':str(path.parent)}}).execute()
finally:
 (root/'output').mkdir(exist_ok=True);nbformat.write(nb,root/'output/hw02-partial-executed.ipynb')
for c in nb.cells:
 for out in c.get('outputs',[]):
  if out.output_type=='stream':print(out.text)
print('HW02_ALL_PROGRAMMING_QUESTIONS; Q3 and Q4d/e are written drafts, not manually graded; formal submission incomplete')
