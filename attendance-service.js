// Temporary browser-only adapter. Replace list and add when the API is ready.
const attendanceService = (() => {
  const key = 'campus.attendance.preview.v1';
  // Display-only fixtures, never written to the user's record store.
  const samples = [
    ['Ananya Rao', 'Present', 'Synced'],
    ['Arjun Kumar', 'Absent', 'Pending'],
    ['Meera Shah', 'Present', 'Pending'],
    ['Kabir Singh', 'Present', 'Synced'],
    ['Sara Joseph', 'Absent', 'Synced'],
    ['Vikram Das', 'Present', 'Pending']
  ].map(([student, status, sync], i) => {
    const now = new Date();
    const day = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate() - Math.floor(i / 3));
    const group = i < 3 ? 'BSc CS · A' : 'BSc CS · B';
    const subject = i < 3 ? 'Data Structures' : 'Database Systems';
    const notes = i === 1 ? 'Leave requested' : i === 4 ? 'Follow up next session' : '';
    return {student, status, sync, group, subject, notes, date: new Date(day).toISOString().slice(0, 10), sample: true};
  });
  function read() {
    const rows = JSON.parse(localStorage.getItem(key) ?? '[]');
    if (!Array.isArray(rows) || !rows.every(row =>
      typeof row.student === 'string' && typeof row.date === 'string' &&
      ['Present','Absent'].includes(row.status) && ['Pending','Synced'].includes(row.sync)
    )) throw new Error('Invalid attendance data');
    return rows;
  }
  return {
    async list() {
      await new Promise(resolve => setTimeout(resolve, 200));
      return [...read(), ...samples];
    },
    async add({student, date, status, group, subject, notes}) {
      const record = {student, date, status, group, subject, notes, sync: 'Pending'};
      localStorage.setItem(key, JSON.stringify([record, ...read()]));
      return record;
    }
  };
})();


