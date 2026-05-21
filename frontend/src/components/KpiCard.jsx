const KpiCard = ({ title, value, suffix = '' }) => {
  return (
    <article className="kpi-card">
      <span>{title}</span>
      <strong>
        {value}
        {suffix}
      </strong>
    </article>
  );
};

export default KpiCard;