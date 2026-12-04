{
  // The site follows the visitor's system: the window drawn in the first
  // screen (macOS or GTK buttons), the download buttons and the shortcut
  // key. The download buttons get the file of the latest release for that
  // system; on any other system (Windows, a phone) they lead to the
  // download section, which says what exists.
  const userAgent = navigator.userAgent;
  const isLinux = /Linux/.test(userAgent) && !/Android/.test(userAgent);
  const isMac = /Macintosh|Mac OS X/.test(userAgent) && !/iPhone|iPad/.test(userAgent);
  const detected = isLinux ? 'linux' : isMac ? 'macos' : 'other';

  const heroButton = document.getElementById('dl-main');
  const navButton = document.getElementById('dl-nav');
  const files = { macos: document.getElementById('dl-mac'), linux: document.getElementById('dl-linux') };
  const cards = { macos: document.getElementById('dl-card-mac'), linux: document.getElementById('dl-card-linux') };

  const showSystem = (system) => {
    document.getElementById('win').dataset.os = system === 'linux' ? 'linux' : 'mac';
    for (const key of document.querySelectorAll('kbd.mod')) key.textContent = system === 'linux' ? 'Ctrl' : '⌘';
    // In the download section, the visitor's system comes first, as the
    // main action; the other stays there for another computer.
    for (const name of ['macos', 'linux']) files[name].classList.toggle('pri', name === system);
    if (system === 'other') {
      heroButton.textContent = 'Download';
      heroButton.href = navButton.href = '#download';
      return;
    }
    heroButton.textContent = system === 'linux' ? 'Download for Linux' : 'Download for macOS';
    heroButton.href = navButton.href = files[system].href;
    cards[system].parentElement.prepend(cards[system]);
  };

  // #linux or #macos in the address shows the site as on that system, to
  // review both; it applies as soon as it is typed, with no reload, and
  // stays while the menu's links (#features…) change the address.
  let shown = null;
  const showForAddress = () => {
    const forced = location.hash.slice(1);
    const system = forced === 'linux' || forced === 'macos' ? forced : shown ?? detected;
    if (system !== shown) showSystem(system);
    shown = system;
  };
  window.addEventListener('hashchange', showForAddress);
  showForAddress();
}
