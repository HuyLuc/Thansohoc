// Script: crawl_tracuuthansohoc.js
// Mục đích: Crawl toàn bộ bài luận giải thần số học từ tracuuthansohoc.com, lưu text và metadata
// Chạy: node crawl_tracuuthansohoc.js

import { chromium } from 'playwright';
import fs from 'fs-extra';
import path from 'path';

const BASE_URL = 'https://tracuuthansohoc.com/';
const DOWNLOAD_DIR = '../../data/text/';
const METADATA_PATH = '../../data/text/metadata_tracuuthansohoc.json';

async function crawl() {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  await page.goto(BASE_URL, { waitUntil: 'networkidle' });

  // Lấy tất cả link bài luận giải từ menu chính (ví dụ: các mục "Luận giải thần số học", "Số chủ đạo", ...)
  const links = await page.$$eval('a', as =>
    as
      .filter(a => a.href.includes('/luan-giai') || a.href.includes('/so-chu-dao') || a.href.includes('/y-nghia'))
      .map(a => ({ href: a.href, text: a.innerText.trim() }))
  );
  // Loại bỏ trùng lặp
  const uniqueLinks = Array.from(new Map(links.map(l => [l.href, l])).values());
  console.log(`Tìm thấy ${uniqueLinks.length} bài luận giải.`);

  const metadata = [];
  for (const { href, text } of uniqueLinks) {
    await page.goto(href, { waitUntil: 'networkidle' });
    // Lấy tiêu đề bài viết
    const title = await page.title();
    // Lấy nội dung chính (giả sử nằm trong .entry-content hoặc .post-content)
    let content = await page.$eval('.entry-content', el => el.innerText).catch(async () => {
      return await page.$eval('.post-content', el => el.innerText).catch(() => '');
    });
    if (!content) {
      console.log(`Không lấy được nội dung cho: ${title}`);
      continue;
    }
    // Lưu file text
    const safeTitle = title.replace(/[^a-zA-Z0-9\-_]/g, '_').slice(0, 50);
    const fileName = safeTitle + '.txt';
    const filePath = path.resolve(DOWNLOAD_DIR, fileName);
    await fs.writeFile(filePath, content);
    metadata.push({ title, url: href, file: fileName });
    console.log(`Đã lưu: ${filePath}`);
  }
  await fs.writeJson(path.resolve(METADATA_PATH), metadata, { spaces: 2 });
  await browser.close();
  console.log('Hoàn thành!');
}

crawl().catch(console.error);
