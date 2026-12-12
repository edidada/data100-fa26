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
  return {title: await page.title(), url: page.url()};
}
