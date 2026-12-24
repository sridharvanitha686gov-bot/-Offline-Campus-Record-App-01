import {$,element,icon} from '../utils.js';
import {state} from '../state.js';

export function summary(rows) {
  const metrics=['Total records','Present','Absent','Late','Pending sync'];
  $('stats').replaceChildren(...metrics.map(name=>{
    const card=element('div','','metric '+name.split(' ')[0]);
    const count=name==='Total records'?rows.length:name==='Pending sync'?state.pendingCount:
      rows.filter(r=>r.status===name).length;
    card.append(icon(name),element('span',name),element('strong',count));
    return card;
  }));
}
