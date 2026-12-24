import {$,isoDay,format} from '../utils.js';
import {save,remove} from '../api.js';

const keys=['student_id','student_name','course_name','date'];
const form=$('entry');

export function dialogs(refresh) {
  $('editor').oncancel=e=>{if ($('save').disabled) e.preventDefault();};
  $('confirmDelete').oncancel=e=>{if ($('remove').disabled) e.preventDefault();};
  function edit(row) {
    form.reset();
    $('title').textContent=row?'Edit attendance':'Add attendance';
    $('feedback').replaceChildren();
    $('student_id').value=row?.student_id ?? '';
    $('student_name').value=row?.student_name ?? '';
    $('course_name').value=row?.course ?? '';
    $('date').value=row?.date ?? isoDay();
    form.elements.status.value=row?.status ?? 'Present';
    keys.forEach(id=>$(id).removeAttribute('aria-invalid'));
    $('editor').showModal();
    $('student_id').focus();
    form.onsubmit=async event=>{
      event.preventDefault();
      for (const id of keys) {
        const input=$(id);
        if (!input.value.trim() || !input.validity.valid) {
          input.setAttribute('aria-invalid','true');
          $('feedback').textContent='Enter a valid '+input.labels[0].textContent.trim().toLowerCase()+'.';
          input.focus();
          return;
        }
      }
      const data={student_id:$('student_id').value.trim(),student_name:$('student_name').value.trim(),
        course:$('course_name').value.trim(),date:$('date').value,status:form.elements.status.value};
      form.inert=$('save').disabled=true;
      $('save').textContent='Saving…';
      try {
        const result=await save(data,row);
        $('editor').close();
        refresh(result);
      } catch(e) { $('feedback').textContent=e.message; }
      finally { form.inert=$('save').disabled=false; $('save').textContent='Save'; }
    };
  }
  function confirmDelete(row) {
    $('target').textContent=row.student_name+' ('+row.student_id+') · '+row.course+' · '+format(row.date);
    $('deleteError').replaceChildren();
    $('confirmDelete').showModal();
    $('remove').onclick=async()=>{
      $('keep').disabled=$('remove').disabled=true; $('remove').textContent='Deleting…';
      try {
        const result=await remove(row);
        $('confirmDelete').close();
        refresh(result);
      } catch(e) { $('deleteError').textContent=e.message; }
      finally { $('keep').disabled=$('remove').disabled=false; $('remove').textContent='Delete record'; }
    };
  }
  form.oninput=e=>{e.target.removeAttribute('aria-invalid');$('feedback').replaceChildren();};
  $('add').onclick=()=>edit();
  $('cancel').onclick=()=>$('editor').close();
  $('keep').onclick=()=>$('confirmDelete').close();
  return {edit,confirmDelete};
}