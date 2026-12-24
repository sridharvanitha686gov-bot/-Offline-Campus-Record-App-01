import {$} from '../utils.js';
import {state} from '../state.js';
const keys=['search','day','course','attendance','filter'];

export function clearFilters() {
  keys.forEach(id=>$(id).value='');
  state.page=0;
}
export function bindFilters(render) {
  for (const id of keys) $(id).oninput=()=>{state.page=0;render();};
  $('clear').onclick=()=>{clearFilters();render();};
}
export function filtered(rows) {
  const course=$('course'), selected=course.value;
  const classes=[...new Set(rows.map(r=>r.course))].sort();
  course.replaceChildren(new Option('Class / Subject',''),...classes.map(c=>new Option(c,c)));
  if (classes.includes(selected)) course.value=selected;
  const query=$('search').value.trim().toLowerCase();
  return rows.filter(r=>[r.student_name,r.student_id].some(v=>v.toLowerCase().includes(query)) &&
    (!$('day').value || r.date===$('day').value) && (!course.value || r.course===course.value) &&
    (!$('attendance').value || r.status===$('attendance').value) && (!$('filter').value || r.sync_status===$('filter').value));
}