
/* Layers of a secure workload. Without JavaScript every layer is shown. */
document.querySelectorAll('.layers').forEach(box => {
  const stops = Array.from(box.querySelectorAll('.stop'));
  const panels = Array.from(box.querySelectorAll('.layer'));
  function show(index, focus) {
    stops.forEach((stop, i) => {
      stop.setAttribute('aria-selected', String(i === index));
      stop.tabIndex = i === index ? 0 : -1;
      stop.classList.toggle('past', i < index);
      panels[i].hidden = i !== index;
    });
    box.querySelector('.stops').style.setProperty('--at', `${index * 100 / (stops.length - 1)}%`);
    if (focus) stops[index].focus();
  }
  stops.forEach((stop, i) => {
    stop.addEventListener('click', () => show(i));
    stop.addEventListener('keydown', event => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[event.key];
      if (step) { event.preventDefault(); show((i + step + stops.length) % stops.length, true); }
    });
  });
  show(0);
});
