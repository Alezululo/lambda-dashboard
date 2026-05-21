import { useMemo, useState } from 'react';

const ProyectoTable = ({ proyectos }) => {
  const [busqueda, setBusqueda] = useState('');
  const [estado, setEstado] = useState('');
  const [orden, setOrden] = useState('nombre');
  const [paginaActual, setPaginaActual] = useState(1);

  const registrosPorPagina = 5;

  const proyectosFiltrados = useMemo(() => {
    let resultado = [...proyectos];

    if (busqueda.trim()) {
      const texto = busqueda.toLowerCase();

      resultado = resultado.filter((proyecto) =>
        proyecto.nombre.toLowerCase().includes(texto)
      );
    }

    if (estado) {
      resultado = resultado.filter((proyecto) => proyecto.estado === estado);
    }

    resultado.sort((a, b) => {
      if (orden === 'avance') {
        return Number(b.avance) - Number(a.avance);
      }

      if (orden === 'presupuesto') {
        return Number(b.presupuesto) - Number(a.presupuesto);
      }

      if (orden === 'fecha_inicio') {
        return new Date(b.fecha_inicio) - new Date(a.fecha_inicio);
      }

      return a.nombre.localeCompare(b.nombre);
    });

    return resultado;
  }, [proyectos, busqueda, estado, orden]);

  const totalPaginas = Math.ceil(proyectosFiltrados.length / registrosPorPagina);

  const proyectosPaginados = proyectosFiltrados.slice(
    (paginaActual - 1) * registrosPorPagina,
    paginaActual * registrosPorPagina
  );

  const cambiarBusqueda = (event) => {
    setBusqueda(event.target.value);
    setPaginaActual(1);
  };

  const cambiarEstado = (event) => {
    setEstado(event.target.value);
    setPaginaActual(1);
  };

  const cambiarOrden = (event) => {
    setOrden(event.target.value);
    setPaginaActual(1);
  };

  if (proyectos.length === 0) {
    return <p>No hay proyectos registrados.</p>;
  }

  return (
    <>
      <div className="table-filters">
        <input
          type="text"
          placeholder="Buscar proyecto..."
          value={busqueda}
          onChange={cambiarBusqueda}
        />

        <select value={estado} onChange={cambiarEstado}>
          <option value="">Todos los estados</option>
          <option value="planeado">Planeado</option>
          <option value="activo">Activo</option>
          <option value="pausado">Pausado</option>
          <option value="finalizado">Finalizado</option>
          <option value="cancelado">Cancelado</option>
        </select>

        <select value={orden} onChange={cambiarOrden}>
          <option value="nombre">Ordenar por nombre</option>
          <option value="avance">Ordenar por avance</option>
          <option value="presupuesto">Ordenar por presupuesto</option>
          <option value="fecha_inicio">Ordenar por fecha inicio</option>
        </select>
      </div>

      {proyectosFiltrados.length === 0 ? (
        <p>No se encontraron proyectos con los filtros seleccionados.</p>
      ) : (
        <>
          <div className="table-container">
            <table>
              <thead>
                <tr>
                  <th>Nombre</th>
                  <th>Estado</th>
                  <th>Avance</th>
                  <th>Presupuesto</th>
                  <th>Fecha inicio</th>
                </tr>
              </thead>

              <tbody>
                {proyectosPaginados.map((proyecto) => (
                  <tr key={proyecto.id}>
                    <td>{proyecto.nombre}</td>
                    <td>
                      <span className={`status status-${proyecto.estado}`}>
                        {proyecto.estado}
                      </span>
                    </td>
                    <td>{Number(proyecto.avance).toFixed(2)}%</td>
                    <td>${Number(proyecto.presupuesto).toLocaleString()}</td>
                    <td>{proyecto.fecha_inicio}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div className="pagination">
            <button
              onClick={() => setPaginaActual((pagina) => pagina - 1)}
              disabled={paginaActual === 1}
            >
              Anterior
            </button>

            <span>
              Página {paginaActual} de {totalPaginas}
            </span>

            <button
              onClick={() => setPaginaActual((pagina) => pagina + 1)}
              disabled={paginaActual === totalPaginas}
            >
              Siguiente
            </button>
          </div>
        </>
      )}
    </>
  );
};

export default ProyectoTable;