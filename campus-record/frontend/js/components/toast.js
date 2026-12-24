import {$} from '../utils.js';
let timer;
export function toast(text, retry=null) {
  clearTimeout(timer);
  $('message').textContent=text;
  $('notice').classList.toggle('error',!!retry);
  $('retry').hidden=!retry;
  $('retry').onclick=retry;
  if (!retry) timer=setTimeout(()=>$('message').textContent='',5000);
}
