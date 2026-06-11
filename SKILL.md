---
name: multi-platform-copywriter
description: 多平台文案适配器。一键将文案改写适配小红书、公众号、知乎、微博等不同平台风格，保持核心信息不变，自动调整语气、格式、表情符号等。当用户需要跨平台发布内容、改写文案风格时触发。
---

# 多平台文案适配器

## 概述

本skill帮助用户将同一篇文案快速适配到不同平台，根据各平台的特点自动调整文案风格、格式、语气，大幅提升内容分发效率。

**核心能力：**
- 支持10+主流平台风格适配
- 保持核心信息一致性
- 自动调整语气、表情、格式
- 支持批量平台适配
- 文案优化建议
- 历史文案存储

---

## 支持的平台

| 平台 | 风格特点 | 适用场景 |
|------|---------|---------|
| 小红书 | 种草风、表情丰富、标题吸睛 | 产品推荐、生活分享 |
| 微信公众号 | 专业深度、排版清晰、图文并茂 | 深度文章、品牌宣传 |
| 知乎 | 专业理性、逻辑清晰、引用数据 | 知识分享、专业解答 |
| 微博 | 简洁有力、话题标签、互动性强 | 热点评论、快速传播 |
| 抖音 | 口语化、节奏快、引导互动 | 短视频脚本、引流 |
| B站 | 年轻化、梗多、弹幕文化 | 视频文案、UP主内容 |
| 今日头条 | 标题党、信息量大、通俗易懂 | 新闻资讯、大众传播 |
| 简书 | 文艺清新、排版简洁 | 文学创作、技术分享 |
| 豆瓣 | 文艺范、深度思考 | 书影音评论、生活感悟 |
| 领英 | 专业商务、职场风格 | 职业发展、行业洞察 |

---

## 快速命令参考

所有操作通过 `scripts/copywriter_adapter.py` 脚本执行。

### 初始化
```bash
python scripts/copywriter_adapter.py init
```

### 文案适配
```bash
# 适配单个平台
python scripts/copywriter_adapter.py adapt --text "原始文案..." --platform xiaohongshu

# 批量适配多平台
python scripts/copywriter_adapter.py adapt --text "原始文案..." --platforms xiaohongshu,wechat,weibo

# 从文件读取
python scripts/copywriter_adapter.py adapt --file "article.txt" --platform zhihu

# 指定行业/场景
python scripts/copywriter_adapter.py adapt --text "..." --platform xiaohongshu --industry beauty
```

### 文案管理
```bash
# 保存文案
python scripts/copywriter_adapter.py save --title "产品介绍" --original "..." --adapted '{"xiaohongshu":"..."}'

# 列出历史文案
python scripts/copywriter_adapter.py list

# 查看文案详情
python scripts/copywriter_adapter.py view --id copy_xxx

# 搜索文案
python scripts/copywriter_adapter.py search --keyword "产品"
```

### 平台风格查看
```bash
# 列出所有平台
python scripts/copywriter_adapter.py platform list

# 查看平台风格说明
python scripts/copywriter_adapter.py platform view --name xiaohongshu
```

---

## 数据存储结构

```
data/
├── copies.json           # 文案存储
└── platforms.json        # 平台风格配置
```

### copies.json 格式

```json
{
  "copies": [
    {
      "id": "copy_001",
      "title": "护肤品推荐文案",
      "original": "这款面霜含有玻尿酸成分...",
      "original_length": 100,
      "adapted": {
        "xiaohongshu": {
          "content": "姐妹们！这款面霜真的绝了...",
          "length": 150,
          "created_at": "2024-01-07T10:00:00Z"
        },
        "wechat": {
          "content": "深度解析：这款面霜的核心成分...",
          "length": 500,
          "created_at": "2024-01-07T10:00:00Z"
        }
      },
      "tags": ["护肤", "推荐"],
      "created_at": "2024-01-07T10:00:00Z"
    }
  ]
}
```

---

## 平台风格规则

### 小红书风格
- 标题：使用emoji + 吸睛词汇
- 正文：分段清晰，多用emoji
- 语气：亲切、种草、分享感
- 结尾：引导互动、求点赞收藏
- 关键词：姐妹们、绝了、yyds、必入

### 微信公众号风格
- 标题：信息明确、有吸引力
- 正文：段落分明、小标题清晰
- 语气：专业、有深度
- 格式：可使用引用、列表
- 结尾：引导关注、点赞

### 知乎风格
- 标题：问题式或观点式
- 正文：逻辑清晰、有论据
- 语气：理性、专业、客观
- 格式：可使用引用块、数据支撑
- 结尾：总结观点、邀请讨论

### 微博风格
- 字数：控制在140字以内
- 语气：简洁有力、有态度
- 格式：使用话题标签 #话题#
- 互动：@相关账号、引导转发

---

## 工作流程

### 流程一：单平台适配

```
用户: 帮我把这段文案改成小红书风格：
     这款智能手表具有心率监测、睡眠追踪、运动记录等功能，
     续航时间长达7天，防水等级50米，售价599元。

AI: ✨ 正在适配小红书风格...

    📱 **小红书版本**
    
    🆘挖到宝了！这款智能手表真的绝了！✨
    
    💖 心率监测超准，睡眠追踪让我知道为什么总是睡不醒😂
    🏃‍♀️ 运动记录超全，跑步游泳都能用！
    🔋 续航7天！不用天天充电太爽了！
    💦 50米防水，游泳洗澡都不怕！
    
    💰 只要599！性价比yyds！
    
    姐妹们冲！真的不亏！🔥
    
    #智能手表 #好物推荐 #运动装备 #性价比好物
    
    ---
    字数：约150字
    是否满意？需要调整吗？
```

### 流程二：批量适配

```
用户: 帮我把这段文案同时适配小红书、公众号、知乎三个平台

AI: ✨ 正在批量适配...

    📱 **小红书版本**
    [小红书风格文案...]
    
    📰 **公众号版本**
    [公众号风格文案...]
    
    📚 **知乎版本**
    [知乎风格文案...]
    
    ---
    已生成3个平台版本，是否需要保存？
```

---

## 意图识别

| 意图 | 触发关键词 | 映射命令 |
|------|-----------|---------|
| 适配小红书 | "改成小红书风格"、"适配小红书"、"小红书文案" | `adapt --platform xiaohongshu` |
| 适配公众号 | "改成公众号风格"、"适配公众号" | `adapt --platform wechat` |
| 适配知乎 | "改成知乎风格"、"适配知乎" | `adapt --platform zhihu` |
| 批量适配 | "同时适配多个平台"、"批量改写" | `adapt --platforms ...` |
| 查看历史 | "之前的文案"、"历史改写记录" | `list` |

---

## 错误处理

```
# 未指定平台
用户: 帮我改写这段文案
AI: ✨ 请告诉我需要适配到哪个平台？
    支持：小红书、公众号、知乎、微博、抖音等

# 平台不支持
用户: 适配到xxx平台
AI: ⚠️ 暂不支持该平台。
    当前支持的平台：小红书、公众号、知乎、微博、抖音、B站等

# 文案太短
AI: ⚠️ 原始文案内容较少，建议提供更详细的内容以获得更好的适配效果。
```

---

## 依赖

- Python >= 3.8
- 无需额外第三方库

## 许可证

MIT License
