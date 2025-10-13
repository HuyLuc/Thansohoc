// Script: crawl_masterihomes_pdf.js
// Mục đích: Lấy các sách PDF liên quan đến "thần số học" từ trang masterihomes.com.vn và tải về data/pdf/
// Chạy: node crawl_masterihomes_pdf.js

import { chromium } from 'playwright';
import fs from 'fs-extra';
import path from 'path';

const TARGET_URL = 'https://masterihomes.com.vn/1000-cuon-sach-hay-pdf-download-file-pdf/';
const DOWNLOAD_DIR = '../../data/pdf/';
const METADATA_PATH = '../../data/pdf/metadata_thansohoc.json';
const KEYWORDS = ['thần số học', 'numerology'];

async function crawl() {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  await page.goto(TARGET_URL, { waitUntil: 'networkidle' });

  // Lấy tất cả link PDF và tiêu đề liên quan
  const pdfLinks = await page.$$eval('a', links =>
    links
      .filter(a => a.href.endsWith('.pdf'))
      .map(a => ({
        href: a.href,
        text: a.innerText.trim()
      }))
  );

  // Lọc theo từ khóa
  const filtered = pdfLinks.filter(link =>
    KEYWORDS.some(kw => link.text.toLowerCase().includes(kw))
  );

  console.log(`Tìm thấy ${filtered.length} sách liên quan thần số học.`);
  const metadata = [];

  for (const { href, text } of filtered) {
    const fileName = text.replace(/[^a-zA-Z0-9\-_]/g, '_').slice(0, 50) + '.pdf';
    const filePath = path.resolve(DOWNLOAD_DIR, fileName);
    try {
      console.log(`Đang tải: ${text}`);
      // Tải file PDF về local bằng Node.js thay vì fetch trong browser context
      const res = await fetch(href);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const arrayBuffer = await res.arrayBuffer();
      await fs.writeFile(filePath, Buffer.from(arrayBuffer));
      metadata.push({ title: text, url: href, file: fileName });
      console.log(`Đã lưu: ${filePath}`);
    } catch (e) {
      console.log(`Lỗi tải ${text}:`, e.message);
    }
  }
  await fs.writeJson(path.resolve(METADATA_PATH), metadata, { spaces: 2 });
  await browser.close();
  console.log('Hoàn thành!');
}

crawl().catch(console.error);
