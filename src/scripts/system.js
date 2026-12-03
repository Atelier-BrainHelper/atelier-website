{
  const win = document.getElementById('win');
  const main = document.getElementById('dl-main');
  const macButton = document.getElementById('os-mac');
  const linuxButton = document.getElementById('os-linux');
  // The window drawing, the download button and the shortcut key follow the visitor's system.
  const showSystem = (system) => {
    win.dataset.os = system;
    main.textContent = system === 'linux' ? 'Download for Linux' : 'Download for macOS';
    for (const key of document.querySelectorAll('kbd.mod')) key.textContent = system === 'linux' ? 'Ctrl' : '⌘';
    macButton.setAttribute('aria-pressed', String(system === 'mac'));
    linuxButton.setAttribute('aria-pressed', String(system === 'linux'));
  };
  macButton.addEventListener('click', () => showSystem('mac'));
  linuxButton.addEventListener('click', () => showSystem('linux'));
  const isLinux = /Linux/.test(navigator.userAgent) && !/Android/.test(navigator.userAgent);
  // #linux or #macos in the address forces a system, to review both drawings.
  const forced = location.hash.slice(1);
  showSystem(forced === 'linux' || (isLinux && forced !== 'macos') ? 'linux' : 'mac');
}
