const { spawnSync } = require('node:child_process');
const result = spawnSync(process.platform === 'win32' ? 'py' : 'python3', ['studio/verify.py'], { stdio: 'inherit' });
process.exit(result.status ?? 1);
