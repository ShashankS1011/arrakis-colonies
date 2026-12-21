// In-game bug reports. /bug <what happened> answers with a clickable link to a prefilled GitHub issue
// that the player reviews and submits with their own account: the pack holds no token.
// /bug coords <what happened> also adds the player's position.
// Reports are public: never add the player name, UUID, address or logs to the link.
const BUG_NEW_ISSUE = 'https://github.com/benjibossk/arrakis-colonies/issues/new'
const BUG_DISCORD = 'https://discord.gg/n4HpGjGFJe'
const BUG_PACK_VERSION = '0.1.0' // same as pack/pack.toml (checked by tools/test_bug_report.js)
const BUG_MAX_DESC = 400
const BUG_MAX_URL = 4000

// Removes what should not end up on a public page if a player types it, and what would break the link.
function bugClean(text) {
  return String(text)
    .replace(/§./g, '')
    .replace(/[\u0000-\u001f\u007f-\u009f\ud800-\udfff]/g, ' ')
    .replace(/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/g, '[email removed]')
    .replace(/\b(\d{1,3}\.){3}\d{1,3}(:\d+)?\b/g, '[address removed]')
    .replace(/\b[0-9a-f]{8}-?[0-9a-f]{4}-?[0-9a-f]{4}-?[0-9a-f]{4}-?[0-9a-f]{12}\b/gi, '[id removed]')
    .replace(/([A-Za-z]:)?[\\\/](Users|home)[\\\/][^\\\/:*?"<>|]+/g, '[path removed]')
    .replace(/\b[A-Za-z]:\\\S*/g, '[path removed]')
    .replace(/(\[path removed\])\S+/g, '$1')
    .replace(/@/g, '(at)')
    .replace(/`/g, "'")
    .replace(/</g, '(')
    .replace(/>/g, ')')
    .replace(/\s+/g, ' ')
    .trim()
    .substring(0, BUG_MAX_DESC)
}

// env: {mc, neoforge, dimension, dedicated, position (optional)}
function bugUrl(description, env) {
  let desc = description
  let url = ''
  do {
    const title = '[bug] ' + (desc.length > 70 ? desc.substring(0, 70) + '...' : desc)
    const body = [
      '### What happened', desc, '',
      '### How to reproduce', '', '',
      '### Environment',
      '- Pack: Arrakis Colonies ' + BUG_PACK_VERSION,
      '- Minecraft ' + env.mc + ', NeoForge ' + env.neoforge,
      '- Dimension: ' + env.dimension,
      '- Server: ' + (env.dedicated ? 'dedicated' : 'singleplayer')
    ]
    if (env.position) body.push('- Position: ' + env.position)
    body.push('', '_Prefilled in game with /bug._')
    url = BUG_NEW_ISSUE + '?labels=bug&title=' + encodeURIComponent(title) + '&body=' + encodeURIComponent(body.join('\n'))
    desc = desc.substring(0, desc.length - 20)
  } while (url.length > BUG_MAX_URL)
  return url
}

function bugReport(player, text, withPosition) {
  const desc = bugClean(text)
  if (!desc) {
    player.tell(TR('bug.usage').color('yellow'))
    return 0
  }
  const url = bugUrl(desc, {
    mc: Platform.getMcVersion(),
    neoforge: Platform.getInfo('neoforge').getVersion(),
    dimension: String(player.level.dimension),
    dedicated: !Platform.isClientEnvironment(), // singleplayer runs inside the client
    position: withPosition ? Math.floor(player.x) + ' ' + Math.floor(player.y) + ' ' + Math.floor(player.z) : null
  })
  player.tell(TR('bug.public').color('yellow'))
  player.tell(TR('bug.link').color('aqua').underlined(true).clickOpenUrl(url).hover(TR('bug.hover')))
  player.tell(TR('bug.discord').color('gray').clickOpenUrl(BUG_DISCORD).hover(TR('bug.hover')))
  return 1
}

ServerEvents.commandRegistry(e => {
  const { commands: C, arguments: A } = e
  const usage = c => {
    c.source.sendSystemMessage(TR('bug.usage').color('yellow'))
    return 1
  }
  const description = withPosition => C.argument('description', A.GREEDY_STRING.create(e))
    .executes(c => bugReport(c.source.playerOrException, A.GREEDY_STRING.getResult(c, 'description'), withPosition))
  e.register(C.literal('bug')
    .executes(usage)
    .then(C.literal('coords').executes(usage).then(description(true)))
    .then(description(false)))
})
