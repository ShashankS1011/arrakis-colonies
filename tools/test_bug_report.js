// Unit tests for the /bug link builder: node tools/test_bug_report.js
const fs = require('fs')
const path = require('path')
const vm = require('vm')
const assert = require('assert')

const root = path.join(__dirname, '..', 'pack')
const source = path.join(__dirname, '..', 'server', 'kubejs', 'server_scripts', 'dune_bug.js')
const ctx = vm.createContext({ ServerEvents: { commandRegistry: () => {} } })
vm.runInContext(fs.readFileSync(source, 'utf8') +
  '\nthis.api = { bugClean, bugUrl, BUG_PACK_VERSION, BUG_MAX_URL, BUG_MAX_DESC }', ctx)
const { bugClean, bugUrl, BUG_PACK_VERSION, BUG_MAX_URL, BUG_MAX_DESC } = ctx.api
const copy = fs.readFileSync(path.join(root, 'kubejs', 'server_scripts', 'dune_bug.js'), 'utf8')
assert.strictEqual(copy, fs.readFileSync(source, 'utf8'), 'pack copy of dune_bug.js differs from server/kubejs')
const env = { mc: '1.21.1', neoforge: '21.1.268', dimension: 'dune:arrakis', dedicated: true }
const parse = url => new URL(url).searchParams

const toml = fs.readFileSync(path.join(root, 'pack.toml'), 'utf8')
assert.strictEqual(BUG_PACK_VERSION, /^version = "([^"]+)"/m.exec(toml)[1], 'pack version')

let p = parse(bugUrl('Worm stuck & "dead" #1 ?', env))
assert.strictEqual(p.get('title'), '[bug] Worm stuck & "dead" #1 ?')
assert.strictEqual(p.get('labels'), 'bug')
for (const s of ['Arrakis Colonies 0.1.0', 'NeoForge 21.1.268', 'dune:arrakis', 'Server: dedicated']) assert(p.get('body').includes(s), s)
assert(!p.get('body').includes('Position'), 'no position unless asked')
p = parse(bugUrl('x', Object.assign({}, env, { dedicated: false, position: '1 64 -3' })))
assert(p.get('body').includes('Server: singleplayer') && p.get('body').includes('Position: 1 64 -3'))

assert.strictEqual(bugClean('  \u00a7cred\u0007  text \ud83d\ude00 '), 'red text')
assert.strictEqual(bugClean('@everyone `x` <b>'), "(at)everyone 'x' (b)")
const dirty = bugClean('mail a.b@c.org ip 192.168.1.34:25565 id 123e4567-e89b-12d3-a456-426614174000 ' +
  'in C:\\Users\\John Doe\\mods\\a.jar and /home/bob/x and D:\\Dev\\server')
for (const s of ['a.b', 'c.org', '192.168', '123e4567', 'John', 'Doe', 'bob', 'Dev\\']) assert(!dirty.includes(s), s + ' in ' + dirty)
assert(bugClean('NeoForge 21.1.268 crashed').includes('21.1.268'), 'versions are kept')
assert.strictEqual(bugClean('a'.repeat(1000)).length, BUG_MAX_DESC)

const long = bugUrl(bugClean('\u6c99'.repeat(1000)), env)
assert(long.length <= BUG_MAX_URL, 'url length ' + long.length)
assert(parse(long).get('body').includes('Server: dedicated'), 'environment kept when shortened')
console.log('ok')
