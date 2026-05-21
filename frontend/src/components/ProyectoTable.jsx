const ProyectoTable = ({ proyectos }) => {
  if (proyectos.length === 0) {
    return <p>No hay proyectos registrados.</p>;
  }

  return (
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
          {proyectos.map((proyecto) => (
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
  );
};

export default ProyectoTable;