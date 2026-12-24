import {$,element,icon,format} from '../utils.js';
import {state} from '../state.js';

export const pageSize=10;
function makeRow(row,edit,remove) {
  const li=element('li','','row');
  const person=element('div','','person');
  const initials=row.student_name.split(/\s+/).slice(0,2).map(word=>Array.from(word)[0]).join('').toUpperCase();
  const avatar=element('span',initials,'avatar');
  avatar.setAttribute('aria-hidden','true');
  const identity=element('div','');
  identity.append(element('strong',row.student_name),element('small',row.student_id));
  person.append(avatar,identity);
  const actions=element('div','','actions');
  for (const [label,fn] of [['Edit',edit],['Delete',remove]]) {
    const button=element('button','',label);
    button.title=label;
    button.setAttribute('aria-label',label+' '+row.student_name+' '+row.course);
    button.append(icon(label));
    button.onclick=()=>fn(row);
    actions.append(button);
  }
  li.append(person,element('span',row.course),element('span',format(row.date),'date'),
    element('span',row.status,'badge '+row.status),element('span',row.sync_status,'badge '+row.sync_status),actions);
  return li;
}
export function table(rows,hasRecords,edit,remove) {
  const n=rows.length;
  state.page=Math.max(0,Math.min(state.page,Math.ceil(n/pageSize)-1));
  const start=state.page*pageSize;
  $('records').replaceChildren(...rows.slice(start,start+pageSize).map(r=>makeRow(r,edit,remove)));
  $('count').textContent=n?(start+1)+'–'+Math.min(start+pageSize,n)+' of '+n+' records':'0 records';
  $('prev').disabled=!start;
  $('next').disabled=start+pageSize>=n;
  $('state').textContent=n?'':hasRecords?'No matches. Try clearing the filters.':'No records yet. Add attendance to get started.';
}
