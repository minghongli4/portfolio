document.querySelectorAll('[data-year]').forEach(el=>el.textContent=new Date().getFullYear());
const filters=document.querySelectorAll('[data-filter]');
filters.forEach(button=>button.addEventListener('click',()=>{
  filters.forEach(item=>{const selected=item===button;item.classList.toggle('active',selected);item.setAttribute('aria-pressed',String(selected));});
  let count=0;
  document.querySelectorAll('.more-grid .project-card').forEach(card=>{card.hidden=button.dataset.filter!=='all'&&card.dataset.category!==button.dataset.filter;if(!card.hidden)count++;});
  document.getElementById('filter-status').textContent=`Showing ${count} projects.`;
}));
