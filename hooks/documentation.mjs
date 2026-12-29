import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { existsSync, lstatSync, readFileSync, readlinkSync, mkdirSync, writeFileSync, renameSync, unlinkSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';

const hash = value => createHash('sha256').update(value).digest('hex');
const defaults = JSON.parse(readFileSync(new URL('./rules.json', import.meta.url), 'utf8'));
const matches = (file, pattern) => {
  const expression = pattern.split('*').map(part => part.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('.*');
  return new RegExp('^' + expression + '$').test(file);
};
const category = (file, rules) => Object.entries(rules).find(([, patterns]) => patterns.some(pattern => matches(file, pattern)))?.[0];
const git = (cwd, args) => execFileSync('git', ['-C', cwd, ...args], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], maxBuffer: 32 * 1024 * 1024 });
const fingerprint = file => {
  let info;
  try { info = lstatSync(file); } catch (error) { if (error.code === 'ENOENT') return 'missing'; throw error; }
  if (info.isSymbolicLink()) return 'link:' + hash(readlinkSync(file));
  return info.isFile() ? hash(readFileSync(file)) : 'other';
};
const snapshot = (root, rules) => Object.fromEntries([...new Set(git(root, ['ls-files', '--cached', '--others', '--exclude-standard', '-z']).split('\0'))]
  .filter(file => file && category(file, rules)).sort().map(file => [file, fingerprint(path.join(root, file))]));
const message = categories => 'Wesentliche Projektänderungen wurden erkannt (' + categories.join(', ') + '). ' +
  'Prüfe mit dem vorhandenen project-documentation-Skill, ob die kanonischen Obsidian-Projektnotizen aktualisiert werden müssen. ' +
  'Berücksichtige bereits dokumentierte Änderungen, den Auftrag und die Vault-Berechtigungen. Melde offene Dokumentation bei fehlendem Zugriff oder unklarer Zuordnung.';

function run(host, phase, input) {
  const cwd = input.cwd || input.working_directory || input.workspaceRoot || input.workspace_root || input.workspace_roots?.[0] || process.env.CURSOR_PROJECT_DIR || process.env.GROK_WORKSPACE_ROOT || process.cwd();
  let root;
  try { root = git(cwd, ['rev-parse', '--show-toplevel']).trim(); }
  catch { return {}; } // Hooks also run outside Git repositories.
  if (input.stop_hook_active || input.loop_count > 0 || (input.status && input.status !== 'completed')) return {};
  const settings = path.join(root, '.obsidian-vault-assistant.json');
  const config = existsSync(settings) ? JSON.parse(readFileSync(settings, 'utf8')) : {};
  if (config.documentationHook === false) return {};
  const rules = config.rules || defaults;
  if (!rules || typeof rules !== 'object' || Object.values(rules).some(value => !Array.isArray(value) || value.some(pattern => typeof pattern !== 'string'))) throw new Error('Invalid documentation hook rules');
  const identity = input.session_id || input.sessionId || input.conversation_id || process.env.GROK_SESSION_ID;
  if (!identity) throw new Error('Host did not supply a session or conversation ID');
  const directory = path.join(tmpdir(), 'obsidian-doc-hooks-' + process.getuid());
  mkdirSync(directory, { mode: 0o700, recursive: true });
  const stat = lstatSync(directory);
  if (!stat.isDirectory() || stat.uid !== process.getuid() || (stat.mode & 0o077)) throw new Error('Unsafe hook state directory');
  const state = path.join(directory, hash(JSON.stringify([host, root, identity])) + '.json');
  if (phase === 'start') {
    const temporary = state + '.' + process.pid;
    writeFileSync(temporary, JSON.stringify(snapshot(root, rules)), { mode: 0o600 });
    renameSync(temporary, state);
    return {};
  }
  if (phase !== 'stop') throw new Error('Unknown hook phase: ' + phase);
  if (!existsSync(state)) return {};
  const previous = JSON.parse(readFileSync(state, 'utf8'));
  const current = snapshot(root, rules);
  unlinkSync(state);
  const categories = [...new Set([...Object.keys(previous), ...Object.keys(current)]
    .filter(file => previous[file] !== current[file]).map(file => category(file, rules)).filter(Boolean))].sort();
  if (!categories.length) return {};
  if (host === 'cursor' || host === 'grok') return { followup_message: message(categories) };
  return { decision: 'block', reason: message(categories) };
}

try {
  const input = JSON.parse(readFileSync(0, 'utf8'));
  process.stdout.write(JSON.stringify(run(process.argv[2], process.argv[3], input)) + '\n');
} catch (error) {
  process.stderr.write('Obsidian documentation hook: ' + error.message + '\n');
  process.exitCode = 1;
}
