{
  // The app sketch: a click on a document in the sidebar opens it; the whiteboard's cards can be dragged.
  const mainArea = document.getElementById('main');
  const crumb = document.getElementById('crumb');
  const docButtons = [...document.querySelectorAll('.doc[data-doc]')];
  const kinds = { welcome: 'page', reading: 'database', garden: 'whiteboard' };
  const openDocument = (button) => {
    const name = button.dataset.doc;
    for (const other of docButtons) other.setAttribute('aria-current', String(other === button));
    for (const view of document.querySelectorAll('.view')) view.classList.toggle('on', view.dataset.view === name);
    mainArea.dataset.kind = kinds[name];
    crumb.replaceChildren(button.querySelector('.ic').cloneNode(true), document.createTextNode(button.lastChild.textContent.trim()));
  };
  for (const button of docButtons) button.addEventListener('click', () => openDocument(button));

  const board = document.getElementById('board');
  for (const card of board.querySelectorAll('.card')) {
    card.addEventListener('pointerdown', (event) => {
      const boardBox = board.getBoundingClientRect();
      const cardBox = card.getBoundingClientRect();
      const grabX = event.clientX - cardBox.left;
      const grabY = event.clientY - cardBox.top;
      card.setPointerCapture(event.pointerId);
      card.classList.add('drag');
      const follow = (move) => {
        // The card stays inside the board, clear of the title and the toolbar.
        const left = Math.min(Math.max(move.clientX - boardBox.left - grabX, 8), boardBox.width - cardBox.width - 8);
        const top = Math.min(Math.max(move.clientY - boardBox.top - grabY, 44), boardBox.height - cardBox.height - 64);
        card.style.left = left + 'px';
        card.style.top = top + 'px';
      };
      const drop = () => {
        card.classList.remove('drag');
        card.removeEventListener('pointermove', follow);
        card.removeEventListener('pointerup', drop);
        card.removeEventListener('pointercancel', drop);
      };
      card.addEventListener('pointermove', follow);
      card.addEventListener('pointerup', drop);
      card.addEventListener('pointercancel', drop);
    });
  }
}
