// Script: crawl_tracuuthansohoc_full.js
// Mục đích: Crawl toàn bộ nội dung, bài viết, chuyên mục, FAQ, bảng tra cứu, file đính kèm... liên quan thần số học từ tracuuthansohoc.com
// Lưu text, metadata, file đính kèm (nếu có)
// Chạy: node crawl_tracuuthansohoc_full.js

import { chromium } from 'playwright';
import fs from 'fs-extra';
import path from 'path';

const BASE_URL = 'https://tracuuthansohoc.com/';
const DOWNLOAD_TEXT_DIR = '../../data/text/';
const DOWNLOAD_ATTACH_DIR = '../../data/text/attachments/';
const METADATA_PATH = '../../data/text/metadata_tracuuthansohoc_full.json';

async function crawl() {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();
  await page.goto(BASE_URL, { waitUntil: 'networkidle' });

  // Lấy tất cả link nội dung từ menu, footer, sidebar, bài viết nổi bật, chuyên mục, blog, FAQ...
  const allLinks = await page.$$eval('a', as =>
    as
      .map(a => ({ href: a.href, text: a.innerText.trim() }))
      .filter(l => l.href.startsWith('https://tracuuthansohoc.com/') && l.text.length > 0)
  );
  // Loại bỏ trùng lặp
  const uniqueLinks = Array.from(new Map(allLinks.map(l => [l.href, l])).values());
  console.log(`Tìm thấy ${uniqueLinks.length} link nội dung.`);

  const metadata = [];
  for (const { href, text } of uniqueLinks) {
    try {
      await page.goto(href, { waitUntil: 'networkidle' });
      const title = await page.title();
      // Lấy nội dung chính (ưu tiên .entry-content, .post-content, .content, .main-content)
      let content = await page.$eval('.entry-content', el => el.innerText).catch(async () => {
        return await page.$eval('.post-content', el => el.innerText).catch(async () => {
          return await page.$eval('.content', el => el.innerText).catch(async () => {
            return await page.$eval('.main-content', el => el.innerText).catch(() => '');
          });
        });
      });
      if (!content || content.length < 100) {
        console.log(`Bỏ qua (không có nội dung hoặc quá ngắn): ${title}`);
        continue;
      }
      // Lưu file text
      const safeTitle = title.replace(/[^a-zA-Z0-9\-_]/g, '_').slice(0, 50);
      const fileName = safeTitle + '.txt';
      const filePath = path.resolve(DOWNLOAD_TEXT_DIR, fileName);
      await fs.writeFile(filePath, content);
      // Tìm file đính kèm (pdf, doc, xls, jpg, png...)
      const attachLinks = await page.$$eval('a', as => as.filter(a => /\.(pdf|docx?|xlsx?|jpg|png)$/i.test(a.href)).map(a => a.href));
      const attachments = [];
      for (const attachUrl of attachLinks) {
        const attachName = safeTitle + '_' + path.basename(attachUrl);
        const attachPath = path.resolve(DOWNLOAD_ATTACH_DIR, attachName);
        try {
          const res = await fetch(attachUrl);
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const arrayBuffer = await res.arrayBuffer();
          await fs.writeFile(attachPath, Buffer.from(arrayBuffer));
          attachments.push({ url: attachUrl, file: attachName });
          console.log(`Đã lưu file đính kèm: ${attachPath}`);
        } catch (e) {
          console.log(`Lỗi tải file đính kèm ${attachUrl}:`, e.message);
        }
      }
      metadata.push({ title, url: href, file: fileName, attachments });
      console.log(`Đã lưu: ${filePath}`);
    } catch (e) {
      console.log(`Lỗi xử lý ${href}:`, e.message);
    }
  }
  await fs.writeJson(path.resolve(METADATA_PATH), metadata, { spaces: 2 });
  await browser.close();
  console.log('Hoàn thành!');
}

crawl().catch(console.error);
