// The Chrome or Chromium of this computer, for the programs here that open pages in it.
import fs from 'node:fs';
import path from 'node:path';

const names = ['google-chrome-stable', 'google-chrome', 'chromium', 'chromium-browser'], folders = process.env.PATH.split(path.delimiter);
const mac = ['Google Chrome', 'Chromium'].map(n => `/Applications/${n}.app/Contents/MacOS/${n}`);
export const browser = [...names.flatMap(n => folders.map(d => path.join(d, n))), ...mac].find(f => fs.existsSync(f));
if (!browser) { console.error('This program needs Google Chrome or Chromium.'); process.exit(2); }
