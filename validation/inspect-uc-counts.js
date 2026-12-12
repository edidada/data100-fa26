async page => {
  await page.getByRole('button', {name: "Navigate to 'FR Eth by Yr'", exact: true}).click();
  await page.waitForTimeout(20000);
  await page.getByRole('button', {name: 'Filter Campus Inclusive', exact: true}).click();
  await page.waitForTimeout(1000);
  await page.getByRole('option', {name: 'Berkeley', exact: true}).click();
  await page.waitForTimeout(15000);
  await page.getByRole('button', {name: 'Download', exact: true}).click();
  await page.waitForTimeout(1000);
  await page.getByRole('menuitem', {name: 'Crosstab', exact: true}).click();
  await page.waitForTimeout(2000);
  const dialog = page.getByRole('dialog', {name: 'Download Crosstab', exact: true});
  await dialog.getByText('CSV', {exact: true}).click();
  if (!await dialog.getByRole('radio', {name: 'CSV', exact: true}).isChecked()) throw new Error('CSV format not selected');
  const pending = page.waitForEvent('download', {timeout: 90000});
  await dialog.getByRole('button', {name: 'Download', exact: true}).click();
  const download = await pending;
  await download.saveAs('output/playwright/admitdata.csv');
  const failure = await download.failure();
  if (failure) throw new Error(failure);
  return {downloaded: download.suggestedFilename(), title: await page.title(), url: page.url()};
}
