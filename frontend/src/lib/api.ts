const BASE = import.meta.env.VITE_API_BASE || '/api';

// ---- SSE ----
export function createChatStream(
  query: string, onEvent: (event: string, data: any) => void,
  onError: (error: string) => void, onDone: () => void
): AbortController {
  const ctrl = new AbortController();
  fetch(`${BASE}/chat/stream?query=${encodeURIComponent(query)}`, { signal: ctrl.signal })
    .then(async (r) => {
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      const reader = r.body?.getReader(); if (!reader) throw new Error('无响应流');
      const d = new TextDecoder(); let buf = '', evt = '';
      while (true) {
        const { done, value } = await reader.read(); if (done) break;
        buf += d.decode(value, { stream: true });
        const lines = buf.split('\n'); buf = lines.pop() || '';
        for (const l of lines) {
          if (l.startsWith('event:')) evt = l.slice(6).trim();
          else if (l.startsWith('data:')) {
            const raw = l.slice(5).trim(); if (!raw) continue;
            try { onEvent(evt || 'message', JSON.parse(raw)); } catch { onEvent(evt || 'analysis_chunk', raw); }
          }
        }
      }
      onDone();
    }).catch((e) => { if (e.name !== 'AbortError') onError(e.message); });
  return ctrl;
}

// ---- Generic fetch ----
async function _get(path: string, params?: Record<string, string | number | undefined>) {
  const p = new URLSearchParams();
  if (params) Object.entries(params).forEach(([k, v]) => { if (v !== undefined) p.set(k, String(v)); });
  const qs = p.toString();
  const r = await fetch(`${BASE}${path}${qs ? '?' + qs : ''}`);
  if (!r.ok) throw new Error(`HTTP ${r.status}`);
  return r.json();
}

// ---- Matches ----
export const fetchMatches = (filters?: { stage?: string; team?: string; date?: string; status?: string }) =>
  _get('/matches', filters);

export const fetchTodayMatches = () => _get('/matches/today');

export const fetchMatchDetail = (id: string) => _get(`/matches/${id}`);
export const fetchMatchStats = (id: string) => _get(`/matches/${id}/stats`);
export const fetchHeadToHead = (id: string) => _get(`/matches/${id}/head2head`);

// ---- Groups ----
export const fetchGroups = () => _get('/groups');

// ---- Standings ----
export const fetchStandings = () => _get('/standings');
export const fetchStandings2022 = () => _get('/standings/2022');

// ---- Players ----
export const fetchPlayers = (team?: string) => _get('/players', { team });
export const fetchPlayerDetail = (name: string) => _get(`/players/${encodeURIComponent(name)}`);
export const fetchPlayerFullDetail = (name: string) => _get(`/players/${encodeURIComponent(name)}/detail`);
export const fetchTopPlayers = (metric?: string, limit?: number) => _get('/players/top', { metric, limit });

// ---- Team Comparison ----
export const fetchTeamComparison = (team_a: string, team_b: string) =>
  _get('/teams/compare', { team_a, team_b });

// ---- Venues ----
export const fetchVenues = () => _get('/venues');

// ---- Predictions ----
export const fetchPredictions = () => _get('/predictions');

// ---- Scrape ----
export const fetchNews = (topic?: string, limit?: number) => _get('/scrape/news', { topic, limit });
export const fetchSentiment = (topic?: string) => _get('/scrape/sentiment', { topic });
export const fetchPlayerProfile = (name: string) => _get(`/scrape/player/${encodeURIComponent(name)}`);
export const fetchTeamHistory = (team: string) => _get(`/scrape/team/${encodeURIComponent(team)}`);
export const fetchWorldCupHistory = (year: number) => _get(`/scrape/history/${year}`);
export const searchWiki = (query: string, limit?: number) => _get('/scrape/search', { query, limit });

// ---- Cache ----
export const fetchCacheStatus = () => _get('/cache/status');

// ---- Scheduler ----
export const fetchSchedulerStatus = () => _get('/scheduler/status');

// ---- Homepage ----
export const fetchHomepage = () => _get('/homepage');
export const fetchHomepageDeltas = () => _get('/homepage/deltas');

// ---- Player Comparison ----
export const fetchPlayerComparison = (playerA: string, playerB: string) =>
  _get('/players/compare', { player_a: playerA, player_b: playerB });
