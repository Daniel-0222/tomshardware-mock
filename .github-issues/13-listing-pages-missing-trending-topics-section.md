### 描述

列表页面（如 /news）缺少 "Trending Topics" 区域，该区域在原始网站中显示热门话题链接。

### 复现步骤

1. 访问原始 Tom's Hardware 的 /news 页面，观察标题下方的 "Trending topics" 区域
2. 访问 mock 网站的 /news 页面
3. 对比两者

### 期望行为

列表页面的标题和描述下方应显示一个 "Trending topics" 区域，包含当前热门话题的链接（如 "RAM shortage"、"Panther Lake"、"AI" 等），用户可以点击快速跳转到相关内容。

### 实际行为

列表页面没有 "Trending topics" 区域。虽然全局的 Trending Bar（页头导航下方）存在，但列表页内部的独立热门话题区块缺失。

### 补充信息

- 原始网站的每个列表页面都有这个区域，帮助用户快速发现热门内容
- 热门话题数据（TrendingTopic 模型）已经在数据库中存在，只是没有在列表页模板中使用
