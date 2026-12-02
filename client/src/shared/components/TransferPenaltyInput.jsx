import { useId } from 'react';
import '../styles/TransferPenaltyInput.css';

// Deslizable para la penalización por transbordo, en minutos.
// 0 = sin penalización: A* solo minimiza la distancia recorrida
export function TransferPenaltyInput({
  value,
  onChange,
  min = 0,
  max = 30,
  step = 1,
  tickStep = 5,
  disabled = false,
}) {
  const inputId = useId();
  const helpId = `${inputId}-help`;

  // Mapeo del valor a [0-1]
  const toFraction = (n) => (max > min ? (n - min) / (max - min) : 0);
  const fill = toFraction(value) * 100;

  // Etiquetas de la escala cada tickStep minutos
  const ticks = [];
  for (let tick = min; tick < max; tick += tickStep) ticks.push(tick);
  ticks.push(max);

  return (
    <div className="transfer-penalty">
      <div className="transfer-penalty__header">
        <label htmlFor={inputId} className="transfer-penalty__label">
          Penalización por transbordo
        </label>
        <output htmlFor={inputId} className="transfer-penalty__value">
          {value} min
        </output>
      </div>
      <input
        id={inputId}
        className="transfer-penalty__slider"
        type="range"
        min={min}
        max={max}
        step={step}
        value={value}
        onChange={(event) => onChange(Number(event.target.value))}
        disabled={disabled}
        aria-describedby={helpId}
        aria-valuetext={`${value} minutos`}
        style={{ '--transfer-penalty-fill': `${fill}%` }}
      />
      <div className="transfer-penalty__scale" aria-hidden="true">
        {ticks.map((tick) => (
          <span
            key={tick}
            className={`transfer-penalty__tick${tick === value ? ' transfer-penalty__tick--active' : ''}`}
            style={{ '--transfer-penalty-tick': toFraction(tick) }}
          >
            {tick}
          </span>
        ))}
      </div>
      <span id={helpId} className="transfer-penalty__help">
        Tiempo extra por cada cambio de línea. Con 0 se busca la ruta más corta.
      </span>
    </div>
  );
}

export default TransferPenaltyInput;
