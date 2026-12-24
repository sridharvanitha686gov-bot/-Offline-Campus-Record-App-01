const byId = id => document.getElementById(id);
const form = byId('entry');
const student = byId('student');
const date = byId('date');
const save = byId('save');
const feedback = byId('feedback');
const search = byId('search');
const filter = byId('filter');
const state = byId('state');
const retry = byId('retry');
const records = byId('records');
const today = new Date();
date.valueAsNumber = Date.UTC(today.getFullYear(), today.getMonth(), today.getDate());
const formatter = new Intl.DateTimeFormat('en', {dateStyle:'medium', timeZone:'UTC'});
const samples = byId('samples');
const attendance = byId('attendance');
const clearFilters = byId('clear');
const connection = byId('connection');
let rows = [];
function updateConnectionStatus() {
  const online = navigator.onLine;
  connection.textContent = online ? 'Online' : 'Offline';
  connection.className = online ? 'online' : 'offline';
}

function resetFilters() {
  search.value = filter.value = attendance.value = '';
  render();
}

function span(value, className) {
  const element = document.createElement('span');
  element.className = className;
  element.textContent = value;
  return element;
}

function render() {
  const query = search.value.trim().toLowerCase();
  const included = rows.filter(row => samples.checked || !row.sample);
  for (const label of ['Present', 'Absent', 'Pending', 'Synced']) {
    byId(label).textContent = included.filter(row => row.status === label || row.sync === label).length;
  }
  clearFilters.hidden = !(query || filter.value || attendance.value);
  const visible = included.filter(row => (!attendance.value || row.status === attendance.value) &&
    [row.student, row.group, row.subject, row.notes].some(value => value?.toLowerCase().includes(query)) &&
    (!filter.value || row.sync === filter.value));
  byId('count').textContent = visible.length;
  state.replaceChildren();
  if (!included.length) {
    state.append(span('No attendance records yet', 'empty'), 'Save your first entry to see it here.');
  } else if (!visible.length) {
    state.textContent = 'No matches. Try another student or clear the filters.';
  }
  records.replaceChildren(...visible.map(row => {
    const item = document.createElement('li');
    const person = span(row.student, 'person');
    person.append(span(formatter.format(new Date(row.date)), 'day'));
    if (row.sample) person.lastChild.append(' · Sample');
    const course = [row.group, row.subject].filter(Boolean).join(' · ');
    if (course) person.append(span(course, 'course'));
    if (row.notes) person.append(span('Note — ' + row.notes, 'remark'));
    const initials = row.student.split(/\s+/).slice(0,2).map(word => Array.from(word)[0]).join('').toUpperCase();
    const avatar = span(initials, 'avatar');
    avatar.setAttribute('aria-hidden', 'true');
    item.append(avatar, person, span(row.status, row.status), span(row.sync, row.sync));
    return item;
  }));
}

async function load() {
  retry.hidden = true;
  attendance.disabled = samples.disabled = save.disabled = search.disabled = filter.disabled = true;
  state.textContent = 'Loading attendance records…';
  try {
    rows = await attendanceService.list();
    render();
    attendance.disabled = samples.disabled = save.disabled = search.disabled = filter.disabled = false;
  } catch {
    state.textContent = 'Could not load records. Ensure the database API is running, then retry.';
    retry.hidden = false;
  }
}

form.oninput = () => feedback.textContent = '';
form.onsubmit = async event => {
  event.preventDefault();
  const entry = {student: student.value.trim(), date: date.value, status: form.elements.status.value,
    group: byId('group').value.trim(), subject: byId('subject').value.trim(), notes: byId('notes').value.trim()};
  save.disabled = true;
  save.textContent = 'Saving…';
  feedback.textContent = '';
  try {
    const record = await attendanceService.add(entry);
    rows.unshift(record);
    form.reset();
    date.value = entry.date;
    attendance.value = search.value = filter.value = '';
    render();
    feedback.className = '';
    feedback.textContent = 'Attendance saved to the database.';
    student.focus();
  } catch (error) {
    feedback.className = 'error';
    feedback.textContent = error instanceof TypeError
      ? 'Could not connect to the database API. Ensure it is running and try again.'
      : error instanceof Error ? error.message : 'Could not save to the database.';
  } finally {
    save.disabled = false;
    save.textContent = 'Save attendance';
  }
};
retry.onclick = load;
clearFilters.onclick = resetFilters;
samples.onchange = attendance.onchange = search.oninput = filter.onchange = render;
window.addEventListener('online', updateConnectionStatus);
window.addEventListener('offline', updateConnectionStatus);
updateConnectionStatus();
load();




