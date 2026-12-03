const assert = require('node:assert/strict');
const fs = require('node:fs');
const readme = fs.readFileSync('README.md', 'utf8');
const images = [...readme.matchAll(/!\[([^\]]+)\]\((assets\/[^)]+)\)/g)];
assert.equal(images.length, 4);
for (const [, alt, path] of images) {
  assert.ok(alt.trim());
  const svg = fs.readFileSync(path, 'utf8');
  assert.match(svg, /viewBox=/);
  assert.doesNotMatch(svg, /<script|onload=|(?:href|src)="https?:/i);
}
assert.match(readme, /Second Class Honors/);
assert.doesNotMatch(readme, /3\.54|learn-git-with-pathy/);
console.log('Verified profile artwork, text alternatives, education and portfolio links.');
