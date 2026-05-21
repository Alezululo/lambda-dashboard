import { useCallback, useEffect, useState } from 'react';
import apiClient from '../api/client';

export const useProyectos = () => {
  const [proyectos, setProyectos] = useState([]);
  const [resumen, setResumen] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  const fetchData = useCallback(async () => {
    try {
      setLoading(true);
      setError('');

      const [proyectosResponse, resumenResponse] = await Promise.all([
        apiClient.get('/proyectos/'),
        apiClient.get('/dashboard/resumen/'),
      ]);

      setProyectos(proyectosResponse.data.results || proyectosResponse.data);
      setResumen(resumenResponse.data);
    } catch (err) {
      setError('No se pudieron cargar los datos del dashboard.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchData();
  }, [fetchData]);

  return {
    proyectos,
    resumen,
    loading,
    error,
    refetch: fetchData,
  };
};