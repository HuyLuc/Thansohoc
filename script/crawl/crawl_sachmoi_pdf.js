// Script: crawl_sachmoi_pdf.js
// Mục đích: Tìm kiếm và tải các sách PDF liên quan đến "thần số học" từ sachmoi.net về data/pdf/
// Chạy: node crawl_sachmoi_pdf.js

import { chromium } from 'playwright';
import fs from 'fs-extra';
import path from 'path';

const SEARCH_KEYWORD = 'thần số học';
const BASE_URL = 'https://sachmoi.net/';
const DOWNLOAD_DIR = '../../data/pdf/';
const METADATA_PATH = '../../data/pdf/metadata_sachmoi_thansohoc.json';

async function crawl() {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  await page.goto(BASE_URL);

  // Tìm kiếm sách
  await page.fill('input[name="s"]', SEARCH_KEYWORD);
  await page.keyboard.press('Enter');
  await page.waitForLoadState('networkidle');

  // Lấy link sách từ kết quả tìm kiếm
  const bookLinks = await page.$$eval('.post-title a', links => links.map(a => a.href));
  console.log(`Tìm thấy ${bookLinks.length} sách.`);

  const metadata = [];
  for (const bookUrl of bookLinks) {
    await page.goto(bookUrl, { waitUntil: 'networkidle' });
    const title = await page.$eval('.post-title', el => el.innerText).catch(() => '');
    // Tìm link PDF (nút hoặc link có .pdf)
    const pdfLinks = await page.$$eval('a', as => as.filter(a => a.href.endsWith('.pdf')).map(a => a.href));
    if (pdfLinks.length > 0) {
      for (const pdfLink of pdfLinks) {
        const fileName = (title || 'sach_thansohoc').replace(/[^a-zA-Z0-9\-_]/g, '_').slice(0, 50) + '_' + path.basename(pdfLink);
        const filePath = path.resolve(DOWNLOAD_DIR, fileName);
        try {
          console.log(`Đang tải: ${title} -> ${pdfLink}`);
          const res = await fetch(pdfLink);
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const arrayBuffer = await res.arrayBuffer();
          await fs.writeFile(filePath, Buffer.from(arrayBuffer));
          metadata.push({ title, url: bookUrl, pdf: pdfLink, file: fileName });
          console.log(`Đã lưu: ${filePath}`);
        } catch (e) {
          console.log(`Lỗi tải ${pdfLink}:`, e.message);
        }
      }
    } else {
      console.log(`Không tìm thấy PDF cho: ${title}`);
    }
  }
  await fs.writeJson(path.resolve(METADATA_PATH), metadata, { spaces: 2 });
  await browser.close();
  console.log('Hoàn thành!');
}

crawl().catch(console.error);
