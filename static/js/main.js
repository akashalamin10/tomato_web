// SAGE-Tomato — UI Enhancements
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.gate-fill,.prob-fill,.scs-meter-fill').forEach(el => {
    const t = el.style.width; el.style.width='0%';
    setTimeout(()=>{ el.style.width=t; },100);
  });
});
