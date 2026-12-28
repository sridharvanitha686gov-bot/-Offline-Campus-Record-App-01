
const API_URL = 'http://127.0.0.1:8081';

const attendanceService = (() => {
  async function request(endpoint, options = {}) {
    const response = await fetch(`${API_URL}${endpoint}`, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers
      }
    });

    if (!response.ok) {
      throw new Error(
        `API Error: ${response.status} - ${await response.text()}`
      );
    }

    return response.json();
  }

  function mapRecord(record) {
    return {
      id: record.id,
      student: record.student,
      date: record.date,
      status: record.status,
      sync: 'Synced',
      group: record.group_name || '',
      subject: record.subject || '',
      notes: record.notes || ''
    };
  }

  return {
    async list() {
      const records = await request('/attendance');
      return records.map(mapRecord);
    },

    async add({ student, date, status, group, subject, notes }) {
      const response = await request('/attendance', {
        method: 'POST',
        body: JSON.stringify({
          student,
          date,
          status,
          group_name: group || null,
          subject: subject || null,
          notes: notes || null
        })
      });

      return mapRecord(response[0]);
    }
  };
})();
