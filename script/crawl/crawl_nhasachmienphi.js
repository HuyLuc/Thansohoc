// Script: crawl_nhasachmienphi.js
// Mục đích: Tìm kiếm và tải các file PDF sách thần số học từ nhasachmienphi.com về data/pdf/
// Chạy: node crawl_nhasachmienphi.js

import { chromium } from 'playwright';
import fs from 'fs-extra';
import path from 'path';

const SEARCH_KEYWORD = 'thần số học';
const DOWNLOAD_DIR = '../../data/pdf/';
const BASE_URL = 'https://nhasachmienphi.com/';

async function crawl() {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  await page.goto(BASE_URL);

  // Tìm kiếm sách
  await page.fill('input[name="s"]', SEARCH_KEYWORD);
  await page.keyboard.press('Enter');
  await page.waitForLoadState('networkidle');

  // Lấy link sách từ kết quả tìm kiếm
  const bookLinks = await page.$$eval('.entry-title a', links => links.map(a => a.href));
  console.log(`Tìm thấy ${bookLinks.length} sách.`);

  for (const bookUrl of bookLinks) {
    await page.goto(bookUrl);
    // Lấy link PDF (nút "Tải về")
    const pdfLink = await page.$eval('a.btn-download', a => a.href).catch(() => null);
    const title = await page.title();
    if (pdfLink) {
      const fileName = title.replace(/[^a-zA-Z0-9\-_]/g, '_') + '.pdf';
      const filePath = path.resolve(DOWNLOAD_DIR, fileName);
      console.log(`Đang tải: ${title}`);
      const pdfBuffer = await page.evaluate(async (url) => {
        const resp = await fetch(url);
        return await resp.arrayBuffer();
      }, pdfLink);
      await fs.writeFile(filePath, Buffer.from(pdfBuffer));
      console.log(`Đã lưu: ${filePath}`);
    } else {
      console.log(`Không tìm thấy link PDF cho: ${title}`);
    }
  }
  await browser.close();
}

crawl().catch(console.error);
