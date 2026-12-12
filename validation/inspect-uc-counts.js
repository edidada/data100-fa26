async page => {
  await page.getByRole('button', {name: "Navigate to 'FR Eth by Yr'", exact: true}).click();
  await page.waitForTimeout(20000);
  return {title: await page.title(), url: page.url()};
}
