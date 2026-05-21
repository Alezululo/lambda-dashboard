import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from 'recharts';

const ProgresoChart = ({ proyectos }) => {
  if (proyectos.length === 0) {
    return <p>No hay datos suficientes para mostrar el gráfico.</p>;
  }

  const data = proyectos.map((proyecto) => ({
    nombre: proyecto.nombre,
    avance: Number(proyecto.avance),
  }));

  return (
    <div className="chart-container">
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <XAxis dataKey="nombre" />
          <YAxis domain={[0, 100]} />
          <Tooltip />
          <Bar dataKey="avance" />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};

export default ProgresoChart;