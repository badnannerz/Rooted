/* Direct cabinet entry; no account/session data passed across origins. */
(() => {
  'use strict';
  const routes = Object.freeze({
    '#arcade-banana': ['Banana Blitz', () => climbTitleScreen40()],
    '#arcade-blade': ['Blade & Step', () => duelTitle46()],
    '#arcade-pickle': ['Pickle Pop', () => pickleTitle55()],
    '#arcade-scripture': ['Scripture Arcade', () => arcadeHome31()]
  });
  const hash = location.hash;
  if (!Object.prototype.hasOwnProperty.call(routes, hash)) return;
  const [title, launch] = routes[hash];
  const html = document.documentElement;
  const overlay = document.getElementById('overlay');
  const panel = document.getElementById('panel');
  const returnURL = 'https://chimpn.fly.dev/?open=games';
  let leaving = false;
  function exitArcade() {
    if (leaving) return;
    leaving = true;
    location.replace(returnURL);
  }
  function decorate() {
    const closeButton = document.getElementById('closeModal');
    if (closeButton) {
      closeButton.setAttribute('aria-label', 'Return to Kintroop Games');
      closeButton.title = 'Return to Kintroop Games';
    }
    const bananaBack = document.getElementById('climbBack40');
    if (bananaBack) {
      if (bananaBack.textContent !== 'Back to Kintroop Games') bananaBack.textContent = 'Back to Kintroop Games';
      bananaBack.onclick = exitArcade;
    }
    const roomButton = document.getElementById('arcExit31');
    if (roomButton && roomButton.textContent !== 'Back to Kintroop Games') roomButton.textContent = 'Back to Kintroop Games';
  }
  function showFallback() {
    html.dataset.directArcade = 'ready';
    const link = document.createElement('a');
    link.href = returnURL;
    link.textContent = 'Return to Kintroop Games';
    link.className = 'direct-arcade-error';
    document.body.append(link);
  }
  try {
    if (!overlay || !panel) throw Error('Arcade panel unavailable');
    document.title = title;
    // The normal cabinet close path still runs its own game cleanup.
    // The hidden overlay observer catches keyboard, controller and button exits.
    launch();
    if (overlay.hidden) throw Error('Cabinet did not open');
    decorate();
    new MutationObserver(decorate).observe(panel, {childList:true, subtree:true});
    new MutationObserver(() => {
      if (overlay.hidden) queueMicrotask(() => {
        if (overlay.hidden) exitArcade();
      });
    }).observe(overlay, {attributes:true, attributeFilter:['hidden']});
    html.dataset.directArcade = 'ready';
    panel.setAttribute('aria-label', title);
  } catch (error) {
    console.error('Direct arcade could not launch', error);
    if (overlay) overlay.hidden = true;
    showFallback();
  }
})();
