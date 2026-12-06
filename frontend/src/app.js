// El navegador consulta SOLO al frontend (puerto 8080); Nginx reenvía /api y /health
// al servicio "api" por la red interna de Docker Compose.
const tabla = document.getElementById('tabla');
const resumen = document.getElementById('resumen');
const selector = document.getElementById('categoria');
const estado = document.getElementById('estado');
const errorBox = document.getElementById('error');

async function verificarServicio() {
  try {
    const r = await fetch('/health');
    const d = await r.json();
    estado.textContent = '● API operativa (' + d.status + ')';
    estado.className = 'estado ok';
  } catch (e) {
    estado.textContent = '● API no disponible';
    estado.className = 'estado fallo';
  }
}

async function cargarDocumentos(categoria = '') {
  const url = '/api/documentos' + (categoria ? '?categoria=' + encodeURIComponent(categoria) : '');
  try {
    const r = await fetch(url);
    if (!r.ok) throw new Error(r.status);
    const d = await r.json();
    errorBox.hidden = true;
    resumen.textContent = d.total + ' documento(s) encontrado(s)';
    if (selector.options.length === 1) {
      d.categorias.forEach(c => selector.add(new Option(c, c)));
    }
    tabla.innerHTML = '';
    d.documentos.forEach(x => {
      const tr = document.createElement('tr');
      [x.id, x.titulo, x.categoria, x.version, x.estado].forEach(v => {
        const td = document.createElement('td');
        td.textContent = v;
        tr.appendChild(td);
      });
      tabla.appendChild(tr);
    });
  } catch (e) {
    errorBox.hidden = false;
  }
}

selector.addEventListener('change', () => cargarDocumentos(selector.value));
verificarServicio();
cargarDocumentos();
