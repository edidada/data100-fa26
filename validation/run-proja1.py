from pathlib import Path
import nbformat
from nbclient import NotebookClient
root=Path.cwd()
path=root/'proj/projA1/projA1.ipynb'
original=nbformat.read(path,as_version=4)
nb=nbformat.from_dict(original)
nb.cells=[nbformat.from_dict(original.cells[i]) for i in [6,8,11,44]]
nb.cells.append(nbformat.v4.new_code_cell('import doctest\n_test='+repr(dict(original.metadata.otter.tests['q2aii']))+'''
_attempted=0
for _suite in _test['suites']:
    assert _suite['type']=='doctest'
    for _case in _suite['cases']:
        _doc=doctest.DocTestParser().get_doctest(_case['code'],globals(),'q2aii',None,0)
        _result=doctest.DocTestRunner(verbose=True).run(_doc)
        assert _result.failed==0
        _attempted+=_result.attempted
assert _attempted==3
print('PROJA1_ORIGINAL_Q2AII_CHECK',_attempted,'actual source dataset',initial_data.shape,q2a)
'''))
nb.cells.append(nbformat.v4.new_code_cell('''
# Do not supply the restricted cleaning/feature-engineering answers in a runner.
# A labeled synthetic fixture verifies the permitted downstream code independently.
_rows=[]
for code in range(1,13):
    for j in range(code+2):
        _rows.append({'Neighborhood Code':code,'Log Sale Price':12+code/5+j/100,'Bathrooms':1+(j%4)/2,'fixture_row':len(_rows)})
training_data=pl.DataFrame(_rows)
fixture_original=training_data.clone()
'''))
for i in [84,92,100,105]:
    cell=nbformat.from_dict(original.cells[i])
    if i==84:
        cell.source+="\nax.set_title('Synthetic fixture only: bathroom plotting code verification')\nfig.savefig("+repr(str(root/'output/proja1-q5c-SYNTHETIC-FIXTURE.png'))+", dpi=140, bbox_inches='tight')\nplt.close('all')"
    nb.cells.append(cell)
nb.cells.append(nbformat.v4.new_code_cell('''
assert top_10_neighborhood_codes==list(range(12,2,-1))
expected_rows=fixture_original.filter(pl.col('Neighborhood Code')>=3)
assert in_top_10_neighborhoods.equals(expected_rows)
assert find_expensive_neighborhoods(fixture_original,0)==[]
assert len(find_expensive_neighborhoods(fixture_original,99))==12
# A distinct fixture ensures callers' chosen mean vs median is honored.
metric_fixture=pl.DataFrame({'Neighborhood Code':[101]*3+[102]*3+[103]*3,'Log Sale Price':[1.,100.,100.,80.,80.,80.,50.,51.,52.]})
assert find_expensive_neighborhoods(metric_fixture,3,np.median)==[101,102,103]
assert find_expensive_neighborhoods(metric_fixture,3,np.mean)==[102,101,103]
ties=pl.DataFrame({'Neighborhood Code':[2,1], 'Log Sale Price':[10.,10.]})
assert find_expensive_neighborhoods(ties,2)==[1,2]
assert fixture_original.columns==['Neighborhood Code','Log Sale Price','Bathrooms','fixture_row']
assert training_data.drop('in_expensive_neighborhood').equals(fixture_original)
expected=np.isin(fixture_original['Neighborhood Code'].to_numpy(),expensive_neighborhoods).astype(int)
np.testing.assert_array_equal(training_data['in_expensive_neighborhood'].to_numpy(),expected)
assert add_in_expensive_neighborhood(fixture_original,[])['in_expensive_neighborhood'].sum()==0
assert add_in_expensive_neighborhood(fixture_original,[-1])['in_expensive_neighborhood'].sum()==0
assert q5_plot_data.height==fixture_original.height
assert np.isclose(2*(.2)**2,.08) and np.isclose(.75*(.2)**2,.03)
print('PROJA1_FIXTURE_CHECKS_PASSED; downstream functions and plot tested ONLY with synthetic fixture')
print('PROJA1_PERMITTED_SUBSET_EXECUTED; individual plans, restricted answers, actual cleaned-data plots, manual grading and formal submission incomplete')
'''))
(root/'output').mkdir(exist_ok=True)
try:
    NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':str(path.parent)}}).execute()
finally:
    nbformat.write(nb,root/'output/proja1-permitted-subset.ipynb')
    for cell in nb.cells:
        for out in cell.get('outputs',[]):
            if out.output_type=='stream':print(out.text)
