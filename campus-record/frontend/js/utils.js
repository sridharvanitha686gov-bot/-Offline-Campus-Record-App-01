export const $ = id => document.getElementById(id);
export function isoDay(offset=0) {
  const d=new Date();
  return new Date(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()+offset)).toISOString().slice(0,10);
}
export const format = day => new Date(day).toLocaleDateString('en-US',{dateStyle:'medium',timeZone:'UTC'});
export function element(tag,text,cls='') {
  const node = document.createElement(tag);
  node.className = cls;
  node.textContent = text;
  return node;
}

const icons = {
  'Total records':'M5 5h14v16H5z M9 3h6v4H9z M9 12h6 M9 16h4',
  Present:'M5 12l5 5L20 7', Absent:'M6 6l12 12M6 18L18 6',
  Late:'M12 3a9 9 0 1 0 .01 0M12 7v5l3 2',
  'Pending sync':'M4 12a8 8 0 0 1 14-5l2 3M20 5v5h-5M20 12a8 8 0 0 1-14 5l-2-3M4 19v-5h5',
  View:'M2 12Q12 -3 22 12Q12 27 2 12ZM12 9a3 3 0 1 0 .01 0',
  Edit:'M4 16L17 3l4 4L8 20l-5 1zM14 6l4 4',
  Delete:'M4 6h16M9 6V3h6v3M6 6l1 15h10l1-15M10 10v7M14 10v7'
};
export function icon(name) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg','svg');
  svg.setAttribute('viewBox','0 0 24 24');
  svg.setAttribute('aria-hidden','true');
  const path = document.createElementNS(svg.namespaceURI,'path');
  path.setAttribute('d',icons[name]);
  svg.append(path);
  return svg;
}

