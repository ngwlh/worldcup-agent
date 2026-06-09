/** Chinese label mappings for stats, positions, and UI labels */

// ---- Stat key → Chinese label ----
export const STAT_LABELS: Record<string, string> = {
  // Standard
  goals: '进球', assists: '助攻', appearances: '出场', minutes: '出场时间',
  rating: '评分', xg: '期望进球', npxg: '非点球xG', xa: '期望助攻',
  yellow_cards: '黄牌', red_cards: '红牌', fouls: '犯规',
  nineties: '90分钟场次', games_starts: '首发场次',
  pens_made: '点球进球', pens_att: '点球主罚', non_penalty_goals: '非点球进球',

  // Shooting
  shots_total: '射门总数', shots_on_target: '射正',
  shots_on_target_pct: '射正率', shots_per90: '射门/90',
  goals_per_shot: '进球/射门', goals_per_sot: '进球/射正',
  avg_shot_distance: '平均射门距离',

  // Passing
  passes_completed: '传球成功', passes_attempted: '传球尝试',
  pass_accuracy: '传球成功率', progressive_passes: '渐进传球',
  key_passes: '关键传球', passes_into_final_third: '传入进攻三区',
  passes_into_penalty_area: '传入禁区', crosses_into_penalty: '传中入禁区',
  progressive_pass_distance: '渐进传球距离',

  // Defensive
  tackles: '抢断', tackles_won: '抢断成功', interceptions: '拦截',
  clearances: '解围', blocks: '封堵', blocked_shots: '封堵射门',
  tackles_plus_interceptions: '抢断+拦截', aerial_duels_won: '空中对抗胜',
  aerial_duels_lost: '空中对抗负', aerial_win_pct: '空中对抗率',
  tackle_pct: '抢断成功率',

  // Possession
  touches: '触球', dribbles_completed: '盘带成功',
  dribbles_attempted: '盘带尝试', dribble_success_pct: '盘带成功率',
  carries: '持球推进', progressive_carries: '渐进推进',
  carries_into_penalty: '推进入禁区', miscontrols: '控球失误',
  dispossessed: '丢失球权', pass_targets_received: '传球接应',

  // GCA
  sca: '射门创造动作', sca_per90: 'SCA/90', gca: '进球创造动作',
  gca_per90: 'GCA/90', pass_live_sca: '活球SCA', pass_dead_sca: '死球SCA',
  dribble_sca: '盘带SCA', shot_sca: '射门SCA', fouled_sca: '被犯规SCA',

  // Goalkeeper
  goals_against: '失球', goals_against_per90: '失球/90',
  shots_on_target_against: '被射正', saves: '扑救',
  save_pct: '扑救率', wins: '胜', draws: '平', losses: '负',
  clean_sheets: '零封', clean_sheet_pct: '零封率',
  penalties_faced: '面对点球', penalties_saved: '扑出点球',

  // Seed stats
  team: '球队', season: '赛季',
  shots: '射门',

  // Meta
  nationality: '国籍', age: '年龄', position: '位置', height: '身高',
  club: '俱乐部', number: '号码', foot: '惯用脚', birth: '出生日期',
  value: '身价', bio: '简介', strengths: '特点',
};

/** Get Chinese label for a stat key, fallback to the key itself */
export function label(key: string): string {
  return STAT_LABELS[key] || key.replace(/_/g, ' ');
}

// ---- Position → Chinese ----
export const POSITION_LABELS: Record<string, string> = {
  GK: '门将', DF: '后卫', MF: '中场', FW: '前锋',
  Goalkeeper: '门将', Defender: '后卫', Midfielder: '中场', Forward: '前锋',
};

// ---- Tab labels ----
export const TAB_LABELS: Record<string, string> = {
  standard: '综合', shooting: '射门', passing: '传球',
  defensive: '防守', possession: '盘带', gca: '创造',
  goalkeeper: '门将',
};

// ---- Metric group display names ----
export const METRIC_GROUPS: Record<string, { name: string; keys: string[] }> = {
  attack: { name: '进攻', keys: ['goals', 'assists', 'shots_total', 'shots_on_target', 'shot_accuracy', 'xg'] },
  passing: { name: '传球', keys: ['pass_accuracy', 'key_passes', 'progressive_passes', 'passes_completed'] },
  dribble: { name: '盘带', keys: ['dribble_success_pct', 'dribbles_completed', 'progressive_carries'] },
  defense: { name: '防守', keys: ['tackles', 'interceptions', 'clearances', 'aerial_win_pct'] },
};
