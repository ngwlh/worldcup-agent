export interface PlayerMeta {
  name: string; nationality: string; age?: number; position: string;
  height?: string; club?: string; number?: number; flag?: string;
  birth?: string; foot?: string; bio?: string; strengths?: string[];
  image?: string;
}

export interface PlayerStandard {
  meta: PlayerMeta; market: any; worldcup: any;
  source: string[]; fetched_at: string;
}

export interface Match {
  match_id: string; season: number; stage: string; date: string;
  venue_id: string; home_team: string; away_team: string;
  home_flag: string; away_flag: string;
  home_score: number | null; away_score: number | null;
  status: string;
  venue?: Venue;
  home_lineup?: Lineup; away_lineup?: Lineup;
  prediction?: Prediction;
}

export interface Venue {
  id: string; name: string; city: string; country: string;
  lat: number; lon: number; capacity: number;
  weather?: Weather;
}

export interface Weather {
  temp_avg: number; humidity: string; rain_risk: string; impact: string;
}

export interface LineupPlayer { name: string; number: number; position: string; }

export interface Lineup {
  formation: string; starting_xi: LineupPlayer[];
  substitutes?: LineupPlayer[]; coach: string;
  key_absence?: string;
}

export interface Prediction {
  home_win_pct: number; draw_pct: number; away_win_pct: number;
  predicted_score: string; confidence: string; key_battle: string;
}

export interface TeamInfo {
  name: string; flag: string; rank: number; conf: string; status: string;
}

export interface GroupData {
  group: string; teams: TeamInfo[];
}

export interface TeamStanding {
  position: number; team: string; flag: string;
  played: number; won: number; drawn: number; lost: number;
  goals_for: number; goals_against: number; goal_diff: number; points: number;
}

export interface GroupStandings { group_name: string; season: number; teams: TeamStanding[]; }

export interface Message {
  id: string; role: 'user' | 'assistant'; content: string;
  chartData?: ChartData; isStreaming?: boolean; timestamp: number;
}

export interface ChartData {
  type: string; indicators?: { name: string; max: number }[];
  series?: { name: string; value: number[] }[];
  categories?: string[]; values?: number[];
}

export interface ProgressData { step: string; source?: string; target?: string; tool?: string; progress?: string; }

// ---- Advanced Stats ----

export interface FbrefStats {
  standard?: Record<string, number>;
  shooting?: Record<string, number>;
  passing?: Record<string, number>;
  defensive?: Record<string, number>;
  possession?: Record<string, number>;
  gca?: Record<string, number>;
  goalkeeper?: Record<string, number>;
}

export interface NormalizedStats {
  per_90: Record<string, number>;
  percentiles: Record<string, number>;
}

export interface PlayerDetail extends PlayerStandard {
  fbref: FbrefStats;
  normalized: NormalizedStats;
  seed_stats?: Record<string, number>;
  similar_players?: Array<{ name: string; similarity: number }>;
}

// ---- Team Comparison ----

export interface PositionGroupStats {
  player_count: number;
  metrics: Record<string, number>;
}

export interface TeamComparison {
  team_a: string;
  team_b: string;
  team_a_flag: string;
  team_b_flag: string;
  attack: { team_a: PositionGroupStats; team_b: PositionGroupStats };
  defense: { team_a: PositionGroupStats; team_b: PositionGroupStats };
  goalkeeper: { team_a: PositionGroupStats; team_b: PositionGroupStats };
  radar_data: ChartData;
}

// ---- Match Stats ----

export interface TeamMatchStats {
  possession: number;
  shots_total: number;
  shots_on_target: number;
  corners: number;
  fouls: number;
  yellow_cards: number;
  red_cards: number;
  offsides?: number;
  passes?: number;
  pass_accuracy?: number;
}

export interface MatchTimelineEvent {
  minute: number;
  event_type: string;
  team: string;
  player: string;
  detail: string;
}

export interface XGPoint {
  minute: number;
  home_xg: number;
  away_xg: number;
}

export interface MatchStatsData {
  match_id: string;
  home: TeamMatchStats;
  away: TeamMatchStats;
  xg_curve: XGPoint[];
  timeline: MatchTimelineEvent[];
  message?: string;
}

export interface HeadToHead {
  team_a: string;
  team_b: string;
  total_matches: number;
  team_a_wins: number;
  team_b_wins: number;
  draws: number;
  recent_matches: Array<{ year: number; stage: string; home_team: string; away_team: string; score: string }>;
}

// ---- Scheduler ----

export interface ScheduleTask {
  name: string;
  interval_s: number;
  last_run: string | null;
  next_run: string | null;
  status: string;
}

export interface SchedulerStatus {
  tasks: Record<string, ScheduleTask>;
  log: Array<{ task: string; status: string; elapsed: number; ts: number }>;
}

// ---- Standings ----

export interface StandingRow {
  position: number; team: string; flag: string;
  played: number; won: number; drawn: number; lost: number;
  goals_for: number; goals_against: number; goal_diff: number; points: number;
}

// ---- Homepage Redesign ----

export interface HomepageMatch {
  match_id: string; date: string; stage: string;
  home_team: string; away_team: string;
  home_flag: string; away_flag: string;
  home_score: number | null; away_score: number | null;
  status: string; venue?: Venue; prediction?: Prediction;
}

export interface HomepagePlayer {
  name: string; flag: string; team: string;
  nationality: string; age: number; position: string; club: string;
  height?: string; number?: number; birth?: string; foot?: string;
  bio?: string; strengths?: string[];
  value: string; value_numeric: number;
  stats?: { goals: number; assists: number; appearances: number; minutes: number; rating?: number } | null;
}

export interface ValueDelta {
  type: string; name?: string; old: string; new: string;
  old_value?: string; new_value?: string; change?: number;
  old_positive?: number; new_positive?: number; ts: number;
}

export interface HomepageDeltas {
  changes: ValueDelta[]; updated_at: number | null;
}

export interface HomepageData {
  tournament: { name: string; hosts: string; dates: string; teams: number; matches: number; venues: number };
  matches: HomepageMatch[]; players: HomepagePlayer[];
  deltas: HomepageDeltas; generated_at: string;
}

export interface PlayerCompareData {
  player_a: { name: string; nationality?: string; age?: number; position?: string; club?: string; flag?: string; value: string; stats?: any };
  player_b: { name: string; nationality?: string; age?: number; position?: string; club?: string; flag?: string; value: string; stats?: any };
  radar_data: ChartData;
}
