import fs from 'fs';
import path from 'path';
import sharp from 'sharp';

const sourceDir = './source-images';
const menuDir = './public/img/menu';
const manifestPath = path.join(menuDir, 'manifest.json');

if (!fs.existsSync(menuDir)) {
  fs.mkdirSync(menuDir, { recursive: true });
}

async function processImages() {
  const files = fs.readdirSync(sourceDir).filter(f => /\.(jpg|jpeg|png|webp|svg)$/i.test(f));
  console.log(`Found ${files.length} source images to optimize.`);

  const manifest = fs.existsSync(manifestPath) ? JSON.parse(fs.readFileSync(manifestPath, 'utf8')) : {};

  for (const file of files) {
    const slug = path.basename(file, path.extname(file));
    const srcPath = path.join(sourceDir, file);
    const thumbPath = path.join(menuDir, `${slug}-320.webp`);
    const largePath = path.join(menuDir, `${slug}-800.webp`);

    try {
      // 320x320 center-cropped thumbnail
      await sharp(srcPath)
        .resize(320, 320, { fit: 'cover' })
        .webp({ quality: 80 })
        .toFile(thumbPath);

      // 800px wide webp
      await sharp(srcPath)
        .resize(800, null, { withoutEnlargement: true })
        .webp({ quality: 82 })
        .toFile(largePath);

      manifest[slug] = {
        thumb: `/img/menu/${slug}-320.webp`,
        large: `/img/menu/${slug}-800.webp`
      };
      console.log(`Optimized: ${slug}`);
    } catch (err) {
      console.error(`Error processing ${file}:`, err);
    }
  }

  fs.writeFileSync(manifestPath, JSON.stringify(manifest, null, 2));
  console.log('Manifest updated successfully.');
}

processImages();
