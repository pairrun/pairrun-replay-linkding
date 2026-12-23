import { expect, test } from '@playwright/test';

test('bookmark', async ({ page }) => {
  await test.step('open', async () => {
    await page.goto('/bookmarks?details=20');
    await expect(page.getByRole('heading', { name: 'Pairrun bookmark 20' })).toBeVisible();
  });
});
