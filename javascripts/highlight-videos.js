(() => {
  // Delegation also handles pages loaded by Material's instant navigation.
  let opener;
  const stopVideo = (dialog) => {
    const video = dialog.querySelector('video');
    video.pause();
    video.removeAttribute('src');
    video.querySelector('track').removeAttribute('src');
    video.load();
  };
  document.addEventListener('click', (event) => {
    const button = event.target.closest('.pp-highlight-video');
    if (button) {
      const dialog = document.querySelector('.pp-video-dialog');
      if (!dialog) return;
      opener = button;
      dialog.querySelector('h2').textContent = button.dataset.title;
      const video = dialog.querySelector('video');
      video.setAttribute('aria-label', button.dataset.title);
      video.src = button.dataset.video;
      video.querySelector('track').src = button.dataset.captions;
      video.load();
      dialog.showModal();
      // Playback is user initiated; controls remain available if autoplay is blocked.
      video.play().catch(() => {});
      return;
    }
    if (event.target.matches('.pp-video-dialog')) event.target.close();
  });
  document.addEventListener('close', (event) => {
    if (!event.target.matches('.pp-video-dialog')) return;
    stopVideo(event.target);
    if (opener?.isConnected) opener.focus({ preventScroll: true });
  }, true);
  document.addEventListener('keydown', (event) => {
    const dialog = document.querySelector('.pp-video-dialog[open]');
    if (!dialog) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      dialog.close();
    }
  });
  // Stop media before Material swaps the current page content.
  if (typeof document$ !== 'undefined') document$.subscribe(() => {
    opener = undefined;
  });
})();
