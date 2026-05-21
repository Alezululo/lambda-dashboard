import { useProyectos } from '../hooks/useProyectos';
import KpiCard from './KpiCard';
import ProyectoTable from './ProyectoTable';
import ProgresoChart from './ProgresoChart';

const Dashboard = () => {
  const { proyectos, resumen, loading, error, refetch } = useProyectos();

  if (loading) {
    return (
      <main className="dashboard">
        <p>Cargando dashboard...</p>
      </main>
    );
  }

  if (error) {
    return (
      <main className="dashboard">
        <p>{error}</p>
        <button onClick={refetch}>Reintentar</button>
      </main>
    );
  }

  const promedioAvance = Number(resumen?.promedio_avance ?? 0).toFixed(2);
  const totalCriticos = resumen?.indicadores_criticos?.length ?? 0;

  return (
    <main className="dashboard">
      <header className="dashboard-header">
        <div>
          <h1>Dashboard Analítico de Proyectos</h1>
          <p>Visualización de KPIs para proyectos de construcción.</p>
        </div>

        <button onClick={refetch}>Actualizar</button>
      </header>

      <section className="kpi-grid">
        <KpiCard
          title="Proyectos activos"
          value={resumen?.total_proyectos_activos ?? 0}
        />

        <KpiCard
          title="Promedio de avance"
          value={promedioAvance}
          suffix="%"
        />

        <KpiCard title="Indicadores críticos" value={totalCriticos} />

        <KpiCard title="Total proyectos" value={proyectos.length} />
      </section>

      <section className="panel">
        <h2>Progreso por proyecto</h2>
        <ProgresoChart proyectos={proyectos} />
      </section>

      <section className="panel">
        <h2>Listado de proyectos</h2>
        <ProyectoTable proyectos={proyectos} />
      </section>

      <section className="panel">
        <h2>Indicadores críticos</h2>

        {totalCriticos === 0 ? (
          <p>No hay indicadores críticos.</p>
        ) : (
          <ul className="critical-list">
            {resumen.indicadores_criticos.map((indicador) => (
              <li key={indicador.id}>
                <strong>{indicador.nombre}</strong> - {indicador.proyecto}:{' '}
                {indicador.valor}
                {indicador.unidad} / umbral {indicador.umbral}
                {indicador.unidad}
              </li>
            ))}
          </ul>
        )}
      </section>
    </main>
  );
};

export default Dashboard;