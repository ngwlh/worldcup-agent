"""
Real 2022 World Cup seed data — provides instant display without crawling.
Matches, lineups, standings for Qatar 2022.
"""

MATCHES_2022 = [
    # Group A
    {"match_id": "a1", "season": 2022, "stage": "A组", "date": "2022-11-20", "venue": "阿尔贝特体育场", "home_team": "卡塔尔", "away_team": "厄瓜多尔", "home_score": 0, "away_score": 2, "home_flag": "🇶🇦", "away_flag": "🇪🇨", "status": "finished"},
    {"match_id": "a2", "season": 2022, "stage": "A组", "date": "2022-11-21", "venue": "阿尔图马马体育场", "home_team": "塞内加尔", "away_team": "荷兰", "home_score": 0, "away_score": 2, "home_flag": "🇸🇳", "away_flag": "🇳🇱", "status": "finished"},
    {"match_id": "a3", "season": 2022, "stage": "A组", "date": "2022-11-25", "venue": "阿尔图马马体育场", "home_team": "卡塔尔", "away_team": "塞内加尔", "home_score": 1, "away_score": 3, "home_flag": "🇶🇦", "away_flag": "🇸🇳", "status": "finished"},
    {"match_id": "a4", "season": 2022, "stage": "A组", "date": "2022-11-25", "venue": "哈里法国际体育场", "home_team": "荷兰", "away_team": "厄瓜多尔", "home_score": 1, "away_score": 1, "home_flag": "🇳🇱", "away_flag": "🇪🇨", "status": "finished"},
    {"match_id": "a5", "season": 2022, "stage": "A组", "date": "2022-11-29", "venue": "阿尔贝特体育场", "home_team": "荷兰", "away_team": "卡塔尔", "home_score": 2, "away_score": 0, "home_flag": "🇳🇱", "away_flag": "🇶🇦", "status": "finished"},
    {"match_id": "a6", "season": 2022, "stage": "A组", "date": "2022-11-29", "venue": "哈里法国际体育场", "home_team": "厄瓜多尔", "away_team": "塞内加尔", "home_score": 1, "away_score": 2, "home_flag": "🇪🇨", "away_flag": "🇸🇳", "status": "finished"},
    # Group B
    {"match_id": "b1", "season": 2022, "stage": "B组", "date": "2022-11-21", "venue": "哈里法国际体育场", "home_team": "英格兰", "away_team": "伊朗", "home_score": 6, "away_score": 2, "home_flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "away_flag": "🇮🇷", "status": "finished"},
    {"match_id": "b2", "season": 2022, "stage": "B组", "date": "2022-11-21", "venue": "艾哈迈德·本·阿里体育场", "home_team": "美国", "away_team": "威尔士", "home_score": 1, "away_score": 1, "home_flag": "🇺🇸", "away_flag": "🏴󠁧󠁢󠁷󠁬󠁳󠁿", "status": "finished"},
    {"match_id": "b3", "season": 2022, "stage": "B组", "date": "2022-11-25", "venue": "阿尔贝特体育场", "home_team": "威尔士", "away_team": "伊朗", "home_score": 0, "away_score": 2, "home_flag": "🏴󠁧󠁢󠁷󠁬󠁳󠁿", "away_flag": "🇮🇷", "status": "finished"},
    {"match_id": "b4", "season": 2022, "stage": "B组", "date": "2022-11-25", "venue": "阿尔图马马体育场", "home_team": "英格兰", "away_team": "美国", "home_score": 0, "away_score": 0, "home_flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "away_flag": "🇺🇸", "status": "finished"},
    {"match_id": "b5", "season": 2022, "stage": "B组", "date": "2022-11-29", "venue": "艾哈迈德·本·阿里体育场", "home_team": "威尔士", "away_team": "英格兰", "home_score": 0, "away_score": 3, "home_flag": "🏴󠁧󠁢󠁷󠁬󠁳󠁿", "away_flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "status": "finished"},
    {"match_id": "b6", "season": 2022, "stage": "B组", "date": "2022-11-29", "venue": "阿尔图马马体育场", "home_team": "伊朗", "away_team": "美国", "home_score": 0, "away_score": 1, "home_flag": "🇮🇷", "away_flag": "🇺🇸", "status": "finished"},
    # Group C
    {"match_id": "c1", "season": 2022, "stage": "C组", "date": "2022-11-22", "venue": "卢赛尔体育场", "home_team": "阿根廷", "away_team": "沙特阿拉伯", "home_score": 1, "away_score": 2, "home_flag": "🇦🇷", "away_flag": "🇸🇦", "status": "finished"},
    {"match_id": "c2", "season": 2022, "stage": "C组", "date": "2022-11-22", "venue": "974体育场", "home_team": "墨西哥", "away_team": "波兰", "home_score": 0, "away_score": 0, "home_flag": "🇲🇽", "away_flag": "🇵🇱", "status": "finished"},
    {"match_id": "c3", "season": 2022, "stage": "C组", "date": "2022-11-26", "venue": "教育城体育场", "home_team": "波兰", "away_team": "沙特阿拉伯", "home_score": 2, "away_score": 0, "home_flag": "🇵🇱", "away_flag": "🇸🇦", "status": "finished"},
    {"match_id": "c4", "season": 2022, "stage": "C组", "date": "2022-11-26", "venue": "卢赛尔体育场", "home_team": "阿根廷", "away_team": "墨西哥", "home_score": 2, "away_score": 0, "home_flag": "🇦🇷", "away_flag": "🇲🇽", "status": "finished"},
    {"match_id": "c5", "season": 2022, "stage": "C组", "date": "2022-11-30", "venue": "974体育场", "home_team": "波兰", "away_team": "阿根廷", "home_score": 0, "away_score": 2, "home_flag": "🇵🇱", "away_flag": "🇦🇷", "status": "finished"},
    {"match_id": "c6", "season": 2022, "stage": "C组", "date": "2022-11-30", "venue": "卢赛尔体育场", "home_team": "沙特阿拉伯", "away_team": "墨西哥", "home_score": 1, "away_score": 2, "home_flag": "🇸🇦", "away_flag": "🇲🇽", "status": "finished"},
    # Group D
    {"match_id": "d1", "season": 2022, "stage": "D组", "date": "2022-11-22", "venue": "教育城体育场", "home_team": "丹麦", "away_team": "突尼斯", "home_score": 0, "away_score": 0, "home_flag": "🇩🇰", "away_flag": "🇹🇳", "status": "finished"},
    {"match_id": "d2", "season": 2022, "stage": "D组", "date": "2022-11-22", "venue": "贾努布体育场", "home_team": "法国", "away_team": "澳大利亚", "home_score": 4, "away_score": 1, "home_flag": "🇫🇷", "away_flag": "🇦🇺", "status": "finished"},
    {"match_id": "d3", "season": 2022, "stage": "D组", "date": "2022-11-26", "venue": "974体育场", "home_team": "突尼斯", "away_team": "澳大利亚", "home_score": 0, "away_score": 1, "home_flag": "🇹🇳", "away_flag": "🇦🇺", "status": "finished"},
    {"match_id": "d4", "season": 2022, "stage": "D组", "date": "2022-11-26", "venue": "974体育场", "home_team": "法国", "away_team": "丹麦", "home_score": 2, "away_score": 1, "home_flag": "🇫🇷", "away_flag": "🇩🇰", "status": "finished"},
    {"match_id": "d5", "season": 2022, "stage": "D组", "date": "2022-11-30", "venue": "教育城体育场", "home_team": "突尼斯", "away_team": "法国", "home_score": 1, "away_score": 0, "home_flag": "🇹🇳", "away_flag": "🇫🇷", "status": "finished"},
    {"match_id": "d6", "season": 2022, "stage": "D组", "date": "2022-11-30", "venue": "贾努布体育场", "home_team": "澳大利亚", "away_team": "丹麦", "home_score": 1, "away_score": 0, "home_flag": "🇦🇺", "away_flag": "🇩🇰", "status": "finished"},
    # Group E
    {"match_id": "e1", "season": 2022, "stage": "E组", "date": "2022-11-23", "venue": "哈里法国际体育场", "home_team": "德国", "away_team": "日本", "home_score": 1, "away_score": 2, "home_flag": "🇩🇪", "away_flag": "🇯🇵", "status": "finished"},
    {"match_id": "e2", "season": 2022, "stage": "E组", "date": "2022-11-23", "venue": "阿尔图马马体育场", "home_team": "西班牙", "away_team": "哥斯达黎加", "home_score": 7, "away_score": 0, "home_flag": "🇪🇸", "away_flag": "🇨🇷", "status": "finished"},
    {"match_id": "e3", "season": 2022, "stage": "E组", "date": "2022-11-27", "venue": "阿尔图马马体育场", "home_team": "日本", "away_team": "哥斯达黎加", "home_score": 0, "away_score": 1, "home_flag": "🇯🇵", "away_flag": "🇨🇷", "status": "finished"},
    {"match_id": "e4", "season": 2022, "stage": "E组", "date": "2022-11-27", "venue": "阿尔贝特体育场", "home_team": "西班牙", "away_team": "德国", "home_score": 1, "away_score": 1, "home_flag": "🇪🇸", "away_flag": "🇩🇪", "status": "finished"},
    {"match_id": "e5", "season": 2022, "stage": "E组", "date": "2022-12-01", "venue": "哈里法国际体育场", "home_team": "日本", "away_team": "西班牙", "home_score": 2, "away_score": 1, "home_flag": "🇯🇵", "away_flag": "🇪🇸", "status": "finished"},
    {"match_id": "e6", "season": 2022, "stage": "E组", "date": "2022-12-01", "venue": "阿尔贝特体育场", "home_team": "哥斯达黎加", "away_team": "德国", "home_score": 2, "away_score": 4, "home_flag": "🇨🇷", "away_flag": "🇩🇪", "status": "finished"},
    # Group F
    {"match_id": "f1", "season": 2022, "stage": "F组", "date": "2022-11-23", "venue": "阿尔贝特体育场", "home_team": "摩洛哥", "away_team": "克罗地亚", "home_score": 0, "away_score": 0, "home_flag": "🇲🇦", "away_flag": "🇭🇷", "status": "finished"},
    {"match_id": "f2", "season": 2022, "stage": "F组", "date": "2022-11-23", "venue": "艾哈迈德·本·阿里体育场", "home_team": "比利时", "away_team": "加拿大", "home_score": 1, "away_score": 0, "home_flag": "🇧🇪", "away_flag": "🇨🇦", "status": "finished"},
    {"match_id": "f3", "season": 2022, "stage": "F组", "date": "2022-11-27", "venue": "阿尔图马马体育场", "home_team": "比利时", "away_team": "摩洛哥", "home_score": 0, "away_score": 2, "home_flag": "🇧🇪", "away_flag": "🇲🇦", "status": "finished"},
    {"match_id": "f4", "season": 2022, "stage": "F组", "date": "2022-11-27", "venue": "哈里法国际体育场", "home_team": "克罗地亚", "away_team": "加拿大", "home_score": 4, "away_score": 1, "home_flag": "🇭🇷", "away_flag": "🇨🇦", "status": "finished"},
    {"match_id": "f5", "season": 2022, "stage": "F组", "date": "2022-12-01", "venue": "阿尔图马马体育场", "home_team": "克罗地亚", "away_team": "比利时", "home_score": 0, "away_score": 0, "home_flag": "🇭🇷", "away_flag": "🇧🇪", "status": "finished"},
    {"match_id": "f6", "season": 2022, "stage": "F组", "date": "2022-12-01", "venue": "哈里法国际体育场", "home_team": "加拿大", "away_team": "摩洛哥", "home_score": 1, "away_score": 2, "home_flag": "🇨🇦", "away_flag": "🇲🇦", "status": "finished"},
    # Group G
    {"match_id": "g1", "season": 2022, "stage": "G组", "date": "2022-11-24", "venue": "贾努布体育场", "home_team": "瑞士", "away_team": "喀麦隆", "home_score": 1, "away_score": 0, "home_flag": "🇨🇭", "away_flag": "🇨🇲", "status": "finished"},
    {"match_id": "g2", "season": 2022, "stage": "G组", "date": "2022-11-24", "venue": "卢赛尔体育场", "home_team": "巴西", "away_team": "塞尔维亚", "home_score": 2, "away_score": 0, "home_flag": "🇧🇷", "away_flag": "🇷🇸", "status": "finished"},
    {"match_id": "g3", "season": 2022, "stage": "G组", "date": "2022-11-28", "venue": "贾努布体育场", "home_team": "喀麦隆", "away_team": "塞尔维亚", "home_score": 3, "away_score": 3, "home_flag": "🇨🇲", "away_flag": "🇷🇸", "status": "finished"},
    {"match_id": "g4", "season": 2022, "stage": "G组", "date": "2022-11-28", "venue": "974体育场", "home_team": "巴西", "away_team": "瑞士", "home_score": 1, "away_score": 0, "home_flag": "🇧🇷", "away_flag": "🇨🇭", "status": "finished"},
    {"match_id": "g5", "season": 2022, "stage": "G组", "date": "2022-12-02", "venue": "974体育场", "home_team": "塞尔维亚", "away_team": "瑞士", "home_score": 2, "away_score": 3, "home_flag": "🇷🇸", "away_flag": "🇨🇭", "status": "finished"},
    {"match_id": "g6", "season": 2022, "stage": "G组", "date": "2022-12-02", "venue": "卢赛尔体育场", "home_team": "喀麦隆", "away_team": "巴西", "home_score": 1, "away_score": 0, "home_flag": "🇨🇲", "away_flag": "🇧🇷", "status": "finished"},
    # Group H
    {"match_id": "h1", "season": 2022, "stage": "H组", "date": "2022-11-24", "venue": "教育城体育场", "home_team": "乌拉圭", "away_team": "韩国", "home_score": 0, "away_score": 0, "home_flag": "🇺🇾", "away_flag": "🇰🇷", "status": "finished"},
    {"match_id": "h2", "season": 2022, "stage": "H组", "date": "2022-11-24", "venue": "974体育场", "home_team": "葡萄牙", "away_team": "加纳", "home_score": 3, "away_score": 2, "home_flag": "🇵🇹", "away_flag": "🇬🇭", "status": "finished"},
    {"match_id": "h3", "season": 2022, "stage": "H组", "date": "2022-11-28", "venue": "教育城体育场", "home_team": "韩国", "away_team": "加纳", "home_score": 2, "away_score": 3, "home_flag": "🇰🇷", "away_flag": "🇬🇭", "status": "finished"},
    {"match_id": "h4", "season": 2022, "stage": "H组", "date": "2022-11-28", "venue": "卢赛尔体育场", "home_team": "葡萄牙", "away_team": "乌拉圭", "home_score": 2, "away_score": 0, "home_flag": "🇵🇹", "away_flag": "🇺🇾", "status": "finished"},
    {"match_id": "h5", "season": 2022, "stage": "H组", "date": "2022-12-02", "venue": "贾努布体育场", "home_team": "加纳", "away_team": "乌拉圭", "home_score": 0, "away_score": 2, "home_flag": "🇬🇭", "away_flag": "🇺🇾", "status": "finished"},
    {"match_id": "h6", "season": 2022, "stage": "H组", "date": "2022-12-02", "venue": "教育城体育场", "home_team": "韩国", "away_team": "葡萄牙", "home_score": 2, "away_score": 1, "home_flag": "🇰🇷", "away_flag": "🇵🇹", "status": "finished"},
    # Round of 16
    {"match_id": "r16_1", "season": 2022, "stage": "1/8决赛", "date": "2022-12-03", "venue": "哈里法国际体育场", "home_team": "荷兰", "away_team": "美国", "home_score": 3, "away_score": 1, "home_flag": "🇳🇱", "away_flag": "🇺🇸", "status": "finished"},
    {"match_id": "r16_2", "season": 2022, "stage": "1/8决赛", "date": "2022-12-03", "venue": "艾哈迈德·本·阿里体育场", "home_team": "阿根廷", "away_team": "澳大利亚", "home_score": 2, "away_score": 1, "home_flag": "🇦🇷", "away_flag": "🇦🇺", "status": "finished"},
    {"match_id": "r16_3", "season": 2022, "stage": "1/8决赛", "date": "2022-12-04", "venue": "阿尔图马马体育场", "home_team": "法国", "away_team": "波兰", "home_score": 3, "away_score": 1, "home_flag": "🇫🇷", "away_flag": "🇵🇱", "status": "finished"},
    {"match_id": "r16_4", "season": 2022, "stage": "1/8决赛", "date": "2022-12-04", "venue": "阿尔贝特体育场", "home_team": "英格兰", "away_team": "塞内加尔", "home_score": 3, "away_score": 0, "home_flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "away_flag": "🇸🇳", "status": "finished"},
    {"match_id": "r16_5", "season": 2022, "stage": "1/8决赛", "date": "2022-12-05", "venue": "贾努布体育场", "home_team": "日本", "away_team": "克罗地亚", "home_score": 1, "away_score": 1, "home_flag": "🇯🇵", "away_flag": "🇭🇷", "status": "finished"},
    {"match_id": "r16_6", "season": 2022, "stage": "1/8决赛", "date": "2022-12-05", "venue": "974体育场", "home_team": "巴西", "away_team": "韩国", "home_score": 4, "away_score": 1, "home_flag": "🇧🇷", "away_flag": "🇰🇷", "status": "finished"},
    {"match_id": "r16_7", "season": 2022, "stage": "1/8决赛", "date": "2022-12-06", "venue": "教育城体育场", "home_team": "摩洛哥", "away_team": "西班牙", "home_score": 0, "away_score": 0, "home_flag": "🇲🇦", "away_flag": "🇪🇸", "status": "finished"},
    {"match_id": "r16_8", "season": 2022, "stage": "1/8决赛", "date": "2022-12-06", "venue": "卢赛尔体育场", "home_team": "葡萄牙", "away_team": "瑞士", "home_score": 6, "away_score": 1, "home_flag": "🇵🇹", "away_flag": "🇨🇭", "status": "finished"},
    # Quarter-finals
    {"match_id": "qf1", "season": 2022, "stage": "1/4决赛", "date": "2022-12-09", "venue": "教育城体育场", "home_team": "克罗地亚", "away_team": "巴西", "home_score": 1, "away_score": 1, "home_flag": "🇭🇷", "away_flag": "🇧🇷", "status": "finished"},
    {"match_id": "qf2", "season": 2022, "stage": "1/4决赛", "date": "2022-12-09", "venue": "卢赛尔体育场", "home_team": "荷兰", "away_team": "阿根廷", "home_score": 2, "away_score": 2, "home_flag": "🇳🇱", "away_flag": "🇦🇷", "status": "finished"},
    {"match_id": "qf3", "season": 2022, "stage": "1/4决赛", "date": "2022-12-10", "venue": "阿尔图马马体育场", "home_team": "摩洛哥", "away_team": "葡萄牙", "home_score": 1, "away_score": 0, "home_flag": "🇲🇦", "away_flag": "🇵🇹", "status": "finished"},
    {"match_id": "qf4", "season": 2022, "stage": "1/4决赛", "date": "2022-12-10", "venue": "阿尔贝特体育场", "home_team": "英格兰", "away_team": "法国", "home_score": 1, "away_score": 2, "home_flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "away_flag": "🇫🇷", "status": "finished"},
    # Semi-finals
    {"match_id": "sf1", "season": 2022, "stage": "半决赛", "date": "2022-12-13", "venue": "卢赛尔体育场", "home_team": "阿根廷", "away_team": "克罗地亚", "home_score": 3, "away_score": 0, "home_flag": "🇦🇷", "away_flag": "🇭🇷", "status": "finished"},
    {"match_id": "sf2", "season": 2022, "stage": "半决赛", "date": "2022-12-14", "venue": "阿尔贝特体育场", "home_team": "法国", "away_team": "摩洛哥", "home_score": 2, "away_score": 0, "home_flag": "🇫🇷", "away_flag": "🇲🇦", "status": "finished"},
    # Third place
    {"match_id": "tp1", "season": 2022, "stage": "季军赛", "date": "2022-12-17", "venue": "哈里法国际体育场", "home_team": "克罗地亚", "away_team": "摩洛哥", "home_score": 2, "away_score": 1, "home_flag": "🇭🇷", "away_flag": "🇲🇦", "status": "finished"},
    # Final
    {"match_id": "final", "season": 2022, "stage": "决赛", "date": "2022-12-18", "venue": "卢赛尔体育场", "home_team": "阿根廷", "away_team": "法国", "home_score": 3, "away_score": 3, "home_flag": "🇦🇷", "away_flag": "🇫🇷", "status": "finished"},
]

# Group stage final standings
STANDINGS_2022 = [
    {
        "group_name": "A组", "season": 2022,
        "teams": [
            {"position": 1, "team": "荷兰", "flag": "🇳🇱", "played": 3, "won": 2, "drawn": 1, "lost": 0, "goals_for": 5, "goals_against": 1, "goal_diff": 4, "points": 7},
            {"position": 2, "team": "塞内加尔", "flag": "🇸🇳", "played": 3, "won": 2, "drawn": 0, "lost": 1, "goals_for": 5, "goals_against": 4, "goal_diff": 1, "points": 6},
            {"position": 3, "team": "厄瓜多尔", "flag": "🇪🇨", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 4, "goals_against": 3, "goal_diff": 1, "points": 4},
            {"position": 4, "team": "卡塔尔", "flag": "🇶🇦", "played": 3, "won": 0, "drawn": 0, "lost": 3, "goals_for": 1, "goals_against": 7, "goal_diff": -6, "points": 0},
        ],
    },
    {
        "group_name": "B组", "season": 2022,
        "teams": [
            {"position": 1, "team": "英格兰", "flag": "🇬🇧", "played": 3, "won": 2, "drawn": 1, "lost": 0, "goals_for": 9, "goals_against": 2, "goal_diff": 7, "points": 7},
            {"position": 2, "team": "美国", "flag": "🇺🇸", "played": 3, "won": 1, "drawn": 2, "lost": 0, "goals_for": 2, "goals_against": 1, "goal_diff": 1, "points": 5},
            {"position": 3, "team": "伊朗", "flag": "🇮🇷", "played": 3, "won": 1, "drawn": 0, "lost": 2, "goals_for": 4, "goals_against": 7, "goal_diff": -3, "points": 3},
            {"position": 4, "team": "威尔士", "flag": "🏴󠁧󠁢󠁷󠁬󠁳󠁿", "played": 3, "won": 0, "drawn": 1, "lost": 2, "goals_for": 1, "goals_against": 6, "goal_diff": -5, "points": 1},
        ],
    },
    {
        "group_name": "C组", "season": 2022,
        "teams": [
            {"position": 1, "team": "阿根廷", "flag": "🇦🇷", "played": 3, "won": 2, "drawn": 0, "lost": 1, "goals_for": 5, "goals_against": 2, "goal_diff": 3, "points": 6},
            {"position": 2, "team": "波兰", "flag": "🇵🇱", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 2, "goals_against": 2, "goal_diff": 0, "points": 4},
            {"position": 3, "team": "墨西哥", "flag": "🇲🇽", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 2, "goals_against": 3, "goal_diff": -1, "points": 4},
            {"position": 4, "team": "沙特阿拉伯", "flag": "🇸🇦", "played": 3, "won": 1, "drawn": 0, "lost": 2, "goals_for": 3, "goals_against": 5, "goal_diff": -2, "points": 3},
        ],
    },
    {
        "group_name": "D组", "season": 2022,
        "teams": [
            {"position": 1, "team": "法国", "flag": "🇫🇷", "played": 3, "won": 2, "drawn": 0, "lost": 1, "goals_for": 6, "goals_against": 3, "goal_diff": 3, "points": 6},
            {"position": 2, "team": "澳大利亚", "flag": "🇦🇺", "played": 3, "won": 2, "drawn": 0, "lost": 1, "goals_for": 3, "goals_against": 4, "goal_diff": -1, "points": 6},
            {"position": 3, "team": "突尼斯", "flag": "🇹🇳", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 1, "goals_against": 1, "goal_diff": 0, "points": 4},
            {"position": 4, "team": "丹麦", "flag": "🇩🇰", "played": 3, "won": 0, "drawn": 1, "lost": 2, "goals_for": 1, "goals_against": 3, "goal_diff": -2, "points": 1},
        ],
    },
    {
        "group_name": "E组", "season": 2022,
        "teams": [
            {"position": 1, "team": "日本", "flag": "🇯🇵", "played": 3, "won": 2, "drawn": 0, "lost": 1, "goals_for": 4, "goals_against": 3, "goal_diff": 1, "points": 6},
            {"position": 2, "team": "西班牙", "flag": "🇪🇸", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 9, "goals_against": 3, "goal_diff": 6, "points": 4},
            {"position": 3, "team": "德国", "flag": "🇩🇪", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 6, "goals_against": 5, "goal_diff": 1, "points": 4},
            {"position": 4, "team": "哥斯达黎加", "flag": "🇨🇷", "played": 3, "won": 1, "drawn": 0, "lost": 2, "goals_for": 3, "goals_against": 11, "goal_diff": -8, "points": 3},
        ],
    },
    {
        "group_name": "F组", "season": 2022,
        "teams": [
            {"position": 1, "team": "摩洛哥", "flag": "🇲🇦", "played": 3, "won": 2, "drawn": 1, "lost": 0, "goals_for": 4, "goals_against": 1, "goal_diff": 3, "points": 7},
            {"position": 2, "team": "克罗地亚", "flag": "🇭🇷", "played": 3, "won": 1, "drawn": 2, "lost": 0, "goals_for": 4, "goals_against": 1, "goal_diff": 3, "points": 5},
            {"position": 3, "team": "比利时", "flag": "🇧🇪", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 1, "goals_against": 2, "goal_diff": -1, "points": 4},
            {"position": 4, "team": "加拿大", "flag": "🇨🇦", "played": 3, "won": 0, "drawn": 0, "lost": 3, "goals_for": 2, "goals_against": 7, "goal_diff": -5, "points": 0},
        ],
    },
    {
        "group_name": "G组", "season": 2022,
        "teams": [
            {"position": 1, "team": "巴西", "flag": "🇧🇷", "played": 3, "won": 2, "drawn": 0, "lost": 1, "goals_for": 3, "goals_against": 1, "goal_diff": 2, "points": 6},
            {"position": 2, "team": "瑞士", "flag": "🇨🇭", "played": 3, "won": 2, "drawn": 0, "lost": 1, "goals_for": 4, "goals_against": 3, "goal_diff": 1, "points": 6},
            {"position": 3, "team": "喀麦隆", "flag": "🇨🇲", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 4, "goals_against": 4, "goal_diff": 0, "points": 4},
            {"position": 4, "team": "塞尔维亚", "flag": "🇷🇸", "played": 3, "won": 0, "drawn": 1, "lost": 2, "goals_for": 5, "goals_against": 8, "goal_diff": -3, "points": 1},
        ],
    },
    {
        "group_name": "H组", "season": 2022,
        "teams": [
            {"position": 1, "team": "葡萄牙", "flag": "🇵🇹", "played": 3, "won": 2, "drawn": 0, "lost": 1, "goals_for": 6, "goals_against": 4, "goal_diff": 2, "points": 6},
            {"position": 2, "team": "韩国", "flag": "🇰🇷", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 4, "goals_against": 4, "goal_diff": 0, "points": 4},
            {"position": 3, "team": "乌拉圭", "flag": "🇺🇾", "played": 3, "won": 1, "drawn": 1, "lost": 1, "goals_for": 2, "goals_against": 2, "goal_diff": 0, "points": 4},
            {"position": 4, "team": "加纳", "flag": "🇬🇭", "played": 3, "won": 1, "drawn": 0, "lost": 2, "goals_for": 5, "goals_against": 7, "goal_diff": -2, "points": 3},
        ],
    },
]

# Top scorer data
TOP_SCORERS_2022 = [
    {"player": "基利安·姆巴佩", "team": "法国", "flag": "🇫🇷", "goals": 8, "assists": 2, "matches": 7, "minutes": 597},
    {"player": "利昂内尔·梅西", "team": "阿根廷", "flag": "🇦🇷", "goals": 7, "assists": 3, "matches": 7, "minutes": 690},
    {"player": "奥利维耶·吉鲁", "team": "法国", "flag": "🇫🇷", "goals": 4, "assists": 0, "matches": 6, "minutes": 423},
    {"player": "胡利安·阿尔瓦雷斯", "team": "阿根廷", "flag": "🇦🇷", "goals": 4, "assists": 0, "matches": 7, "minutes": 467},
    {"player": "马库斯·拉什福德", "team": "英格兰", "flag": "🇬🇧", "goals": 3, "assists": 0, "matches": 5, "minutes": 137},
    {"player": "布卡约·萨卡", "team": "英格兰", "flag": "🇬🇧", "goals": 3, "assists": 0, "matches": 4, "minutes": 292},
    {"player": "恩纳·瓦伦西亚", "team": "厄瓜多尔", "flag": "🇪🇨", "goals": 3, "assists": 0, "matches": 3, "minutes": 256},
    {"player": "里沙利松", "team": "巴西", "flag": "🇧🇷", "goals": 3, "assists": 0, "matches": 4, "minutes": 326},
    {"player": "贡萨洛·拉莫斯", "team": "葡萄牙", "flag": "🇵🇹", "goals": 3, "assists": 1, "matches": 4, "minutes": 153},
    {"player": "科迪·加克波", "team": "荷兰", "flag": "🇳🇱", "goals": 3, "assists": 0, "matches": 5, "minutes": 453},
]

# Key player stats
PLAYERS_2022 = [
    {"name": "利昂内尔·梅西", "nationality": "阿根廷", "age": 35, "position": "右边锋", "club": "巴黎圣日耳曼", "team": "阿根廷", "flag": "🇦🇷",
     "goals": 7, "assists": 3, "appearances": 7, "minutes": 690, "rating": 8.25, "shots": 32, "shots_on_target": 18, "pass_accuracy": 84.0},
    {"name": "基利安·姆巴佩", "nationality": "法国", "age": 23, "position": "左边锋", "club": "巴黎圣日耳曼", "team": "法国", "flag": "🇫🇷",
     "goals": 8, "assists": 2, "appearances": 7, "minutes": 597, "rating": 8.10, "shots": 31, "shots_on_target": 15, "pass_accuracy": 82.0},
    {"name": "克里斯蒂亚诺·罗纳尔多", "nationality": "葡萄牙", "age": 37, "position": "中锋", "club": "曼联", "team": "葡萄牙", "flag": "🇵🇹",
     "goals": 1, "assists": 0, "appearances": 5, "minutes": 290, "rating": 6.85, "shots": 10, "shots_on_target": 3, "pass_accuracy": 80.0},
    {"name": "内马尔", "nationality": "巴西", "age": 30, "position": "左边锋", "club": "巴黎圣日耳曼", "team": "巴西", "flag": "🇧🇷",
     "goals": 2, "assists": 1, "appearances": 3, "minutes": 187, "rating": 7.50, "shots": 9, "shots_on_target": 5, "pass_accuracy": 79.0},
]

# Starting lineups for the final
FINAL_LINEUPS = {
    "阿根廷": {
        "formation": "4-3-3",
        "starting_xi": [
            {"name": "埃米利亚诺·马丁内斯", "number": 23, "position": "门将"},
            {"name": "纳韦尔·莫利纳", "number": 26, "position": "右后卫"},
            {"name": "克里斯蒂安·罗梅罗", "number": 13, "position": "中后卫"},
            {"name": "尼古拉斯·奥塔门迪", "number": 19, "position": "中后卫"},
            {"name": "尼古拉斯·塔利亚菲科", "number": 3, "position": "左后卫"},
            {"name": "罗德里戈·德保罗", "number": 7, "position": "中场"},
            {"name": "恩佐·费尔南德斯", "number": 24, "position": "中场"},
            {"name": "亚历克西斯·麦卡利斯特", "number": 20, "position": "中场"},
            {"name": "安赫尔·迪马利亚", "number": 11, "position": "右边锋"},
            {"name": "利昂内尔·梅西", "number": 10, "position": "中锋"},
            {"name": "胡利安·阿尔瓦雷斯", "number": 9, "position": "左边锋"},
        ],
        "substitutes": [
            {"name": "莱安德罗·帕雷德斯", "number": 5, "position": "中场"},
            {"name": "劳塔罗·马丁内斯", "number": 22, "position": "前锋"},
            {"name": "马科斯·阿库尼亚", "number": 8, "position": "后卫"},
            {"name": "贡萨洛·蒙铁尔", "number": 4, "position": "后卫"},
            {"name": "保罗·迪巴拉", "number": 21, "position": "前锋"},
        ],
        "coach": "利昂内尔·斯卡洛尼",
    },
    "法国": {
        "formation": "4-3-3",
        "starting_xi": [
            {"name": "雨果·洛里斯", "number": 1, "position": "门将"},
            {"name": "朱尔·孔德", "number": 5, "position": "右后卫"},
            {"name": "拉斐尔·瓦拉内", "number": 4, "position": "中后卫"},
            {"name": "达约·于帕梅卡诺", "number": 18, "position": "中后卫"},
            {"name": "特奥·埃尔南德斯", "number": 22, "position": "左后卫"},
            {"name": "奥雷利安·楚阿梅尼", "number": 8, "position": "中场"},
            {"name": "安托万·格列兹曼", "number": 7, "position": "中场"},
            {"name": "阿德里安·拉比奥", "number": 14, "position": "中场"},
            {"name": "奥斯曼·登贝莱", "number": 11, "position": "右边锋"},
            {"name": "基利安·姆巴佩", "number": 10, "position": "左边锋"},
            {"name": "奥利维耶·吉鲁", "number": 9, "position": "中锋"},
        ],
        "substitutes": [
            {"name": "金斯利·科曼", "number": 20, "position": "前锋"},
            {"name": "兰达尔·科洛·穆阿尼", "number": 12, "position": "前锋"},
            {"name": "马库斯·图拉姆", "number": 26, "position": "前锋"},
            {"name": "爱德华多·卡马文加", "number": 25, "position": "中场"},
            {"name": "优素福·福法纳", "number": 13, "position": "中场"},
        ],
        "coach": "迪迪埃·德尚",
    },
}

FINAL_EVENTS = {
    "goals": [
        {"player": "利昂内尔·梅西", "minute": 23, "penalty": True},
        {"player": "安赫尔·迪马利亚", "minute": 36, "penalty": False},
        {"player": "基利安·姆巴佩", "minute": 80, "penalty": True},
        {"player": "基利安·姆巴佩", "minute": 81, "penalty": False},
        {"player": "利昂内尔·梅西", "minute": 108, "penalty": False},
        {"player": "基利安·姆巴佩", "minute": 118, "penalty": True},
    ],
    "cards": [
        {"player": "恩佐·费尔南德斯", "minute": 45, "card_type": "yellow"},
        {"player": "拉斐尔·瓦拉内", "minute": 55, "card_type": "yellow"},
        {"player": "特奥·埃尔南德斯", "minute": 71, "card_type": "yellow"},
        {"player": "马科斯·阿库尼亚", "minute": 90, "card_type": "yellow"},
    ],
}
