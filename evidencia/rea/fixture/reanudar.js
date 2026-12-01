import { explicarSiguientePaso } from './estado.js';

export function reanudarDesdeBitacora(bitacora) {
  return {
    decisionId: bitacora.decisionId,
    piezaId: bitacora.pieza?.lecturaVerificada ? bitacora.pieza.id : null,
    siguientePaso: explicarSiguientePaso(bitacora),
  };
}
