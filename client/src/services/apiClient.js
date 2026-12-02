import { API_URL } from '../config';

async function request(path, options) {
  const response = await fetch(`${API_URL}${path}`, options);

  if (!response.ok) {
    // La API devuelve los errores en JSON con un campo "error": se muestra ese mensaje si existe
    const body = await response.json().catch(() => null);
    throw new Error(body?.error ?? `Error ${response.status} al llamar a ${path}`);
  }

  return response.json();
}

export function post(path, body) {
  return request(path, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
}
