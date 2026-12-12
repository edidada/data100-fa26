from pathlib import Path
import nbformat
from nbclient import NotebookClient
root=Path.cwd()
path=root/'hw/hw06/hw06.ipynb'
original=nbformat.read(path,as_version=4)
nb=nbformat.from_dict(original)
nb.cells=[]
for i in [4,47,54,58]:
    cell=nbformat.from_dict(original.cells[i])
    if i!=4:
        cell.source+='\nfig.savefig('+repr(str(root/'output'/f'hw06-cell-{i}.png'))+", dpi=140, bbox_inches='tight')\nplt.close('all')"
    nb.cells.append(cell)
nb.cells.append(nbformat.v4.new_code_cell('''
assert q2_surface.shape == (401,241)
assert np.isfinite(q2_surface).all() and q2_surface.min() >= 0
assert q2_large_history.shape == (11,2)
assert np.isfinite(q2_large_history).all()
np.testing.assert_allclose(q2_large_history[0], [3,-5])
# Independent central finite differences verify each visualized update.
for i in range(10):
    t=q2_large_history[i]
    numeric=[]
    for j in range(2):
        delta=np.zeros(2); delta[j]=1e-5
        plus=t+delta; minus=t-delta
        fp=np.mean((plus[0]*np.sin(plus[1]*X)-Y)**2)
        fm=np.mean((minus[0]*np.sin(minus[1]*X)-Y)**2)
        numeric.append((fp-fm)/(2e-5))
    np.testing.assert_allclose(q2_large_history[i+1], t-2.5*np.array(numeric), rtol=1e-5, atol=1e-5)
print('HW06_VISUALIZATION_TRAJECTORY', q2_large_history.tolist())
print('HW06_VISUALIZATION_LOSSES', q2_large_losses)
print('HW06_ALLOWED_VISUALIZATIONS_EXECUTED; no original grading checks run; restricted answers, survey and handwriting incomplete')
'''))
(root/'output').mkdir(exist_ok=True)
try:
    NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':str(path.parent)}}).execute()
finally:
    nbformat.write(nb,root/'output/hw06-permitted-visualizations.ipynb')
    for cell in nb.cells:
        for out in cell.get('outputs',[]):
            if out.output_type=='stream':print(out.text)
