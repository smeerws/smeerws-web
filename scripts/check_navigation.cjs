/* Behaviour checks for the progressive mobile menu; no browser dependencies. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

function setup(available = true) {
  const events = {};
  const classes = new Set();
  const attributes = new Map([['aria-expanded', 'false']]);
  const icon = { textContent: '+' };
  const button = {
    hidden: true, focused: false,
    getAttribute: key => attributes.get(key),
    setAttribute: (key, value) => attributes.set(key, value),
    querySelector: () => icon,
    addEventListener: (type, fn) => { events['button:' + type] = fn; },
    focus() { this.focused = true; },
  };
  const nav = {
    classList: {
      toggle(name, on) { on ? classes.add(name) : classes.delete(name); },
      remove(name) { classes.delete(name); },
    },
    addEventListener: (type, fn) => { events['nav:' + type] = fn; },
  };
  const document = {
    documentElement: { classList: { add() {} } },
    querySelector: selector => available ? (selector === '.menu-toggle' ? button : nav) : null,
    addEventListener: (type, fn) => { events['document:' + type] = fn; },
  };
  const window = {
    matchMedia: () => ({ addEventListener: (type, fn) => { events['media:' + type] = fn; } }),
  };
  const source = fs.readFileSync(path.join(__dirname, '../website/assets/site.js'), 'utf8');
  vm.runInNewContext(source, { document, window });
  return { events, classes, attributes, button, icon };
}

const menu = setup();
assert.equal(menu.button.hidden, false);
menu.events['button:click']();
assert.equal(menu.attributes.get('aria-expanded'), 'true');
assert(menu.classes.has('is-open'));
menu.events['button:click']();
assert.equal(menu.attributes.get('aria-expanded'), 'false');
menu.events['button:click']();
menu.events['document:keydown']({ key: 'Escape' });
assert.equal(menu.attributes.get('aria-expanded'), 'false');
assert.equal(menu.button.focused, true);
menu.events['button:click']();
menu.events['nav:click']({ target: { closest: () => ({}) } });
assert(!menu.classes.has('is-open'));
menu.events['button:click']();
menu.events['media:change']();
assert.equal(menu.attributes.get('aria-expanded'), 'false');
assert.equal(menu.icon.textContent, '+');
assert.doesNotThrow(() => setup(false));
console.log('PASS: menu toggle, Escape/focus, link navigation, breakpoint reset, missing markup.');
