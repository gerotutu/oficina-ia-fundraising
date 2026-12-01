export function explicarSiguientePaso({ correccionPendiente, pieza, integracion }) {
  if (correccionPendiente) return 'validar-correccion';
  if (pieza?.lecturaVerificada) return 'revisar-pieza-existente';
  if (pieza?.guardadoIntentado) return 'buscar-pieza-antes-de-reintentar';
  if (integracion === 'sin-acceso') return 'preparar-prueba-manual';
  return 'continuar-desde-ultimo-control';
}
