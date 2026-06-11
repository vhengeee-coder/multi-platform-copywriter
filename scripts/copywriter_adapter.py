import argparse
import json
import os
import sys
from datetime import datetime

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(SKILL_ROOT, "data")
COPIES_PATH = os.path.join(DATA_DIR, "copies.json")
PLATFORMS_PATH = os.path.join(DATA_DIR, "platforms.json")

PLATFORM_GUIDES = {
    "xiaohongshu": {
        "name": "xiaohongshu",
        "display_name": "小红书",
        "style": "emoji-rich, casual, 种草 style",
        "rules": [
            "Title must include emoji and be attention-grabbing",
            "Use abundant emoji throughout the text to create visual appeal",
            "Write in a casual, friendly, conversational tone",
            "Structure as a 种草 (recommendation) post with personal experience",
            "Include specific product/feature highlights with emoji markers",
            "End with a clear CTA asking for likes, saves, and follows",
            "Use line breaks frequently for readability on mobile",
            "Include relevant hashtags at the end"
        ],
        "title_format": "Emoji + Hook + Key Benefit",
        "body_format": "Hook line → Personal story/experience → Key points with emoji → CTA",
        "cta_examples": ["点赞收藏不迷路~", "姐妹们冲！", "记得点赞+收藏哦❤️"],
        "max_length": 1000,
        "tone": "casual, enthusiastic, relatable"
    },
    "wechat": {
        "name": "wechat",
        "display_name": "微信公众号",
        "style": "professional, structured with subheadings, in-depth",
        "rules": [
            "Use a professional and authoritative tone",
            "Structure content with clear subheadings (H2/H3)",
            "Provide in-depth analysis with substantial paragraphs",
            "Include data, research, or expert quotes when possible",
            "Use a logical flow: introduction → analysis → conclusion",
            "Keep formatting clean with proper paragraph spacing",
            "Avoid excessive emoji; maintain professionalism",
            "Include a summary or key takeaway section at the end"
        ],
        "title_format": "Clear, descriptive title conveying value",
        "body_format": "Introduction → Subheading 1 → Subheading 2 → ... → Summary/Takeaway",
        "cta_examples": ["关注公众号获取更多深度内容", "分享给需要的朋友", "留言区等你"],
        "max_length": 5000,
        "tone": "professional, authoritative, thoughtful"
    },
    "zhihu": {
        "name": "zhihu",
        "display_name": "知乎",
        "style": "rational, logical, data-backed, question/answer format",
        "rules": [
            "Adopt a rational, analytical tone",
            "Support claims with data, studies, or verifiable sources",
            "Use question/answer format when appropriate",
            "Structure arguments logically with clear reasoning chains",
            "Acknowledge multiple perspectives before presenting your conclusion",
            "Use professional terminology accurately",
            "Include citations or references when citing data",
            "Avoid emotional language; prioritize objectivity"
        ],
        "title_format": "Question or definitive statement with nuance",
        "body_format": "Direct answer → Evidence/analysis → Counterarguments → Conclusion",
        "cta_examples": ["如果觉得有帮助，点个赞同吧", "欢迎评论区讨论", "关注我获取更多专业回答"],
        "max_length": 5000,
        "tone": "rational, objective, analytical"
    },
    "weibo": {
        "name": "weibo",
        "display_name": "微博",
        "style": "concise, hashtags, @mentions, punchy",
        "rules": [
            "Keep content under 140 characters for maximum impact",
            "Use 1-3 relevant hashtags (#话题#)",
            "Include @mentions when referencing brands or people",
            "Be punchy and direct; every word must count",
            "Front-load the most important information",
            "Use trending language and current expressions",
            "One key message per post",
            "Include a call-to-action or question to drive engagement"
        ],
        "title_format": "No separate title; first sentence is the hook",
        "body_format": "Hook → Core message → Hashtags",
        "cta_examples": ["转发让更多人看到", "你怎么看？", "评论区见"],
        "max_length": 140,
        "tone": "concise, punchy, timely"
    },
    "douyin": {
        "name": "douyin",
        "display_name": "抖音",
        "style": "conversational, fast-paced, interactive hooks",
        "rules": [
            "Open with a strong hook in the first 3 seconds (first line)",
            "Use conversational, spoken-language style",
            "Keep sentences short and punchy for fast-paced delivery",
            "Include interactive prompts (questions, challenges)",
            "Create curiosity gaps to keep viewers engaged",
            "Use trending phrases and sounds references",
            "End with a reason to comment or share",
            "Write as if speaking directly to the viewer"
        ],
        "title_format": "Hook question or bold statement",
        "body_format": "Hook → Problem/curiosity → Reveal/value → Interactive CTA",
        "cta_examples": ["评论区告诉我你的答案", "双击屏幕有惊喜", "关注我看下集"],
        "max_length": 300,
        "tone": "conversational, energetic, direct"
    },
    "bilibili": {
        "name": "bilibili",
        "display_name": "B站",
        "style": "youthful, meme-friendly, 弹幕 culture",
        "rules": [
            "Use youthful, internet-native language",
            "Reference memes, inside jokes, and 弹幕 (bullet comment) culture",
            "Be playful and self-aware; meta-humor is welcome",
            "Use ACG (Anime/Comic/Game) references when appropriate",
            "Structure content with clear segments for easy navigation",
            "Include timestamps or section markers for longer content",
            "Engage with the community through questions and polls",
            "Use signature B站 expressions (e.g., 前方高能, 爷青回)"
        ],
        "title_format": "Creative title with meme or hook element",
        "body_format": "Opening hook → Main content with personality → 弹幕互动点 → CTA",
        "cta_examples": ["一键三连！", "弹幕刷起来", "关注不迷路"],
        "max_length": 2000,
        "tone": "youthful, playful, community-driven"
    },
    "toutiao": {
        "name": "toutiao",
        "display_name": "今日头条",
        "style": "clickbait title, info-dense, accessible language",
        "rules": [
            "Write a compelling, curiosity-driven title (clickbait but not misleading)",
            "Pack information densely; every paragraph should deliver value",
            "Use accessible, everyday language that anyone can understand",
            "Front-load key information (inverted pyramid style)",
            "Include specific numbers, facts, and concrete details",
            "Break complex topics into simple, digestible points",
            "Use short paragraphs for mobile readability",
            "Create a sense of urgency or exclusivity"
        ],
        "title_format": "Number + Benefit + Curiosity gap",
        "body_format": "Hook → Key facts (most important first) → Details → Takeaway",
        "cta_examples": ["点击关注了解更多", "你怎么看？评论区聊聊", "转发给家人朋友看看"],
        "max_length": 3000,
        "tone": "accessible, informative, engaging"
    },
    "jianshu": {
        "name": "jianshu",
        "display_name": "简书",
        "style": "literary, clean formatting",
        "rules": [
            "Use a literary, reflective writing style",
            "Keep formatting clean and minimalist",
            "Focus on quality prose over flashy elements",
            "Use proper paragraph structure with thoughtful transitions",
            "Include personal reflections and insights",
            "Avoid excessive emoji or internet slang",
            "Write with elegance and attention to language craft",
            "Create an immersive reading experience"
        ],
        "title_format": "Poetic or thought-provoking title",
        "body_format": "Opening reflection → Narrative/analysis → Personal insight → Closing thought",
        "cta_examples": ["如果喜欢，点个喜欢吧", "欢迎关注我的文字", "你的阅读是我最大的动力"],
        "max_length": 5000,
        "tone": "literary, reflective, elegant"
    },
    "douban": {
        "name": "douban",
        "display_name": "豆瓣",
        "style": "artistic, deep reflection",
        "rules": [
            "Write with artistic sensibility and depth",
            "Focus on personal reflection and emotional resonance",
            "Use nuanced, thoughtful language",
            "Explore topics from unique, introspective angles",
            "Reference cultural works (books, films, music) when relevant",
            "Avoid commercial or promotional language",
            "Embrace ambiguity and complexity rather than simple answers",
            "Write for an audience that values authenticity and depth"
        ],
        "title_format": "Evocative, poetic, or philosophical title",
        "body_format": "Personal observation → Deep reflection → Cultural/philosophical connection → Open-ended close",
        "cta_examples": ["推荐给同频的人", "想听听你的故事", "标记为想读/想看"],
        "max_length": 3000,
        "tone": "artistic, introspective, authentic"
    },
    "linkedin": {
        "name": "linkedin",
        "display_name": "LinkedIn",
        "style": "professional, business-oriented, career insights",
        "rules": [
            "Use a professional, business-appropriate tone",
            "Share career insights and industry knowledge",
            "Structure content with clear value propositions",
            "Include actionable takeaways for professionals",
            "Reference industry trends and data",
            "Use LinkedIn formatting features (bullet points, dividers)",
            "Write to build personal brand and thought leadership",
            "Encourage professional discussion and networking"
        ],
        "title_format": "Professional insight or bold career statement",
        "body_format": "Hook → Professional context → Key insight → Actionable advice → Discussion prompt",
        "cta_examples": ["Agree? Let me know your thoughts", "Share with your network", "Follow for more insights"],
        "max_length": 3000,
        "tone": "professional, insightful, thought-leadership"
    }
}

INDUSTRY_MODIFIERS = {
    "beauty": {
        "vocabulary": ["护肤", "美妆", "上脸", "肤感", "持妆", "遮瑕", "提亮", "抗老"],
        "tone_modifier": "Focus on sensory experience, results, and personal transformation",
        "content_angles": ["before/after", "product comparison", "routine steps", "ingredient analysis"]
    },
    "tech": {
        "vocabulary": ["体验", "性能", "交互", "生态", "迭代", "痛点", "解决方案", "效率"],
        "tone_modifier": "Focus on functionality, innovation, and user experience",
        "content_angles": ["feature deep-dive", "comparison", "use case", "industry impact"]
    },
    "food": {
        "vocabulary": ["口感", "食材", "做法", "秘制", "鲜嫩", "入味", "一口下去", "绝了"],
        "tone_modifier": "Focus on sensory description, taste experience, and sharing joy",
        "content_angles": ["recipe steps", "taste review", "restaurant discovery", "cooking tips"]
    },
    "travel": {
        "vocabulary": ["打卡", "攻略", "出片", "绝美", "小众", "避坑", "路线", "体验"],
        "tone_modifier": "Focus on experience, visual appeal, and practical tips",
        "content_angles": ["itinerary", "hidden gems", "photo spots", "local culture"]
    },
    "education": {
        "vocabulary": ["方法", "提升", "干货", "技巧", "体系", "入门", "进阶", "实战"],
        "tone_modifier": "Focus on practical value, structured learning, and skill development",
        "content_angles": ["step-by-step guide", "common mistakes", "resource sharing", "learning path"]
    },
    "finance": {
        "vocabulary": ["收益", "风险", "配置", "策略", "趋势", "资产", "复利", "稳健"],
        "tone_modifier": "Focus on data, risk awareness, and rational analysis",
        "content_angles": ["market analysis", "strategy breakdown", "risk assessment", "case study"]
    },
    "health": {
        "vocabulary": ["养生", "调理", "改善", "坚持", "效果", "科学", "建议", "习惯"],
        "tone_modifier": "Focus on scientific basis, practical advice, and gradual improvement",
        "content_angles": ["health tips", "myth busting", "routine building", "expert advice"]
    },
    "fashion": {
        "vocabulary": ["穿搭", "搭配", "质感", "风格", "单品", "look", "高级感", "氛围感"],
        "tone_modifier": "Focus on aesthetics, personal style, and trend awareness",
        "content_angles": ["outfit ideas", "trend analysis", "style guide", "brand review"]
    }
}


def load_json(path):
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def generate_copy_id(copies):
    today = datetime.now().strftime("%Y%m%d")
    prefix = f"copy_{today}_"
    max_num = 0
    for cid in copies:
        if cid.startswith(prefix):
            try:
                num = int(cid[len(prefix):])
                if num > max_num:
                    max_num = num
            except ValueError:
                pass
    return f"{prefix}{max_num + 1:03d}"


def cmd_init(args):
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(COPIES_PATH):
        save_json(COPIES_PATH, {})
    save_json(PLATFORMS_PATH, PLATFORM_GUIDES)
    return {"status": "ok", "message": "Data files initialized", "files": [COPIES_PATH, PLATFORMS_PATH]}


def cmd_adapt(args):
    text = args.text
    if args.file:
        filepath = os.path.abspath(args.file)
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()

    if not text:
        return {"status": "error", "message": "No text provided. Use --text or --file"}

    platforms = []
    if args.platform:
        platforms.append(args.platform)
    if args.platforms:
        for p in args.platforms.split(","):
            p = p.strip()
            if p and p not in platforms:
                platforms.append(p)

    if not platforms:
        return {"status": "error", "message": "No platform specified. Use --platform or --platforms"}

    invalid = [p for p in platforms if p not in PLATFORM_GUIDES]
    if invalid:
        return {"status": "error", "message": f"Unknown platform(s): {', '.join(invalid)}", "valid_platforms": list(PLATFORM_GUIDES.keys())}

    platform_data = load_json(PLATFORMS_PATH)
    if not platform_data:
        platform_data = PLATFORM_GUIDES

    result = {
        "status": "ok",
        "original_text": text,
        "original_length": len(text),
        "platforms": {}
    }

    if args.industry:
        if args.industry not in INDUSTRY_MODIFIERS:
            return {"status": "error", "message": f"Unknown industry: {args.industry}", "valid_industries": list(INDUSTRY_MODIFIERS.keys())}
        result["industry"] = args.industry
        result["industry_modifier"] = INDUSTRY_MODIFIERS[args.industry]

    for p in platforms:
        guide = platform_data.get(p, PLATFORM_GUIDES.get(p))
        if guide:
            result["platforms"][p] = {
                "display_name": guide["display_name"],
                "style": guide["style"],
                "rules": guide["rules"],
                "title_format": guide["title_format"],
                "body_format": guide["body_format"],
                "cta_examples": guide["cta_examples"],
                "max_length": guide["max_length"],
                "tone": guide["tone"]
            }

    return result


def cmd_save(args):
    copies = load_json(COPIES_PATH)
    copy_id = generate_copy_id(copies)
    tags = []
    if args.tags:
        tags = [t.strip() for t in args.tags.split(",") if t.strip()]

    copy = {
        "id": copy_id,
        "title": args.title,
        "original": args.original,
        "original_length": len(args.original),
        "adapted": {},
        "tags": tags,
        "created_at": datetime.now().isoformat()
    }

    if args.adapted:
        try:
            adapted = json.loads(args.adapted)
            copy["adapted"] = adapted
        except json.JSONDecodeError:
            copy["adapted"] = {"raw": args.adapted}

    copies[copy_id] = copy
    save_json(COPIES_PATH, copies)
    return {"status": "ok", "message": "Copy saved", "copy": copy}


def cmd_list(args):
    copies = load_json(COPIES_PATH)
    if not copies:
        return {"status": "ok", "copies": [], "total": 0}
    result = []
    for cid, copy in sorted(copies.items(), key=lambda x: x[1].get("created_at", ""), reverse=True):
        result.append({
            "id": copy["id"],
            "title": copy["title"],
            "original_length": copy.get("original_length", 0),
            "adapted_platforms": list(copy.get("adapted", {}).keys()),
            "tags": copy.get("tags", []),
            "created_at": copy.get("created_at", "")
        })
    return {"status": "ok", "copies": result, "total": len(result)}


def cmd_view(args):
    copies = load_json(COPIES_PATH)
    copy = copies.get(args.id)
    if not copy:
        return {"status": "error", "message": f"Copy not found: {args.id}"}
    return {"status": "ok", "copy": copy}


def cmd_search(args):
    copies = load_json(COPIES_PATH)
    keyword = args.keyword.lower()
    results = []
    for cid, copy in copies.items():
        searchable = f"{copy.get('title', '')} {copy.get('original', '')} {' '.join(copy.get('tags', []))} {' '.join(copy.get('adapted', {}).values())}".lower()
        if keyword in searchable:
            results.append({
                "id": copy["id"],
                "title": copy["title"],
                "original_length": copy.get("original_length", 0),
                "adapted_platforms": list(copy.get("adapted", {}).keys()),
                "tags": copy.get("tags", []),
                "created_at": copy.get("created_at", "")
            })
    return {"status": "ok", "keyword": args.keyword, "results": results, "total": len(results)}


def cmd_platform_list(args):
    platform_data = load_json(PLATFORMS_PATH)
    if not platform_data:
        platform_data = PLATFORM_GUIDES
    result = []
    for name, guide in platform_data.items():
        result.append({
            "name": name,
            "display_name": guide.get("display_name", name),
            "style": guide.get("style", ""),
            "max_length": guide.get("max_length", 0),
            "tone": guide.get("tone", "")
        })
    return {"status": "ok", "platforms": result, "total": len(result)}


def cmd_platform_view(args):
    platform_data = load_json(PLATFORMS_PATH)
    if not platform_data:
        platform_data = PLATFORM_GUIDES
    guide = platform_data.get(args.name)
    if not guide:
        return {"status": "error", "message": f"Platform not found: {args.name}", "valid_platforms": list(platform_data.keys())}
    return {"status": "ok", "platform": guide}


def main():
    parser = argparse.ArgumentParser(description="Multi-platform copywriter adapter")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("init")

    adapt_parser = subparsers.add_parser("adapt")
    adapt_parser.add_argument("--text", default="")
    adapt_parser.add_argument("--file", default="")
    adapt_parser.add_argument("--platform", choices=list(PLATFORM_GUIDES.keys()), default="")
    adapt_parser.add_argument("--platforms", default="")
    adapt_parser.add_argument("--industry", choices=list(INDUSTRY_MODIFIERS.keys()), default="")

    save_parser = subparsers.add_parser("save")
    save_parser.add_argument("--title", required=True)
    save_parser.add_argument("--original", required=True)
    save_parser.add_argument("--adapted", default="")
    save_parser.add_argument("--tags", default="")

    subparsers.add_parser("list")

    view_parser = subparsers.add_parser("view")
    view_parser.add_argument("--id", required=True)

    search_parser = subparsers.add_parser("search")
    search_parser.add_argument("--keyword", required=True)

    platform_parser = subparsers.add_parser("platform")
    platform_sub = platform_parser.add_subparsers(dest="platform_command")
    platform_sub.add_parser("list")
    platform_view_parser = platform_sub.add_parser("view")
    platform_view_parser.add_argument("--name", required=True)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    result = None

    if args.command == "init":
        result = cmd_init(args)
    elif args.command == "adapt":
        result = cmd_adapt(args)
    elif args.command == "save":
        result = cmd_save(args)
    elif args.command == "list":
        result = cmd_list(args)
    elif args.command == "view":
        result = cmd_view(args)
    elif args.command == "search":
        result = cmd_search(args)
    elif args.command == "platform":
        if not args.platform_command:
            result = {"status": "error", "message": "Platform subcommand required: list, view"}
        elif args.platform_command == "list":
            result = cmd_platform_list(args)
        elif args.platform_command == "view":
            result = cmd_platform_view(args)
    else:
        result = {"status": "error", "message": f"Unknown command: {args.command}"}

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
