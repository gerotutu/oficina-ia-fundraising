import assert from 'node:assert/strict';
import test from 'node:test';
import { reanudarDesdeBitacora } from './fixture/reanudar.js';

const casos = [
  {
    nombre: 'una corrección relevante pasa al próximo control',
    datos: { correccionPendiente: true, pieza: { id: 'P-01', lecturaVerificada: true } },
    piezaId: 'P-01',
    siguientePaso: 'validar-correccion',
  },
  {
    nombre: 'un archivo confirmado se reutiliza',
    datos: { pieza: { id: 'P-01', lecturaVerificada: true }, integracion: 'sin-acceso' },
    piezaId: 'P-01',
    siguientePaso: 'revisar-pieza-existente',
  },
  {
    nombre: 'un intento sin confirmación pide buscar antes de crear otra vez',
    datos: { pieza: { id: 'P-01', guardadoIntentado: true } },
    piezaId: null,
    siguientePaso: 'buscar-pieza-antes-de-reintentar',
  },
  {
    nombre: 'la falta de acceso al CRM no oculta un guardado ambiguo en Drive',
    datos: { pieza: { id: 'P-01', guardadoIntentado: true }, integracion: 'sin-acceso' },
    piezaId: null,
    siguientePaso: 'buscar-pieza-antes-de-reintentar',
  },
  {
    nombre: 'una integración sin acceso deriva a una prueba manual',
    datos: { integracion: 'sin-acceso' },
    piezaId: null,
    siguientePaso: 'preparar-prueba-manual',
  },
  {
    nombre: 'una bitácora sin alertas retoma el último control',
    datos: {},
    piezaId: null,
    siguientePaso: 'continuar-desde-ultimo-control',
  },
];

for (const { nombre, datos, piezaId, siguientePaso } of casos) {
  test(nombre, () => {
    assert.deepEqual(reanudarDesdeBitacora({ decisionId: 'D-01', ...datos }), {
      decisionId: 'D-01', piezaId, siguientePaso,
    });
  });
}
