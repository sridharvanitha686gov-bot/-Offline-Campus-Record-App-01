const attendance='/api/attendance';

async function request(url,method='GET',data) {
  let response;
  try {
    response=await fetch(url,{
      method,cache:'no-store',signal:AbortSignal.timeout(12000),
      headers:data?{'Content-Type':'application/json'}:{},
      body:data?JSON.stringify(data):undefined
    });
  } catch {
    throw Error('Cannot reach the local backend. Check FastAPI and retry.');
  }
  const result=await response.json().catch(()=>null);
  if (!response.ok) {
    const detail=result?.detail;
    if (Array.isArray(detail)) {
      throw Error(detail.map(e=>e.loc.at(-1)+': '+e.msg).join(' '));
    }
    throw Error(detail || 'Local request failed ('+response.status+').');
  }
  if (!result) throw Error('Invalid response from the local backend.');
  return result;
}

export async function load() {
  const [rows,status]=await Promise.all([request(attendance),request('/api/status')]);
  return {rows,pendingCount:status.pending_count};
}

export function save(data,original) {
  return original ? request(attendance+'/'+original.id,'PUT',data)
    : request(attendance,'POST',data);
}

export function remove(row) {
  return request(attendance+'/'+row.id,'DELETE');
}
