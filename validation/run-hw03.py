from pathlib import Path
import re
import nbformat
from nbclient import NotebookClient
root = Path.cwd()
path = root / 'hw/hw03/hw03.ipynb'
original = nbformat.read(path, as_version=4)
tests = dict(original.metadata.otter.tests)
nb = nbformat.from_dict(original)
cells = []
for i, cell in enumerate(nb.cells):
    if i > 97:
        break
    cells.append(cell)
    if i == 93:
        plot_code = '\n'.join(line[2:] for line in cell.source.splitlines() if line.startswith('# ') and not line.startswith('# SCRATCH') and not line.startswith('# Compare'))
        cells.append(nbformat.v4.new_code_cell(plot_code + "\nprint('HW03_Q4_SUMMARY', q4_summary.to_dicts())"))
        cells.append(nbformat.v4.new_code_cell("import shutil; shutil.copyfile('final_viz.png', " + repr(str(root/'output/final_viz.png')) + ")"))
    if cell.cell_type != 'code':
        continue
    match = re.search(r'grader\.check\(["\']([^"\']+)["\']\)', cell.source)
    if match:
        name = match.group(1)
        assert name in tests
        source = "import doctest\n_test=" + repr(tests[name]) + "\n" + """
_failures = 0
_attempted = 0
for _suite in _test['suites']:
    assert _suite['type'] == 'doctest'
    for _case in _suite['cases']:
        _doc = doctest.DocTestParser().get_doctest(_case['code'], globals(), _test['name'], None, 0)
        _result = doctest.DocTestRunner(verbose=True).run(_doc)
        _failures += _result.failed
        _attempted += _result.attempted
assert _failures == 0, (_test['name'], _failures, _attempted)
print('DATA100_HW03_ORIGINAL_CHECK', _test['name'], _attempted)
"""
        cells.append(nbformat.v4.new_code_cell(source))
    if i == 57:
        cells.append(nbformat.v4.new_code_cell("assert results[0]['score'] < 0.8, results; print('HW03_LOW_CONFIDENCE_VERIFIED', results)"))
    if i in [49, 68, 80, 84]:
        cells.append(nbformat.v4.new_code_cell("plt.gcf().savefig(" + repr(str(root/'output'/('hw03-cell-'+str(i)+'.png'))) + ", bbox_inches='tight', dpi=140)"))
        cells.append(nbformat.v4.new_code_cell("plt.close('all')"))
cells.append(nbformat.v4.new_code_cell("""print('HW03_TOPIC_COUNTS',quarterly_topic_counts.to_dicts())
print('HW03_SENTIMENT_TOP',top_positive.to_dicts(),top_negative.to_dicts())
print('HW03_QUARTER_SENTIMENT',all_topic_qtr_avg_sentiments.to_dicts())
_candidates=['The movie was good and bad.', 'I liked the beginning but disliked the ending.', 'The result was acceptable.', 'Yes and no.', 'Not bad, not good.', 'The table is made of wood.', 'Good bad.', 'This is neither a recommendation nor a warning.']
_candidates += ['The movie was '+a+' but '+b+'.' for a in ['good','bad','great','terrible','fine','boring','interesting','average'] for b in ['good','bad','fine','boring','interesting','average']]

print('HW03_AMBIGUOUS_SENTENCES',list(zip(_candidates,sentiment_analysis(_candidates))))
"""))
nb.cells = cells
(root/'output').mkdir(exist_ok=True)
try:
    NotebookClient(nb, timeout=600, kernel_name='python3', resources={'metadata':{'path':str(path.parent)}}).execute()
finally:
    nbformat.write(nb, root/'output/hw03-executed.ipynb')
    for cell in nb.cells:
        for output in cell.get('outputs', []):
            if output.output_type == 'stream':
                print(output.text)
print('HW03_ALL_ORIGINAL_CHECKS_EXECUTED; written drafts ungraded, formal submission incomplete')
