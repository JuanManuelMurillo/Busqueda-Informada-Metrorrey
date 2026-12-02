import { useId } from 'react';
import '../styles/TransferPenaltyInput.css';

// Campo numérico para la penalización por transbordo, en minutos.
// 0 = sin penalización: A* solo minimiza la distancia recorrida
export function TransferPenaltyInput({ value, onChange, min = 0, max = 30, disabled = false }) {
  const inputId = useId();
  const helpId = `${inputId}-help`;

  return (
    <div className="transfer-penalty">
      <label htmlFor={inputId} className="transfer-penalty__label">
        Penalización por transbordo
      </label>
      <div className="transfer-penalty__field">
        <input
          id={inputId}
          className="transfer-penalty__input"
          type="number"
          inputMode="numeric"
          min={min}
          max={max}
          step={1}
          value={value}
          onChange={(event) => onChange(event.target.value)}
          disabled={disabled}
          aria-describedby={helpId}
        />
        <span className="transfer-penalty__unit">min</span>
      </div>
      <span id={helpId} className="transfer-penalty__help">
        Tiempo extra por cada cambio de línea ({min}–{max} min). Con 0 se busca la ruta más corta.
      </span>
    </div>
  );
}

export default TransferPenaltyInput;