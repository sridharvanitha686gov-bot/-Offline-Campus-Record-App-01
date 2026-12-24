import {$} from '../utils.js';
import {state} from '../state.js';

export function header() {
  const count=state.pendingCount ?? '—';
  $('today').textContent=new Date().toLocaleDateString('en-US',{dateStyle:'full'});
  $('connection').textContent=navigator.onLine?'Online':'Offline';
  $('connection').classList.toggle('off',!navigator.onLine);
  $('offline').hidden=navigator.onLine;
  $('pending').textContent=count+' pending';
  $('last').textContent='Supabase not connected';
  $('sync').disabled=true;
}
