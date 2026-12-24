import {$} from './utils.js';
import {state} from './state.js';
import {load} from './api.js';
import {header} from './components/header.js';
import {summary} from './components/summary.js';
import {bindFilters,clearFilters,filtered} from './components/filters.js';
import {table,pageSize} from './components/table.js';
import {dialogs} from './components/form-dialog.js';
import {toast} from './components/toast.js';

const {edit,confirmDelete}=dialogs(refresh);

function render() {
  header();
  if (!state.ready) return;
  summary(state.rows);
  table(filtered(state.rows),state.rows.length>0,edit,confirmDelete);
}

async function refresh(change) {
  const success=change?.deleted?'Deleted locally. Waiting to sync.':'Saved locally. Waiting to sync.';
  $('tools').inert=$('records').inert=true;
  for (const id of ['prev','next','add','retry']) $(id).disabled=true;
  $('state').textContent='Loading records…';
  try {
    Object.assign(state,await load(),{ready:true});
    if (change && !change.deleted) {
      clearFilters();
      state.page=Math.floor(state.rows.findIndex(r=>r.id===change.id)/pageSize);
    }
    render();
    toast(change?success:'');
    $('add').disabled=$('tools').inert=$('records').inert=false;
  } catch(e) {
    state.ready=false;
    state.pendingCount=null;
    header();
    $('stats').replaceChildren();
    $('records').replaceChildren();
    $('count').textContent='';
    $('state').textContent='Register unavailable.';
    toast((change?success+' ':'')+e.message,()=>refresh());
  } finally {
    $('retry').disabled=false;
  }
}

window.addEventListener('offline',header);
window.addEventListener('online',header);
$('prev').onclick=()=>{state.page--;render();};
$('next').onclick=()=>{state.page++;render();};
bindFilters(render);
header();
refresh();
