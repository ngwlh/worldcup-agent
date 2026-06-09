import { useState, useEffect, useCallback, useRef } from 'react';
import { fetchHomepage, fetchHomepageDeltas } from '../lib/api';
import type { HomepageData, HomepageDeltas } from '../lib/types';

export function useHomepage() {
  const [data, setData] = useState<HomepageData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [deltas, setDeltas] = useState<HomepageDeltas | null>(null);
  const [selectedMatchId, setSelectedMatchId] = useState<string | null>(null);
  const [selectedPlayers, setSelectedPlayers] = useState<string[]>([]);

  const intervalRef = useRef<ReturnType<typeof setInterval> | null>(null);
  const deltaIntervalRef = useRef<ReturnType<typeof setInterval> | null>(null);

  const loadData = useCallback(async () => {
    try {
      const d = await fetchHomepage();
      setData(d);
      setDeltas(d.deltas || null);
      setError(null);
    } catch {
      setError('加载首页数据失败');
    } finally {
      setLoading(false);
    }
  }, []);

  const loadDeltas = useCallback(async () => {
    try {
      const d = await fetchHomepageDeltas();
      setDeltas(d);
    } catch {
      // silent — delta polling should not show errors
    }
  }, []);

  useEffect(() => {
    loadData();
    intervalRef.current = setInterval(loadData, 300000);
    deltaIntervalRef.current = setInterval(loadDeltas, 30000);
    return () => {
      if (intervalRef.current) clearInterval(intervalRef.current);
      if (deltaIntervalRef.current) clearInterval(deltaIntervalRef.current);
    };
  }, [loadData, loadDeltas]);

  const selectMatch = useCallback((id: string | null) => {
    setSelectedMatchId(id);
  }, []);

  const addPlayer = useCallback((name: string) => {
    setSelectedPlayers((prev) => {
      if (prev.length >= 2) return prev;
      if (prev.includes(name)) return prev;
      return [...prev, name];
    });
  }, []);

  const removePlayer = useCallback((name: string) => {
    setSelectedPlayers((prev) => prev.filter((n) => n !== name));
  }, []);

  return {
    data,
    loading,
    error,
    deltas,
    selectedMatchId,
    selectedPlayers,
    selectMatch,
    addPlayer,
    removePlayer,
    refresh: loadData,
  };
}
