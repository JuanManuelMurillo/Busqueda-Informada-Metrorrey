import { post } from './apiClient';
import { Route } from '../models/Route';

// Pide al backend la ruta óptima (A*) entre dos estaciones.
// transferPenalty: minutos de penalización por cada transbordo
export async function calculateRoute(origin, destination, transferPenalty = 0) {
  const data = await post('/route', { origin, destination, transfer_penalty: transferPenalty });
  return Route.fromJson(data);
}