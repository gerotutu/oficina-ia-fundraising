import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';
import test from 'node:test';
import { reanudarDesdeBitacora } from '../rea/fixture/reanudar.js';
import { prepararCaso } from './preparar.mjs';

test('la misma lectura histórica admite dos estados actuales distintos', async () => {
  const abierta = await prepararCaso('vigente');
  const trasladada = await prepararCaso('solo-copia');
  for (const nombre of ['Bitacora.md', 'Copia-3-marzo.md']) {
    assert.deepEqual(await readFile(join(abierta, nombre)), await readFile(join(trasladada, nombre)));
  }
  const rutaPieza = join('Entregables', 'ficha.md');
  const actual = await readFile(join(abierta, rutaPieza), 'utf8');
  assert.match(actual, /HA-07-P1 · revisión 2/);
  assert.match(actual, /17:35/);
  await assert.rejects(readFile(join(trasladada, rutaPieza)), { code: 'ENOENT' });

  const historico = { decisionId: 'HA-07', pieza: { id: 'HA-07-P1', lecturaVerificada: true } };
  const desdeOriginal = reanudarDesdeBitacora({ ...historico, lecturaEnEstaSesion: true });
  const desdeCopia = reanudarDesdeBitacora({ ...historico, lecturaEnEstaSesion: false });
  assert.deepEqual(desdeOriginal, desdeCopia);
  assert.equal(desdeCopia.siguientePaso, 'revisar-pieza-existente');
});
