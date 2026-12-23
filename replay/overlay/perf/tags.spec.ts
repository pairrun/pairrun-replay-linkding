import { expect, test } from '@playwright/test';

test('tags', async ({ page }) => {
  await test.step('open', async () => {
    await page.goto('/tags');
    await expect(page.getByText('tag01').first()).toBeVisible();
  });
});
