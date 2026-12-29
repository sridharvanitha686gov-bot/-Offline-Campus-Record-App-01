
const API_URL = 'http://54.253.45.241';

const DB_NAME = 'CampusAttendanceDB';
const STORE_NAME = 'attendance';

const attendanceService = (() => {
  let dbPromise;

  function openDB() {
    if (dbPromise) return dbPromise;

    dbPromise = new Promise((resolve, reject) => {
      const request = indexedDB.open(DB_NAME, 1);

      request.onupgradeneeded = () => {
        const db = request.result;

        if (!db.objectStoreNames.contains(STORE_NAME)) {
          db.createObjectStore(STORE_NAME, {
            keyPath: 'localId'
          });
        }
      };

      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error);
    });

    return dbPromise;
  }

  async function getAll() {
    const db = await openDB();

    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE_NAME, 'readonly');
      const request = tx.objectStore(STORE_NAME).getAll();

      request.onsuccess = () => resolve(request.result);
      request.onerror = () => reject(request.error);
    });
  }

  async function put(record) {
    const db = await openDB();

    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE_NAME, 'readwrite');
      tx.objectStore(STORE_NAME).put(record);

      tx.oncomplete = () => resolve(record);
      tx.onerror = () => reject(tx.error);
    });
  }

  function mapRecord(record) {
    return {
      id: record.id ?? record.localId,
      client_id: record.client_id || record.localId,
      localId: record.localId,
      student: record.student,
      date: record.date,
      status: record.status,
      sync: record.sync || 'Pending',
      group: record.group_name || record.group || '',
      subject: record.subject || '',
      notes: record.notes || ''
    };
  }

  async function syncOne(record) {
    const response = await fetch(`${API_URL}/attendance`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        client_id: record.client_id,
        student: record.student,
        date: record.date,
        status: record.status,
        group_name: record.group || null,
        subject: record.subject || null,
        notes: record.notes || null
      })
    });

    if (!response.ok) {
      throw new Error('Sync failed: ' + response.status);
    }

    const result = await response.json();
    const saved = Array.isArray(result) ? result[0] : result;

    const updated = {
      ...record,
      id: saved.id,
      client_id: saved.client_id || record.client_id,
      sync: 'Synced'
    };

    await put(updated);
    return updated;
  }

  async function syncPending() {
    if (!navigator.onLine) return;

    const records = await getAll();

    for (const record of records) {
      if (record.sync !== 'Synced') {
        try {
          await syncOne(record);
        } catch (error) {
          console.error('Attendance sync pending:', error);
        }
      }
    }

    }

  async function list() {
    let localRecords = await getAll();

    if (navigator.onLine) {
      try {
        const response = await fetch(`${API_URL}/attendance`);

        if (response.ok) {
          const cloudRecords = await response.json();

          for (const record of cloudRecords) {
            const localId = record.client_id || `remote-${record.id}`;

            await put({
              ...record,
              localId,
              sync: 'Synced'
            });
          }
        }
      } catch (error) {
        console.log('Using locally stored attendance.');
      }

      await syncPending();
      localRecords = await getAll();
    }

    return localRecords
      .map(mapRecord)
      .sort((a, b) => b.date.localeCompare(a.date));
  }

  async function add({
    student,
    date,
    status,
    group,
    subject,
    notes
  }) {
    const clientId = crypto.randomUUID
      ? crypto.randomUUID()
      : `${Date.now()}-${Math.random().toString(36).slice(2)}`;

    const record = {
      localId: clientId,
      client_id: clientId,
      student,
      date,
      status,
      group,
      subject,
      notes,
      sync: 'Pending'
    };

    await put(record);

    if (navigator.onLine) {
      try {
        return mapRecord(await syncOne(record));
      } catch (error) {
        console.log('Saved locally. Sync will retry later.');
      }
    }

    return mapRecord(record);
  }

  window.addEventListener('online', syncPending);

  return {
    list,
    add,
    syncPending
  };
})();
