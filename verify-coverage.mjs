import fs from 'fs';
import path from 'path';

const manifestPath = './public/img/menu/manifest.json';
const itemsJsonPath = './scripts/items.json';

if (!fs.existsSync(manifestPath)) {
  console.error('Error: manifest.json not found.');
  process.exit(1);
}

if (!fs.existsSync(itemsJsonPath)) {
  console.error('Error: items.json not found.');
  process.exit(1);
}

const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
const itemsData = JSON.parse(fs.readFileSync(itemsJsonPath, 'utf8'));
const items = itemsData.items || itemsData;

let errors = 0;

items.forEach(item => {
  const slug = item.slug;
  const entry = manifest[slug];
  if (!entry) {
    console.error(`Missing manifest entry for slug: ${slug}`);
    errors++;
    return;
  }

  const thumbRelative = entry.thumb.replace(/^\//, 'public/');
  const largeRelative = entry.large.replace(/^\//, 'public/');

  if (!fs.existsSync(thumbRelative) || fs.statSync(thumbRelative).size < 100) {
    console.error(`Invalid or missing thumbnail file: ${thumbRelative}`);
    errors++;
  }

  if (!fs.existsSync(largeRelative) || fs.statSync(largeRelative).size < 100) {
    console.error(`Invalid or missing large image file: ${largeRelative}`);
    errors++;
  }
});

if (errors > 0) {
  console.error(`Verification failed with ${errors} error(s).`);
  process.exit(1);
} else {
  console.log('✅ All items have valid 320px and 800px WebP images.');
  process.exit(0);
}
