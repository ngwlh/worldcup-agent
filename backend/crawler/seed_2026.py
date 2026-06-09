"""
2026 FIFA World Cup data — 12 groups x 4 teams = 48 teams, 104 matches
June 11 – July 19, 2026. Hosts: USA, Canada, Mexico
"""

# ---- VENUES (16 cities) ----
VENUES_2026 = [
    {"id": "mexico_city",  "name": "阿兹台克体育场",       "city": "墨西哥城",   "country": "墨西哥", "lat": 19.303, "lon": -99.150, "capacity": 87523},
    {"id": "guadalajara",  "name": "阿克伦体育场",         "city": "瓜达拉哈拉", "country": "墨西哥", "lat": 20.682, "lon": -103.463,"capacity": 48071},
    {"id": "monterrey",    "name": "BBVA体育场",           "city": "蒙特雷",     "country": "墨西哥", "lat": 25.669, "lon": -100.245,"capacity": 53500},
    {"id": "toronto",      "name": "BMO体育场",            "city": "多伦多",     "country": "加拿大", "lat": 43.633, "lon": -79.419, "capacity": 45000},
    {"id": "vancouver",    "name": "BC广场体育场",         "city": "温哥华",     "country": "加拿大", "lat": 49.277, "lon": -123.112,"capacity": 54500},
    {"id": "new_york",     "name": "大都会人寿体育场",     "city": "纽约/新泽西","country": "美国",   "lat": 40.814, "lon": -74.074, "capacity": 82500},
    {"id": "los_angeles",  "name": "SoFi体育场",           "city": "洛杉矶",     "country": "美国",   "lat": 33.954, "lon": -118.339,"capacity": 70240},
    {"id": "dallas",       "name": "AT&T体育场",           "city": "达拉斯",     "country": "美国",   "lat": 32.747, "lon": -97.095, "capacity": 80000},
    {"id": "miami",        "name": "硬石体育场",           "city": "迈阿密",     "country": "美国",   "lat": 25.958, "lon": -80.239, "capacity": 65326},
    {"id": "atlanta",      "name": "梅赛德斯-奔驰体育场",  "city": "亚特兰大",   "country": "美国",   "lat": 33.756, "lon": -84.401, "capacity": 71000},
    {"id": "boston",       "name": "吉列体育场",           "city": "波士顿",     "country": "美国",   "lat": 42.091, "lon": -71.264, "capacity": 68756},
    {"id": "houston",      "name": "NRG体育场",            "city": "休斯顿",     "country": "美国",   "lat": 29.685, "lon": -95.411, "capacity": 72220},
    {"id": "kansas_city",  "name": "箭头体育场",           "city": "堪萨斯城",   "country": "美国",   "lat": 39.049, "lon": -94.484, "capacity": 76416},
    {"id": "philadelphia", "name": "林肯金融体育场",       "city": "费城",       "country": "美国",   "lat": 39.901, "lon": -75.167, "capacity": 67594},
    {"id": "san_fran",     "name": "李维斯体育场",         "city": "旧金山湾区", "country": "美国",   "lat": 37.403, "lon": -121.970,"capacity": 68500},
    {"id": "seattle",      "name": "流明体育场",           "city": "西雅图",     "country": "美国",   "lat": 47.595, "lon": -122.332,"capacity": 68740},
]

# ---- 12 GROUPS x 4 TEAMS (48 teams) ----
# Based on FIFA rankings and confederation slots projection (June 2026)

GROUP_TEAMS_2026: list[dict] = [
    {"group": "A组", "teams": [
        {"name": "美国",     "flag": "🇺🇸", "rank": 11, "conf": "CONCACAF", "status": "东道主"},
        {"name": "荷兰",     "flag": "🇳🇱", "rank": 6,  "conf": "UEFA",     "status": "已晋级"},
        {"name": "埃及",     "flag": "🇪🇬", "rank": 33, "conf": "CAF",      "status": "已晋级"},
        {"name": "新西兰",   "flag": "🇳🇿", "rank": 89, "conf": "OFC",      "status": "已晋级"}]},
    {"group": "B组", "teams": [
        {"name": "加拿大",   "flag": "🇨🇦", "rank": 31, "conf": "CONCACAF", "status": "东道主"},
        {"name": "法国",     "flag": "🇫🇷", "rank": 2,  "conf": "UEFA",     "status": "已晋级"},
        {"name": "韩国",     "flag": "🇰🇷", "rank": 22, "conf": "AFC",      "status": "已晋级"},
        {"name": "秘鲁",     "flag": "🇵🇪", "rank": 26, "conf": "CONMEBOL", "status": "预测晋级"}]},
    {"group": "C组", "teams": [
        {"name": "阿根廷",   "flag": "🇦🇷", "rank": 1,  "conf": "CONMEBOL", "status": "已晋级"},
        {"name": "葡萄牙",   "flag": "🇵🇹", "rank": 8,  "conf": "UEFA",     "status": "已晋级"},
        {"name": "尼日利亚", "flag": "🇳🇬", "rank": 30, "conf": "CAF",      "status": "已晋级"},
        {"name": "哥斯达黎加","flag": "🇨🇷","rank": 45, "conf": "CONCACAF", "status": "预测晋级"}]},
    {"group": "D组", "teams": [
        {"name": "巴西",     "flag": "🇧🇷", "rank": 3,  "conf": "CONMEBOL", "status": "已晋级"},
        {"name": "德国",     "flag": "🇩🇪", "rank": 12, "conf": "UEFA",     "status": "已晋级"},
        {"name": "伊朗",     "flag": "🇮🇷", "rank": 18, "conf": "AFC",      "status": "已晋级"},
        {"name": "塞尔维亚", "flag": "🇷🇸", "rank": 34, "conf": "UEFA",     "status": "已晋级"}]},
    {"group": "E组", "teams": [
        {"name": "英格兰",   "flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "rank": 4,  "conf": "UEFA",     "status": "已晋级"},
        {"name": "乌拉圭",   "flag": "🇺🇾", "rank": 14, "conf": "CONMEBOL", "status": "已晋级"},
        {"name": "沙特阿拉伯","flag": "🇸🇦","rank": 53, "conf": "AFC",      "status": "已晋级"},
        {"name": "南非",     "flag": "🇿🇦", "rank": 58, "conf": "CAF",      "status": "预测晋级"}]},
    {"group": "F组", "teams": [
        {"name": "西班牙",   "flag": "🇪🇸", "rank": 5,  "conf": "UEFA",     "status": "已晋级"},
        {"name": "克罗地亚", "flag": "🇭🇷", "rank": 9,  "conf": "UEFA",     "status": "已晋级"},
        {"name": "澳大利亚", "flag": "🇦🇺", "rank": 24, "conf": "AFC",      "status": "已晋级"},
        {"name": "加纳",     "flag": "🇬🇭", "rank": 55, "conf": "CAF",      "status": "预测晋级"}]},
    {"group": "G组", "teams": [
        {"name": "意大利",   "flag": "🇮🇹", "rank": 7,  "conf": "UEFA",     "status": "已晋级"},
        {"name": "摩洛哥",   "flag": "🇲🇦", "rank": 13, "conf": "CAF",      "status": "已晋级"},
        {"name": "厄瓜多尔", "flag": "🇪🇨", "rank": 25, "conf": "CONMEBOL", "status": "已晋级"},
        {"name": "卡塔尔",   "flag": "🇶🇦", "rank": 46, "conf": "AFC",      "status": "预测晋级"}]},
    {"group": "H组", "teams": [
        {"name": "墨西哥",   "flag": "🇲🇽", "rank": 15, "conf": "CONCACAF", "status": "东道主"},
        {"name": "比利时",   "flag": "🇧🇪", "rank": 10, "conf": "UEFA",     "status": "已晋级"},
        {"name": "日本",     "flag": "🇯🇵", "rank": 17, "conf": "AFC",      "status": "已晋级"},
        {"name": "智利",     "flag": "🇨🇱", "rank": 32, "conf": "CONMEBOL", "status": "预测晋级"}]},
    {"group": "I组", "teams": [
        {"name": "哥伦比亚", "flag": "🇨🇴", "rank": 16, "conf": "CONMEBOL", "status": "已晋级"},
        {"name": "丹麦",     "flag": "🇩🇰", "rank": 19, "conf": "UEFA",     "status": "已晋级"},
        {"name": "塞内加尔", "flag": "🇸🇳", "rank": 20, "conf": "CAF",      "status": "已晋级"},
        {"name": "波兰",     "flag": "🇵🇱", "rank": 35, "conf": "UEFA",     "status": "已晋级"}]},
    {"group": "J组", "teams": [
        {"name": "瑞士",     "flag": "🇨🇭", "rank": 21, "conf": "UEFA",     "status": "已晋级"},
        {"name": "奥地利",   "flag": "🇦🇹", "rank": 23, "conf": "UEFA",     "status": "已晋级"},
        {"name": "喀麦隆",   "flag": "🇨🇲", "rank": 41, "conf": "CAF",      "status": "已晋级"},
        {"name": "委内瑞拉", "flag": "🇻🇪", "rank": 54, "conf": "CONMEBOL", "status": "预测晋级"}]},
    {"group": "K组", "teams": [
        {"name": "挪威",     "flag": "🇳🇴", "rank": 27, "conf": "UEFA",     "status": "预测晋级"},
        {"name": "乌克兰",   "flag": "🇺🇦", "rank": 28, "conf": "UEFA",     "status": "预测晋级"},
        {"name": "威尔士",   "flag": "🏴󠁧󠁢󠁷󠁬󠁳󠁿", "rank": 29, "conf": "UEFA",     "status": "预测晋级"},
        {"name": "阿尔及利亚","flag": "🇩🇿","rank": 37, "conf": "CAF",      "status": "预测晋级"}]},
    {"group": "L组", "teams": [
        {"name": "匈牙利",   "flag": "🇭🇺", "rank": 36, "conf": "UEFA",     "status": "预测晋级"},
        {"name": "捷克",     "flag": "🇨🇿", "rank": 38, "conf": "UEFA",     "status": "预测晋级"},
        {"name": "希腊",     "flag": "🇬🇷", "rank": 42, "conf": "UEFA",     "status": "预测晋级"},
        {"name": "巴拉圭",   "flag": "🇵🇾", "rank": 48, "conf": "CONMEBOL", "status": "预测晋级"}]},
]

# ---- KEY PLAYERS (100+ players, 48 teams, enriched profiles) ----
KEY_PLAYERS_2026 = [
    # ===== A组 =====
    {"name": "普利西奇",     "flag": "🇺🇸", "nationality": "美国",       "team": "美国",       "age": 27, "birth": "1998-09-18", "height": "173cm", "foot": "右脚", "position": "边锋",   "number": 10, "club": "AC米兰",         "value": "€55M",  "bio": "美国队长，2026世界杯东道主核心，速度快突破犀利，效力AC米兰表现出色", "strengths": ["速度", "盘带", "跑位", "终结"]},
    {"name": "麦肯尼",       "flag": "🇺🇸", "nationality": "美国",       "team": "美国",       "age": 27, "birth": "1998-08-28", "height": "183cm", "foot": "右脚", "position": "中场",   "number": 8,  "club": "尤文图斯",       "value": "€25M",  "bio": "美国中场核心，体能充沛，擅长前插得分和拼抢", "strengths": ["体能", "前插", "头球", "抢断"]},
    {"name": "范戴克",       "flag": "🇳🇱", "nationality": "荷兰",       "team": "荷兰",       "age": 34, "birth": "1991-07-08", "height": "195cm", "foot": "右脚", "position": "中后卫", "number": 4,  "club": "利物浦",         "value": "€30M",  "bio": "荷兰队长，世界顶级中卫，空中优势和领导力出众", "strengths": ["空中对抗", "拦截", "传球", "领导力"]},
    {"name": "德容",         "flag": "🇳🇱", "nationality": "荷兰",       "team": "荷兰",       "age": 29, "birth": "1997-05-12", "height": "181cm", "foot": "右脚", "position": "中场",   "number": 21, "club": "巴塞罗那",       "value": "€75M",  "bio": "郁金香大脑，控球细腻视野开阔，荷兰队攻防转换枢纽", "strengths": ["传球", "控球", "视野", "推进"]},
    {"name": "萨拉赫",       "flag": "🇪🇬", "nationality": "埃及",       "team": "埃及",       "age": 34, "birth": "1992-06-15", "height": "175cm", "foot": "左脚", "position": "右边锋", "number": 10, "club": "利物浦",         "value": "€65M",  "bio": "埃及法老，英超历史级射手，速度与技术兼备的超级边锋", "strengths": ["速度", "射门", "盘带", "跑位"]},
    {"name": "伍德",         "flag": "🇳🇿", "nationality": "新西兰",     "team": "新西兰",     "age": 34, "birth": "1991-12-07", "height": "191cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "诺丁汉森林",     "value": "€8M",   "bio": "新西兰头号射手，高中锋，英超经验丰富，头球能力出色", "strengths": ["头球", "对抗", "抢点"]},

    # ===== B组 =====
    {"name": "阿方索·戴维斯", "flag": "🇨🇦", "nationality": "加拿大",   "team": "加拿大",     "age": 25, "birth": "2000-11-02", "height": "185cm", "foot": "左脚", "position": "左后卫", "number": 19, "club": "拜仁慕尼黑",     "value": "€90M",  "bio": "加拿大足球旗帜，速度惊人的现代边后卫，拜仁主力", "strengths": ["速度", "盘带", "传中", "防守"]},
    {"name": "乔纳森·戴维",   "flag": "🇨🇦", "nationality": "加拿大",   "team": "加拿大",     "age": 26, "birth": "2000-01-14", "height": "180cm", "foot": "右脚", "position": "前锋",   "number": 9,  "club": "里尔",           "value": "€55M",  "bio": "加拿大锋线尖刀，法甲金靴，跑位和终结能力出色", "strengths": ["跑位", "射门", "速度", "串联"]},
    {"name": "姆巴佩",       "flag": "🇫🇷", "nationality": "法国",       "team": "法国",       "age": 27, "birth": "1998-12-20", "height": "178cm", "foot": "右脚", "position": "前锋",   "number": 10, "club": "皇家马德里",     "value": "€220M", "bio": "世界第一球星，速度与终结能力顶级，2026金球奖最大热门", "strengths": ["速度", "射门", "盘带", "跑位", "大心脏"]},
    {"name": "格列兹曼",     "flag": "🇫🇷", "nationality": "法国",       "team": "法国",       "age": 35, "birth": "1991-03-21", "height": "176cm", "foot": "左脚", "position": "前腰",   "number": 7,  "club": "马德里竞技",     "value": "€25M",  "bio": "法国队组织核心，攻守兼备的现代前腰，经验丰富", "strengths": ["传球", "跑位", "防守", "任意球"]},
    {"name": "孙兴慜",       "flag": "🇰🇷", "nationality": "韩国",       "team": "韩国",       "age": 33, "birth": "1992-07-08", "height": "183cm", "foot": "左右脚","position": "前锋",   "number": 7,  "club": "热刺",           "value": "€35M",  "bio": "韩国队长，亚洲历史最佳球员，双脚均衡射术精湛", "strengths": ["射门", "速度", "双足", "跑位"]},
    {"name": "李刚仁",       "flag": "🇰🇷", "nationality": "韩国",       "team": "韩国",       "age": 25, "birth": "2001-02-19", "height": "173cm", "foot": "左脚", "position": "中场",   "number": 10, "club": "巴黎圣日耳曼",   "value": "€30M",  "bio": "韩国中场新核，控球技术细腻，定位球能力突出", "strengths": ["控球", "传球", "任意球"]},
    {"name": "拉帕杜拉",     "flag": "🇵🇪", "nationality": "秘鲁",       "team": "秘鲁",       "age": 36, "birth": "1990-02-07", "height": "178cm", "foot": "左脚", "position": "中锋",   "number": 9,  "club": "卡利亚里",       "value": "€2M",   "bio": "秘鲁头号射手，意甲经验丰富，门前嗅觉灵敏", "strengths": ["抢点", "对抗", "经验"]},

    # ===== C组 =====
    {"name": "梅西",         "flag": "🇦🇷", "nationality": "阿根廷",     "team": "阿根廷",     "age": 38, "birth": "1987-06-24", "height": "170cm", "foot": "左脚", "position": "前锋",   "number": 10, "club": "迈阿密国际",     "value": "€25M",  "bio": "第6届世界杯，历史第一人，2022年率阿根廷夺冠，足球史上最伟大的球员", "strengths": ["盘带", "传球", "射门", "任意球", "视野"]},
    {"name": "劳塔罗",       "flag": "🇦🇷", "nationality": "阿根廷",     "team": "阿根廷",     "age": 28, "birth": "1997-08-22", "height": "174cm", "foot": "右脚", "position": "前锋",   "number": 22, "club": "国际米兰",       "value": "€100M", "bio": "阿根廷锋线杀手，意甲金靴，抢点能力和终结能力顶级", "strengths": ["抢点", "射门", "对抗", "跑位"]},
    {"name": "恩佐·费尔南德斯","flag":"🇦🇷","nationality": "阿根廷",     "team": "阿根廷",     "age": 25, "birth": "2001-01-17", "height": "178cm", "foot": "右脚", "position": "中场",   "number": 24, "club": "切尔西",         "value": "€85M",  "bio": "阿根廷中场发动机，传球精准视野开阔，22年世界杯最佳年轻球员", "strengths": ["传球", "视野", "远射", "控球"]},
    {"name": "莱奥",         "flag": "🇵🇹", "nationality": "葡萄牙",     "team": "葡萄牙",     "age": 27, "birth": "1999-06-10", "height": "188cm", "foot": "右脚", "position": "左边锋", "number": 17, "club": "AC米兰",         "value": "€120M", "bio": "葡萄牙最强边锋，速度与力量兼备，一对一突破能力极强", "strengths": ["速度", "盘带", "射门", "力量"]},
    {"name": "B费",          "flag": "🇵🇹", "nationality": "葡萄牙",     "team": "葡萄牙",     "age": 31, "birth": "1994-09-08", "height": "179cm", "foot": "右脚", "position": "中场",   "number": 8,  "club": "曼联",           "value": "€80M",  "bio": "葡萄牙中场核心，传威胁球能力一流，定位球大师", "strengths": ["传球", "远射", "任意球", "跑动"]},
    {"name": "奥斯梅恩",     "flag": "🇳🇬", "nationality": "尼日利亚",   "team": "尼日利亚",   "age": 27, "birth": "1998-12-29", "height": "186cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "那不勒斯",       "value": "€120M", "bio": "非洲第一中锋，速度力量和射门兼具，超级雄鹰的进攻核心", "strengths": ["速度", "力量", "头球", "射门"]},
    {"name": "纳瓦斯",       "flag": "🇨🇷", "nationality": "哥斯达黎加", "team": "哥斯达黎加", "age": 39, "birth": "1986-12-15", "height": "185cm", "foot": "右脚", "position": "门将",   "number": 1,  "club": "巴黎圣日耳曼",   "value": "€1M",   "bio": "哥斯达黎加传奇门将，三届世界杯主力，大赛经验丰富", "strengths": ["反应", "出击", "经验"]},

    # ===== D组 =====
    {"name": "维尼修斯",     "flag": "🇧🇷", "nationality": "巴西",       "team": "巴西",       "age": 25, "birth": "2000-07-12", "height": "176cm", "foot": "右脚", "position": "左边锋", "number": 7,  "club": "皇家马德里",     "value": "€200M", "bio": "桑巴军团进攻王牌，世界最佳左边锋，盘带突破无解", "strengths": ["盘带", "速度", "传中", "终结"]},
    {"name": "恩德里克",     "flag": "🇧🇷", "nationality": "巴西",       "team": "巴西",       "age": 19, "birth": "2006-07-21", "height": "173cm", "foot": "左脚", "position": "前锋",   "number": 9,  "club": "皇家马德里",     "value": "€120M", "bio": "19岁天才中锋，爆发力惊人，巴西新一代9号", "strengths": ["射门", "爆发力", "对抗", "跑位"]},
    {"name": "罗德里戈",     "flag": "🇧🇷", "nationality": "巴西",       "team": "巴西",       "age": 25, "birth": "2001-01-09", "height": "174cm", "foot": "右脚", "position": "前锋",   "number": 21, "club": "皇家马德里",     "value": "€130M", "bio": "巴西前场多面手，技术精湛射门刁钻，皇马主力", "strengths": ["技术", "射门", "灵活性", "串联"]},
    {"name": "穆西亚拉",     "flag": "🇩🇪", "nationality": "德国",       "team": "德国",       "age": 23, "birth": "2003-02-26", "height": "184cm", "foot": "右脚", "position": "中场",   "number": 10, "club": "拜仁慕尼黑",     "value": "€150M", "bio": "德国战车发动机，盘带细腻创造力强，世界最佳年轻中场之一", "strengths": ["盘带", "传球", "创造力", "进球"]},
    {"name": "维尔茨",       "flag": "🇩🇪", "nationality": "德国",       "team": "德国",       "age": 23, "birth": "2003-05-03", "height": "177cm", "foot": "右脚", "position": "中场",   "number": 17, "club": "勒沃库森",       "value": "€140M", "bio": "药厂核心，天赋异禀的攻击型中场，德国队未来10年大脑", "strengths": ["传球", "创造力", "远射", "跑动"]},
    {"name": "哈弗茨",       "flag": "🇩🇪", "nationality": "德国",       "team": "德国",       "age": 27, "birth": "1999-06-11", "height": "189cm", "foot": "左脚", "position": "前锋",   "number": 7,  "club": "阿森纳",         "value": "€75M",  "bio": "德国锋线多面手，技术和身高兼备，大场面球员", "strengths": ["头球", "跑位", "技术", "串联"]},
    {"name": "塔雷米",       "flag": "🇮🇷", "nationality": "伊朗",       "team": "伊朗",       "age": 33, "birth": "1992-07-18", "height": "187cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "国际米兰",       "value": "€8M",   "bio": "伊朗头号射手，亚洲顶级中锋，在波尔图和国米证明了自己", "strengths": ["对抗", "射门", "头球", "支点"]},
    {"name": "弗拉霍维奇",   "flag": "🇷🇸", "nationality": "塞尔维亚",   "team": "塞尔维亚",   "age": 26, "birth": "2000-01-28", "height": "190cm", "foot": "左脚", "position": "中锋",   "number": 9,  "club": "尤文图斯",       "value": "€60M",  "bio": "塞尔维亚锋霸，左脚射门力量十足，意甲顶级射手", "strengths": ["射门", "力量", "头球", "左脚"]},

    # ===== E组 =====
    {"name": "贝林厄姆",     "flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "nationality": "英格兰", "team": "英格兰", "age": 22, "birth": "2003-06-29", "height": "186cm", "foot": "右脚", "position": "中场",   "number": 10, "club": "皇家马德里",     "value": "€180M", "bio": "三狮军团新核心，攻防全面的现代中场，皇马和英格兰双料大脑", "strengths": ["全能", "进球", "传球", "防守", "领导力"]},
    {"name": "萨卡",         "flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "nationality": "英格兰", "team": "英格兰", "age": 24, "birth": "2001-09-05", "height": "178cm", "foot": "左脚", "position": "右边锋", "number": 7,  "club": "阿森纳",         "value": "€150M", "bio": "枪手核心边锋，内切射门和传中能力顶级，英格兰进攻王牌", "strengths": ["射门", "盘带", "传中", "跑位"]},
    {"name": "凯恩",         "flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "nationality": "英格兰", "team": "英格兰", "age": 32, "birth": "1993-07-28", "height": "188cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "拜仁慕尼黑",     "value": "€90M",  "bio": "英格兰队长，世界顶级中锋，射手和组织兼备的现代9号", "strengths": ["射门", "传球", "支点", "点球"]},
    {"name": "巴尔韦德",     "flag": "🇺🇾", "nationality": "乌拉圭",     "team": "乌拉圭",     "age": 27, "birth": "1998-07-22", "height": "182cm", "foot": "右脚", "position": "中场",   "number": 15, "club": "皇家马德里",     "value": "€130M", "bio": "乌拉圭队长，铁肺中场，远射暴力覆盖范围极大，皇马核心", "strengths": ["远射", "体能", "跑动", "传球"]},
    {"name": "努涅斯",       "flag": "🇺🇾", "nationality": "乌拉圭",     "team": "乌拉圭",     "age": 27, "birth": "1999-06-24", "height": "187cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "利物浦",         "value": "€75M",  "bio": "乌拉圭锋霸，速度力量兼具，冲击力极强的现代中锋", "strengths": ["速度", "力量", "冲击力", "射门"]},
    {"name": "达瓦萨里",     "flag": "🇸🇦", "nationality": "沙特阿拉伯", "team": "沙特阿拉伯", "age": 34, "birth": "1991-08-19", "height": "172cm", "foot": "左脚", "position": "左边锋", "number": 10, "club": "利雅得新月",     "value": "€3M",   "bio": "沙特技术核心，2022世界杯攻破阿根廷球门一战成名", "strengths": ["盘带", "传球", "射门"]},
    {"name": "福斯特",       "flag": "🇿🇦", "nationality": "南非",       "team": "南非",       "age": 25, "birth": "2000-09-01", "height": "180cm", "foot": "右脚", "position": "前锋",   "number": 9,  "club": "伯恩利",         "value": "€12M",  "bio": "南非锋线希望，英冠征战经验，速度见长的前锋", "strengths": ["速度", "突破", "跑位"]},

    # ===== F组 =====
    {"name": "亚马尔",       "flag": "🇪🇸", "nationality": "西班牙",     "team": "西班牙",     "age": 18, "birth": "2007-07-13", "height": "178cm", "foot": "左脚", "position": "右边锋", "number": 19, "club": "巴塞罗那",       "value": "€160M", "bio": "18岁天才少年，欧洲杯冠军核心，左脚内切和传中俱佳的金童奖得主", "strengths": ["盘带", "射门", "传球", "创造力"]},
    {"name": "佩德里",       "flag": "🇪🇸", "nationality": "西班牙",     "team": "西班牙",     "age": 23, "birth": "2002-11-25", "height": "174cm", "foot": "右脚", "position": "中场",   "number": 8,  "club": "巴塞罗那",       "value": "€130M", "bio": "斗牛士节拍器，控球技术大师级，西班牙传控足球的核心", "strengths": ["控球", "传球", "视野", "跑动"]},
    {"name": "罗德里",       "flag": "🇪🇸", "nationality": "西班牙",     "team": "西班牙",     "age": 29, "birth": "1996-06-22", "height": "191cm", "foot": "右脚", "position": "后腰",   "number": 16, "club": "曼城",           "value": "€130M", "bio": "世界第一后腰，攻防转换枢纽，金球奖得主，西班牙绝对核心", "strengths": ["防守", "传球", "远射", "控球", "领导力"]},
    {"name": "莫德里奇",     "flag": "🇭🇷", "nationality": "克罗地亚",   "team": "克罗地亚",   "age": 40, "birth": "1985-09-09", "height": "172cm", "foot": "双脚", "position": "中场",   "number": 10, "club": "皇家马德里",     "value": "€8M",   "bio": "克罗地亚传奇队长，金球奖得主，第六届世界杯，中场艺术大师", "strengths": ["传球", "视野", "远射", "经验"]},
    {"name": "格瓦迪奥尔",   "flag": "🇭🇷", "nationality": "克罗地亚",   "team": "克罗地亚",   "age": 24, "birth": "2002-01-23", "height": "185cm", "foot": "左脚", "position": "中后卫", "number": 4,  "club": "曼城",           "value": "€90M",  "bio": "世界最佳年轻中卫，出球和防守兼备，克罗地亚后防新领袖", "strengths": ["出球", "拦截", "速度", "对抗"]},
    {"name": "古德温",       "flag": "🇦🇺", "nationality": "澳大利亚",   "team": "澳大利亚",   "age": 34, "birth": "1991-12-16", "height": "180cm", "foot": "左脚", "position": "边锋",   "number": 11, "club": "麦加统一",       "value": "€3M",   "bio": "澳大利亚进攻核心，速度和传中能力出色", "strengths": ["速度", "传中", "跑位"]},
    {"name": "库杜斯",       "flag": "🇬🇭", "nationality": "加纳",       "team": "加纳",       "age": 25, "birth": "2000-08-02", "height": "177cm", "foot": "左脚", "position": "中场",   "number": 10, "club": "西汉姆联",       "value": "€50M",  "bio": "加纳进攻核心，盘带突破能力强，英超表现出色", "strengths": ["盘带", "射门", "爆发力"]},

    # ===== G组 =====
    {"name": "巴雷拉",       "flag": "🇮🇹", "nationality": "意大利",     "team": "意大利",     "age": 29, "birth": "1997-02-07", "height": "175cm", "foot": "右脚", "position": "中场",   "number": 8,  "club": "国际米兰",       "value": "€85M",  "bio": "意大利中场发动机，跑动能力惊人，攻防两端贡献巨大", "strengths": ["跑动", "传球", "抢断", "前插"]},
    {"name": "多纳鲁马",     "flag": "🇮🇹", "nationality": "意大利",     "team": "意大利",     "age": 27, "birth": "1999-02-25", "height": "196cm", "foot": "右脚", "position": "门将",   "number": 1,  "club": "巴黎圣日耳曼",   "value": "€50M",  "bio": "意大利国门，身材高大反应神速，2020欧洲杯决赛点球英雄", "strengths": ["反应", "扑点", "制空", "出球"]},
    {"name": "阿什拉夫",     "flag": "🇲🇦", "nationality": "摩洛哥",     "team": "摩洛哥",     "age": 27, "birth": "1998-11-04", "height": "181cm", "foot": "右脚", "position": "右后卫", "number": 2,  "club": "巴黎圣日耳曼",   "value": "€80M",  "bio": "摩洛哥队长，世界最佳右后卫之一，速度与进攻能力顶级", "strengths": ["速度", "传中", "盘带", "防守"]},
    {"name": "卡塞多",       "flag": "🇪🇨", "nationality": "厄瓜多尔",   "team": "厄瓜多尔",   "age": 24, "birth": "2001-11-02", "height": "178cm", "foot": "右脚", "position": "中场",   "number": 23, "club": "切尔西",         "value": "€85M",  "bio": "厄瓜多尔历史最贵球员，英超顶级后腰，抢断和推进能力出众", "strengths": ["抢断", "推进", "传球", "对抗"]},
    {"name": "阿菲夫",       "flag": "🇶🇦", "nationality": "卡塔尔",     "team": "卡塔尔",     "age": 29, "birth": "1996-11-18", "height": "176cm", "foot": "右脚", "position": "前锋",   "number": 10, "club": "萨德",           "value": "€8M",   "bio": "卡塔尔头号球星，2023亚洲杯冠军核心，技术全面的攻击手", "strengths": ["技术", "传球", "射门"]},

    # ===== H组 =====
    {"name": "希门尼斯",     "flag": "🇲🇽", "nationality": "墨西哥",     "team": "墨西哥",     "age": 25, "birth": "2001-04-18", "height": "182cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "费耶诺德",       "value": "€45M",  "bio": "墨西哥锋线新星，荷甲金靴，东道主进攻核心", "strengths": ["射门", "跑位", "头球"]},
    {"name": "奥乔亚",       "flag": "🇲🇽", "nationality": "墨西哥",     "team": "墨西哥",     "age": 40, "birth": "1985-07-13", "height": "185cm", "foot": "右脚", "position": "门将",   "number": 13, "club": "萨勒尼塔纳",     "value": "€1M",   "bio": "墨西哥传奇门将，第六届世界杯，大赛型门将的代名词", "strengths": ["反应", "扑救", "经验"]},
    {"name": "德布劳内",     "flag": "🇧🇪", "nationality": "比利时",     "team": "比利时",     "age": 34, "birth": "1991-06-28", "height": "181cm", "foot": "右脚", "position": "中场",   "number": 7,  "club": "曼城",           "value": "€55M",  "bio": "比利时黄金一代核心，世界最佳传球手，传球视野无与伦比", "strengths": ["传球", "视野", "远射", "创造力"]},
    {"name": "多库",         "flag": "🇧🇪", "nationality": "比利时",     "team": "比利时",     "age": 24, "birth": "2002-05-27", "height": "173cm", "foot": "右脚", "position": "边锋",   "number": 11, "club": "曼城",           "value": "€65M",  "bio": "比利时边路爆点，速度极快盘带犀利，过人能力顶级", "strengths": ["速度", "盘带", "突破"]},
    {"name": "三笘薰",       "flag": "🇯🇵", "nationality": "日本",       "team": "日本",       "age": 29, "birth": "1997-05-20", "height": "178cm", "foot": "右脚", "position": "左边锋", "number": 7,  "club": "布莱顿",         "value": "€65M",  "bio": "日本最强边锋，英超边路爆点，盘带突破世界级", "strengths": ["盘带", "速度", "过人", "传中"]},
    {"name": "久保建英",     "flag": "🇯🇵", "nationality": "日本",       "team": "日本",       "age": 25, "birth": "2001-06-04", "height": "173cm", "foot": "左脚", "position": "前腰",   "number": 10, "club": "皇家社会",       "value": "€55M",  "bio": "日本技术核心，左脚技术精湛视野开阔，西甲表现出色", "strengths": ["技术", "传球", "视野", "盘带"]},
    {"name": "桑切斯",       "flag": "🇨🇱", "nationality": "智利",       "team": "智利",       "age": 37, "birth": "1988-12-19", "height": "169cm", "foot": "右脚", "position": "前锋",   "number": 7,  "club": "乌迪内斯",       "value": "€3M",   "bio": "智利历史最佳射手，两届美洲杯冠军核心，经验丰富", "strengths": ["射门", "盘带", "经验", "跑位"]},

    # ===== I组 =====
    {"name": "路易斯·迪亚斯", "flag": "🇨🇴", "nationality": "哥伦比亚", "team": "哥伦比亚",   "age": 29, "birth": "1997-01-13", "height": "178cm", "foot": "右脚", "position": "左边锋", "number": 14, "club": "利物浦",         "value": "€85M",  "bio": "哥伦比亚头号球星，速度和技术兼备的超级边锋，利物浦进攻王牌", "strengths": ["速度", "盘带", "射门", "跑位"]},
    {"name": "J罗",          "flag": "🇨🇴", "nationality": "哥伦比亚",   "team": "哥伦比亚",   "age": 34, "birth": "1991-07-12", "height": "180cm", "foot": "左脚", "position": "前腰",   "number": 10, "club": "圣保罗",         "value": "€4M",   "bio": "哥伦比亚传奇10号，2014世界杯金靴，左脚传球和远射技术精湛", "strengths": ["传球", "远射", "视野", "任意球"]},
    {"name": "霍伊别尔",     "flag": "🇩🇰", "nationality": "丹麦",       "team": "丹麦",       "age": 30, "birth": "1995-08-05", "height": "187cm", "foot": "右脚", "position": "后腰",   "number": 23, "club": "马赛",           "value": "€20M",  "bio": "丹麦中场屏障，防守硬朗，长传精准，球队节拍器", "strengths": ["防守", "长传", "对抗"]},
    {"name": "霍伊伦德",     "flag": "🇩🇰", "nationality": "丹麦",       "team": "丹麦",       "age": 23, "birth": "2003-02-04", "height": "191cm", "foot": "左脚", "position": "中锋",   "number": 9,  "club": "曼联",           "value": "€70M",  "bio": "丹麦锋线希望，身材高大速度快，曼联主力中锋", "strengths": ["速度", "射门", "对抗", "支点"]},
    {"name": "马内",         "flag": "🇸🇳", "nationality": "塞内加尔",   "team": "塞内加尔",   "age": 34, "birth": "1992-04-10", "height": "175cm", "foot": "双脚", "position": "前锋",   "number": 10, "club": "利雅得胜利",     "value": "€15M",  "bio": "塞内加尔历史最佳球员，非洲足球先生，速度和技术兼备", "strengths": ["速度", "射门", "盘带", "双足"]},
    {"name": "莱万多夫斯基", "flag": "🇵🇱", "nationality": "波兰",       "team": "波兰",       "age": 37, "birth": "1988-08-21", "height": "185cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "巴塞罗那",       "value": "€20M",  "bio": "波兰队长，历史最佳射手之一，射门技巧和禁区嗅觉顶级", "strengths": ["射门", "跑位", "支点", "头球"]},

    # ===== J组 =====
    {"name": "扎卡",         "flag": "🇨🇭", "nationality": "瑞士",       "team": "瑞士",       "age": 33, "birth": "1992-09-27", "height": "186cm", "foot": "左脚", "position": "中场",   "number": 10, "club": "勒沃库森",       "value": "€25M",  "bio": "瑞士队长，药厂冠军核心，长传和远射能力出众，更衣室领袖", "strengths": ["长传", "远射", "领导力", "防守"]},
    {"name": "恩博洛",       "flag": "🇨🇭", "nationality": "瑞士",       "team": "瑞士",       "age": 29, "birth": "1997-02-14", "height": "187cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "摩纳哥",         "value": "€20M",  "bio": "瑞士锋线核心，身体强壮速度快，法甲表现出色", "strengths": ["力量", "速度", "对抗"]},
    {"name": "萨比策",       "flag": "🇦🇹", "nationality": "奥地利",     "team": "奥地利",     "age": 32, "birth": "1994-03-17", "height": "178cm", "foot": "右脚", "position": "中场",   "number": 9,  "club": "多特蒙德",       "value": "€20M",  "bio": "奥地利进攻核心，远射能力强，多特主力中场", "strengths": ["远射", "跑动", "传球"]},
    {"name": "舒波-莫廷",    "flag": "🇨🇲", "nationality": "喀麦隆",     "team": "喀麦隆",     "age": 37, "birth": "1989-03-23", "height": "191cm", "foot": "右脚", "position": "中锋",   "number": 13, "club": "拜仁慕尼黑",     "value": "€3M",   "bio": "喀麦隆队长，经验丰富的高中锋，曾在拜仁证明自己", "strengths": ["支点", "头球", "经验"]},
    {"name": "龙东",         "flag": "🇻🇪", "nationality": "委内瑞拉",   "team": "委内瑞拉",   "age": 36, "birth": "1989-09-16", "height": "186cm", "foot": "右脚", "position": "中锋",   "number": 9,  "club": "帕丘卡",         "value": "€2M",   "bio": "委内瑞拉历史最佳射手，英超和墨超经验丰富的高中锋", "strengths": ["头球", "对抗", "支点"]},

    # ===== K组 =====
    {"name": "哈兰德",       "flag": "🇳🇴", "nationality": "挪威",       "team": "挪威",       "age": 25, "birth": "2000-07-21", "height": "194cm", "foot": "左脚", "position": "中锋",   "number": 9,  "club": "曼城",           "value": "€240M", "bio": "世界第一中锋，进球机器，身高力量速度射门兼备，世界杯首秀", "strengths": ["射门", "速度", "力量", "头球", "跑位"]},
    {"name": "厄德高",       "flag": "🇳🇴", "nationality": "挪威",       "team": "挪威",       "age": 27, "birth": "1998-12-17", "height": "178cm", "foot": "左脚", "position": "中场",   "number": 10, "club": "阿森纳",         "value": "€110M", "bio": "挪威队长，阿森纳核心，传球视野和创造力顶级", "strengths": ["传球", "视野", "创造力", "控球"]},
    {"name": "穆德里克",     "flag": "🇺🇦", "nationality": "乌克兰",     "team": "乌克兰",     "age": 25, "birth": "2001-01-05", "height": "175cm", "foot": "右脚", "position": "左边锋", "number": 10, "club": "切尔西",         "value": "€35M",  "bio": "乌克兰进攻核心，速度爆发力惊人，边路突破利器", "strengths": ["速度", "爆发力", "盘带"]},
    {"name": "津琴科",       "flag": "🇺🇦", "nationality": "乌克兰",     "team": "乌克兰",     "age": 29, "birth": "1996-12-15", "height": "175cm", "foot": "左脚", "position": "左后卫", "number": 17, "club": "阿森纳",         "value": "€25M",  "bio": "乌克兰队长，技术型边后卫，可胜任左后卫和中场", "strengths": ["传球", "控球", "全能"]},
    {"name": "拉姆塞",       "flag": "🏴󠁧󠁢󠁷󠁬󠁳󠁿", "nationality": "威尔士", "team": "威尔士", "age": 35, "birth": "1990-12-26", "height": "178cm", "foot": "右脚", "position": "中场",   "number": 10, "club": "卡迪夫城",       "value": "€2M",   "bio": "威尔士传奇中场，经验丰富，技术全面的攻击型中前卫", "strengths": ["传球", "前插", "经验"]},
    {"name": "马赫雷斯",     "flag": "🇩🇿", "nationality": "阿尔及利亚", "team": "阿尔及利亚", "age": 35, "birth": "1991-02-21", "height": "179cm", "foot": "左脚", "position": "右边锋", "number": 7,  "club": "吉达国民",       "value": "€10M",  "bio": "阿尔及利亚传奇边锋，左脚技术精湛，英超冠军核心", "strengths": ["盘带", "传球", "射门", "任意球"]},

    # ===== L组 =====
    {"name": "索博斯洛伊",   "flag": "🇭🇺", "nationality": "匈牙利",     "team": "匈牙利",     "age": 25, "birth": "2000-10-25", "height": "186cm", "foot": "右脚", "position": "中场",   "number": 10, "club": "利物浦",         "value": "€75M",  "bio": "匈牙利队长，利物浦核心中场，远射和任意球大师", "strengths": ["远射", "任意球", "传球", "跑动"]},
    {"name": "绍切克",       "flag": "🇨🇿", "nationality": "捷克",       "team": "捷克",       "age": 31, "birth": "1995-02-27", "height": "192cm", "foot": "右脚", "position": "中场",   "number": 10, "club": "西汉姆联",       "value": "€22M",  "bio": "捷克队长，铁血中场，头球和拼抢能力顶级，英超铁人", "strengths": ["头球", "体能", "抢断", "前插"]},
    {"name": "希克",         "flag": "🇨🇿", "nationality": "捷克",       "team": "捷克",       "age": 30, "birth": "1996-01-24", "height": "191cm", "foot": "左脚", "position": "中锋",   "number": 9,  "club": "勒沃库森",       "value": "€25M",  "bio": "捷克锋线王牌，2020欧洲杯最佳射手，左脚射术精湛", "strengths": ["射门", "头球", "支点"]},
    {"name": "托利索",       "flag": "🇬🇷", "nationality": "希腊",       "team": "希腊",       "age": 31, "birth": "1994-08-03", "height": "181cm", "foot": "右脚", "position": "中场",   "number": 8,  "club": "里昂",           "value": "€12M",  "bio": "希腊中场核心，世界杯冠军成员，攻防兼备", "strengths": ["传球", "防守", "远射"]},
    {"name": "阿尔米隆",     "flag": "🇵🇾", "nationality": "巴拉圭",     "team": "巴拉圭",     "age": 32, "birth": "1994-02-10", "height": "174cm", "foot": "左脚", "position": "中场",   "number": 10, "club": "纽卡斯尔",       "value": "€18M",  "bio": "巴拉圭头号球星，跑动能力惊人，英超表现出色的攻击型中场", "strengths": ["跑动", "速度", "射门", "盘带"]},
]

# ---- PREDICTED STARTING XI for top 8 teams ----

TOP_TEAM_LINEUPS = {
    "阿根廷": {
        "formation": "4-3-3",
        "starting_xi": [
            {"name": "埃米利亚诺·马丁内斯", "number": 23, "position": "门将"},
            {"name": "纳韦尔·莫利纳", "number": 2, "position": "右后卫"},
            {"name": "克里斯蒂安·罗梅罗", "number": 13, "position": "中后卫"},
            {"name": "利桑德罗·马丁内斯", "number": 25, "position": "中后卫"},
            {"name": "马科斯·阿库尼亚", "number": 8, "position": "左后卫"},
            {"name": "恩佐·费尔南德斯", "number": 24, "position": "中场"},
            {"name": "亚历克西斯·麦卡利斯特", "number": 20, "position": "中场"},
            {"name": "罗德里戈·德保罗", "number": 7, "position": "中场"},
            {"name": "梅西", "number": 10, "position": "右边锋"},
            {"name": "劳塔罗·马丁内斯", "number": 22, "position": "中锋"},
            {"name": "尼古拉斯·冈萨雷斯", "number": 15, "position": "左边锋"},
        ],
        "coach": "斯卡洛尼",
        "key_absence": "迪马利亚 (已退役)",
    },
    "法国": {
        "formation": "4-2-3-1",
        "starting_xi": [
            {"name": "迈尼昂", "number": 16, "position": "门将"},
            {"name": "孔德", "number": 5, "position": "右后卫"},
            {"name": "萨利巴", "number": 17, "position": "中后卫"},
            {"name": "于帕梅卡诺", "number": 2, "position": "中后卫"},
            {"name": "特奥·埃尔南德斯", "number": 22, "position": "左后卫"},
            {"name": "楚阿梅尼", "number": 8, "position": "后腰"},
            {"name": "卡马文加", "number": 6, "position": "后腰"},
            {"name": "登贝莱", "number": 11, "position": "右边锋"},
            {"name": "格列兹曼", "number": 7, "position": "前腰"},
            {"name": "姆巴佩", "number": 10, "position": "左边锋"},
            {"name": "科洛·穆阿尼", "number": 12, "position": "中锋"},
        ],
        "coach": "德尚",
        "key_absence": "吉鲁 (已退役)",
    },
    "巴西": {
        "formation": "4-3-3",
        "starting_xi": [
            {"name": "阿利松", "number": 1, "position": "门将"},
            {"name": "达尼洛", "number": 2, "position": "右后卫"},
            {"name": "马尔基尼奥斯", "number": 4, "position": "中后卫"},
            {"name": "加布里埃尔", "number": 3, "position": "中后卫"},
            {"name": "阿拉纳", "number": 6, "position": "左后卫"},
            {"name": "吉马良斯", "number": 15, "position": "中场"},
            {"name": "帕奎塔", "number": 8, "position": "中场"},
            {"name": "罗德里戈", "number": 21, "position": "前腰"},
            {"name": "拉菲尼亚", "number": 11, "position": "右边锋"},
            {"name": "恩德里克", "number": 9, "position": "中锋"},
            {"name": "维尼修斯", "number": 7, "position": "左边锋"},
        ],
        "coach": "多里瓦尔",
    },
    "英格兰": {
        "formation": "4-2-3-1",
        "starting_xi": [
            {"name": "皮克福德", "number": 1, "position": "门将"},
            {"name": "阿诺德", "number": 2, "position": "右后卫"},
            {"name": "斯通斯", "number": 5, "position": "中后卫"},
            {"name": "格伊", "number": 6, "position": "中后卫"},
            {"name": "卢克·肖", "number": 3, "position": "左后卫"},
            {"name": "赖斯", "number": 4, "position": "后腰"},
            {"name": "贝林厄姆", "number": 10, "position": "中场"},
            {"name": "萨卡", "number": 7, "position": "右边锋"},
            {"name": "福登", "number": 11, "position": "前腰"},
            {"name": "戈登", "number": 18, "position": "左边锋"},
            {"name": "凯恩", "number": 9, "position": "中锋"},
        ],
        "coach": "图赫尔",
    },
    "西班牙": {
        "formation": "4-3-3",
        "starting_xi": [
            {"name": "乌奈·西蒙", "number": 23, "position": "门将"},
            {"name": "卡瓦哈尔", "number": 2, "position": "右后卫"},
            {"name": "库巴西", "number": 4, "position": "中后卫"},
            {"name": "拉波尔特", "number": 14, "position": "中后卫"},
            {"name": "巴尔德", "number": 3, "position": "左后卫"},
            {"name": "罗德里", "number": 16, "position": "后腰"},
            {"name": "佩德里", "number": 8, "position": "中场"},
            {"name": "加维", "number": 9, "position": "中场"},
            {"name": "亚马尔", "number": 19, "position": "右边锋"},
            {"name": "莫拉塔", "number": 7, "position": "中锋"},
            {"name": "尼科·威廉姆斯", "number": 17, "position": "左边锋"},
        ],
        "coach": "德拉富恩特",
    },
    "德国": {
        "formation": "4-2-3-1",
        "starting_xi": [
            {"name": "特尔施特根", "number": 1, "position": "门将"},
            {"name": "基米希", "number": 6, "position": "右后卫"},
            {"name": "吕迪格", "number": 2, "position": "中后卫"},
            {"name": "施洛特贝克", "number": 4, "position": "中后卫"},
            {"name": "劳姆", "number": 3, "position": "左后卫"},
            {"name": "安德里希", "number": 23, "position": "后腰"},
            {"name": "基米希", "number": 6, "position": "后腰"},
            {"name": "穆西亚拉", "number": 10, "position": "前腰"},
            {"name": "萨内", "number": 19, "position": "右边锋"},
            {"name": "哈弗茨", "number": 7, "position": "中锋"},
            {"name": "维尔茨", "number": 17, "position": "左边锋"},
        ],
        "coach": "纳格尔斯曼",
    },
    "美国": {
        "formation": "4-3-3",
        "starting_xi": [
            {"name": "特纳", "number": 1, "position": "门将"},
            {"name": "德斯特", "number": 2, "position": "右后卫"},
            {"name": "理查兹", "number": 4, "position": "中后卫"},
            {"name": "鲁滨逊", "number": 13, "position": "中后卫"},
            {"name": "罗宾逊", "number": 5, "position": "左后卫"},
            {"name": "麦肯尼", "number": 8, "position": "中场"},
            {"name": "亚当斯", "number": 6, "position": "后腰"},
            {"name": "雷纳", "number": 7, "position": "中场"},
            {"name": "维阿", "number": 21, "position": "右边锋"},
            {"name": "巴洛贡", "number": 20, "position": "中锋"},
            {"name": "普利西奇", "number": 10, "position": "左边锋"},
        ],
        "coach": "波切蒂诺",
    },
    "葡萄牙": {
        "formation": "4-3-3",
        "starting_xi": [
            {"name": "迪奥戈·科斯塔", "number": 1, "position": "门将"},
            {"name": "坎塞洛", "number": 2, "position": "右后卫"},
            {"name": "鲁本·迪亚斯", "number": 3, "position": "中后卫"},
            {"name": "伊纳西奥", "number": 4, "position": "中后卫"},
            {"name": "努诺·门德斯", "number": 19, "position": "左后卫"},
            {"name": "帕利尼亚", "number": 6, "position": "后腰"},
            {"name": "维蒂尼亚", "number": 23, "position": "中场"},
            {"name": "B费", "number": 8, "position": "中场"},
            {"name": "莱奥", "number": 17, "position": "左边锋"},
            {"name": "若塔", "number": 21, "position": "中锋"},
            {"name": "内托", "number": 11, "position": "右边锋"},
        ],
        "coach": "罗伯托·马丁内斯",
    },
}

# ---- WEATHER IMPACT MATRIX ----
# June/July weather for each venue and its football impact

VENUE_WEATHER = {
    "miami":       {"temp_avg": 31, "humidity": "高", "rain_risk": "中", "impact": "高温高湿，体能消耗大，补水暂停常见"},
    "dallas":      {"temp_avg": 34, "humidity": "中", "rain_risk": "低", "impact": "炎热，室内球场有空调"},
    "houston":     {"temp_avg": 33, "humidity": "高", "rain_risk": "中", "impact": "高温高湿，室内球场有空调"},
    "atlanta":     {"temp_avg": 30, "humidity": "高", "rain_risk": "中", "impact": "闷热，室内球场有空调"},
    "mexico_city": {"temp_avg": 22, "humidity": "低", "rain_risk": "高", "impact": "高海拔2240m，球速快，球员需适应稀薄空气"},
    "guadalajara": {"temp_avg": 26, "humidity": "低", "rain_risk": "高", "impact": "海拔1566m，午后雷阵雨常见"},
    "monterrey":   {"temp_avg": 32, "humidity": "中", "rain_risk": "低", "impact": "炎热干燥，半沙漠气候"},
    "toronto":     {"temp_avg": 24, "humidity": "中", "rain_risk": "低", "impact": "温和宜人，足球理想气候"},
    "vancouver":   {"temp_avg": 19, "humidity": "中", "rain_risk": "低", "impact": "凉爽，接近欧洲气候"},
    "new_york":    {"temp_avg": 28, "humidity": "中", "rain_risk": "中", "impact": "夏季午后雷阵雨可能"},
    "los_angeles": {"temp_avg": 24, "humidity": "低", "rain_risk": "极低", "impact": "地中海气候，完美足球天气"},
    "boston":      {"temp_avg": 26, "humidity": "中", "rain_risk": "中", "impact": "温和，偶有阵雨"},
    "kansas_city": {"temp_avg": 30, "humidity": "高", "rain_risk": "中", "impact": "潮湿闷热"},
    "philadelphia":{"temp_avg": 29, "humidity": "中", "rain_risk": "中", "impact": "夏季典型气候"},
    "san_fran":    {"temp_avg": 21, "humidity": "低", "rain_risk": "极低", "impact": "凉爽舒适，加州最佳球季"},
    "seattle":     {"temp_avg": 22, "humidity": "中", "rain_risk": "低", "impact": "宜人夏季，少雨"},
}

# ---- Seed News (for offline / China network fallback) ----
SEED_NEWS_2026 = [
    {"title": "2026世界杯开幕在即：48支球队齐聚北美三国", "link": "#", "source": "FIFA官方", "date": "2026-06-09", "snippet": "2026年世界杯将于6月11日在墨西哥城阿兹台克体育场拉开帷幕，美国队将迎战荷兰队，这标志着世界杯历史上首次由三个国家联合主办。"},
    {"title": "梅西确认出战2026：阿根廷剑指卫冕冠军", "link": "#", "source": "ESPN中文", "date": "2026-06-08", "snippet": "阿根廷队长梅西确认将参加2026年世界杯，这将是他的第六届世界杯。阿根廷作为卫冕冠军被分在G组。"},
    {"title": "16座世界杯场馆准备就绪：从阿兹台克到SoFi体育场", "link": "#", "source": "新华社", "date": "2026-06-07", "snippet": "横跨美国、加拿大、墨西哥的16座世界杯场馆已完成最后的准备工作，总容量超过100万座位。"},
    {"title": "姆巴佩领衔法国队豪华阵容：高卢雄鸡剑指第三冠", "link": "#", "source": "体坛周报", "date": "2026-06-06", "snippet": "法国队公布了26人大名单，姆巴佩、楚阿梅尼等球星悉数在列，球队目标直指冠军。"},
    {"title": "AI预测模型：巴西队夺冠概率最高，英格兰紧随其后", "link": "#", "source": "数据分析", "date": "2026-06-05", "snippet": "基于FIFA排名、球员身价和近期战绩的综合AI预测显示，巴西队以22%的夺冠概率位居榜首。"},
    {"title": "中国裁判组入选世界杯执法名单", "link": "#", "source": "新浪体育", "date": "2026-06-04", "snippet": "国际足联公布2026年世界杯裁判名单，中国裁判马宁、傅明入选，将参与比赛执法工作。"},
    {"title": "新赛制解读：48队12组，淘汰赛增设1/16决赛", "link": "#", "source": "央视体育", "date": "2026-06-03", "snippet": "2026年世界杯采用新赛制：48支球队分12个小组，小组前两名和8个成绩最好的小组第三晋级32强。"},
    {"title": "世界杯主题曲《超越极限》全球发布", "link": "#", "source": "网易娱乐", "date": "2026-06-02", "snippet": "2026年世界杯官方主题曲正式发布，融合了北美多元文化元素，由来自三个主办国的艺术家联袂演绎。"},
    {"title": "德国队重建完成：青年军团成为夺冠黑马", "link": "#", "source": "懂球帝", "date": "2026-06-01", "snippet": "经历2022年小组出局的阵痛后，德国队在主帅纳格尔斯曼带领下完成重建，维尔茨、穆西亚拉领衔青年军团。"},
    {"title": "世界杯门票售罄：决赛单张最高炒至50万元", "link": "#", "source": "财经网", "date": "2026-05-30", "snippet": "2026年世界杯全部比赛门票已基本售罄，决赛门票在二手市场价格飙升至50万元人民币。"},
]
