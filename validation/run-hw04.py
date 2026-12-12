from pathlib import Path
import nbformat
from nbclient import NotebookClient
root = Path.cwd()
path = root/'hw/hw04/hw04.ipynb'
nb = nbformat.read(path, as_version=4)
# All answer cells; formal Pensive acknowledgment and export are deliberately excluded.
nb.cells = nb.cells[:50]
for index in [10, 23]:
    nb.cells[index].source += '\nfig.savefig('+repr(str(root/'output'/f'hw04-cell-{index}.png'))+", bbox_inches='tight', dpi=140)\nplt.close('all')"
nb.cells[26].source += '\nfig.write_html('+repr(str(root/'output/hw04-county.html'))+')\nfig.write_image('+repr(str(root/'output/hw04-county.png'))+', width=1100, height=700)'
nb.cells.append(nbformat.v4.new_code_cell('''
assert q4c is False
assert plot_df.height == babynames.select('Year', 'Sex').unique().height
assert plot_df['names_per_1000'].min() > 0
assert nearest_sites.select('fips', 'Site Num').unique().height == 2
# Independently check distances numerically and the selected monitor identities.
_coords = sites.select('Latitude', 'Longitude').to_numpy().astype(float)
_radians = np.deg2rad(_coords)
_a = np.sin((_radians[:, 0]-ref_lat)/2)**2 + np.cos(_radians[:, 0])*np.cos(ref_lat)*np.sin((_radians[:, 1]-ref_lon)/2)**2
_order = np.argsort(2*6371*np.arcsin(np.sqrt(_a)))[:2]
assert set(map(tuple, sites[_order].select('fips', 'Site Num').rows())) == set(nearest_sites.select('fips', 'Site Num').rows())
assert avg_per_county['fips'].n_unique() == avg_per_county.height
for _row in avg_per_county.iter_rows(named=True):
    _values = pm25.filter(pl.col('fips') == _row['fips'])['PM2.5'].to_numpy()
    assert np.isclose(_row['PM2.5'], np.nanmean(_values))
    assert len(_row['fips']) == 5
print('HW04_NEAREST_SITES', nearest_sites.to_dicts())
print('HW04_DATA_SUMMARY', babynames.shape, pm25.shape, avg_per_county.shape)
# Q4 is an explicitly invented sketch, not a fitted policy estimate.
plt.close('all')
fig, ax = plt.subplots(figsize=(11, 6))
_wages = np.arange(0, 11, 2)
for _label, _slope, _color, _marker in [('Low labor intensity', .2, '#2474b5', 'o'), ('High labor intensity', .5, '#d9791f', 's')]:
    _effect = _wages*_slope
    _spread = _wages*.06
    ax.plot(_wages, _effect, color=_color, marker=_marker, label=_label)
    ax.fill_between(_wages, _effect-_spread, _effect+_spread, color=_color, alpha=.15)
ax.axhline(0, color='gray', linewidth=1)
ax.set(xlabel='Hourly minimum-wage increase ($)', ylabel='Basket price effect after one year (%)', xlim=(0,10), ylim=(-1,6), xticks=_wages, title='Hypothetical minimum-wage effects on a fixed consumer basket')
ax.legend()
fig.text(.03,.025,'Invented values: treated minus identical no-increase control. Bands illustrate variation between paired universes.\\nIllustrative sketch only; no empirical policy estimate and no unemployment claim.', fontsize=9)
fig.tight_layout(rect=(0,.09,1,1))
fig.savefig('''+repr(str(root/'output/minimum-wage-sketch.png'))+''', dpi=150, bbox_inches='tight')
print('HW04_IMPLEMENTATION_CHECKS_PASSED; all manual grading and Pensive submission remain pending')
'''))
(root/'output').mkdir(exist_ok=True)
try:
    NotebookClient(nb, timeout=600, kernel_name='python3', resources={'metadata':{'path':str(path.parent)}}).execute()
finally:
    nbformat.write(nb, root/'output/hw04-executed.ipynb')
    for cell in nb.cells:
        for output in cell.get('outputs', []):
            if output.output_type == 'stream':
                print(output.text)
