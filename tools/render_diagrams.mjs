// Render trusted public Mermaid sources with a separately installed CLI.
// No application infrastructure, private repositories or external images are used.
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const temporary = mkdtempSync(join(tmpdir(), 'kalru-diagrams-'));
const manifest = JSON.parse(readFileSync(join(root, 'tools/diagrams.json'), 'utf8'));
const cli = process.env.MMDC || 'mmdc';
const puppeteer = { args: ['--no-sandbox', '--disable-setuid-sandbox'] };
if (process.env.CHROME_BIN) puppeteer.executablePath = process.env.CHROME_BIN;
const browserConfig = join(temporary, 'puppeteer.json');
writeFileSync(browserConfig, JSON.stringify(puppeteer));

for (const theme of ['light', 'dark']) {
  const dark = theme === 'dark';
  const background = dark ? '#101827' : '#ffffff';
  const config = join(temporary, `config-${theme}.json`);
  writeFileSync(config, JSON.stringify({
    theme: 'base',
    securityLevel: 'strict',
    htmlLabels: false,
    themeVariables: {
      fontFamily: 'Arial, Helvetica, sans-serif', fontSize: '16px', background,
      primaryColor: dark ? '#203a56' : '#eaf3fc',
      primaryTextColor: dark ? '#f3f7fc' : '#142c44',
      primaryBorderColor: dark ? '#81b7ed' : '#487da9',
      secondaryColor: dark ? '#203d36' : '#edf7f2',
      tertiaryColor: dark ? '#252f43' : '#f5f8fc',
      lineColor: dark ? '#a1bdd8' : '#54718c',
      textColor: dark ? '#f3f7fc' : '#142c44',
      clusterBkg: dark ? '#162234' : '#f7f9fc',
      clusterBorder: dark ? '#647e9b' : '#b2c4d5',
      edgeLabelBackground: background,
      actorBkg: dark ? '#203a56' : '#eaf3fc',
      actorTextColor: dark ? '#f3f7fc' : '#142c44',
      signalTextColor: dark ? '#f3f7fc' : '#142c44',
      signalColor: dark ? '#a1bdd8' : '#54718c',
      noteBkgColor: dark ? '#25394b' : '#f0f6fc',
      noteTextColor: dark ? '#f3f7fc' : '#142c44',
    },
    flowchart: { htmlLabels: false, curve: 'basis', nodeSpacing: 35, rankSpacing: 55 },
    sequence: { useMaxWidth: true, wrap: true },
  }));
  for (const entry of manifest) {
    const name = entry.source.split('/').at(-1).replace('.mmd', '');
    const output = join(temporary, `${name}-${theme}.svg`);
    const args = ['-i', join(root, entry.source), '-o', output, '-c', config,
                  '-p', browserConfig, '-b', background, '-w', '2000', '-q'];
    execFileSync(cli, args, { stdio: 'pipe', timeout: 60000 });
    const svg = readFileSync(output, 'utf8');
    if (!svg.includes('<svg') || /Syntax error in text|Parse error on line|<foreignObject|<script[ >]/.test(svg)) {
      throw new Error(`Invalid diagram: ${entry.source} (${theme})`);
    }
    if (name === 'system-architecture' && process.argv.includes('--preview')) {
      const preview = output.replace('.svg', '.png');
      execFileSync(cli, [...args.slice(0, 3), preview, ...args.slice(4)],
                   { stdio: 'pipe', timeout: 60000 });
    }
    console.log(`PASS ${name} (${theme})`);
  }
}
console.log(`Rendered files: ${temporary}`);
