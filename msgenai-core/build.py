# -*- coding: utf-8 -*-
"""把微软《Generative AI for Beginners》组装成单文件中文图解 HTML。
   复用既有教程的交互骨架，内容严格基于官方中文课程内容，配色与品牌符号切换为微软 GenAI 版本。"""
import io, os, re, json, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(os.path.dirname(ROOT), 'AI智能体零基础学习教程.html')
OUT = os.path.join(os.path.dirname(ROOT), '微软生成式AI-零基础图解教程.html')
sys.path.insert(0, ROOT)
from lessons import LESSONS
from content import ANSWERS
from extra_bank import CH1, CH2, CH3
from mobile_figs import make_mobile_figure

TITLE = '微软教你玩转生成式 AI｜零基础图解教程'
SHORT = '微软教你玩转生成式 AI'
DESC = ('微软《Generative AI for Beginners》中文零基础图解版：'
        '从大模型原理、提示工程，到文本/图像/聊天/搜索应用、函数调用、RAG、智能体与安全落地，'
        '把官方 22 课重组为 14 课，不需要编程基础。')
SRC_URL = 'https://github.com/microsoft/generative-ai-for-beginners'

s = io.open(BASE, encoding='utf-8').read()
orig = len(s)

# ---------- 1. head 元信息 ----------
s = re.sub(r'<title>.*?</title>', '<title>' + TITLE + '</title>', s, count=1)
s = re.sub(r'<meta name="description" content="[^"]*"',
           '<meta name="description" content="' + DESC + '"', s, count=1)
s = re.sub(r'<meta name="keywords" content="[^"]*"',
           '<meta name="keywords" content="微软,生成式AI,大模型,LLM,提示工程,RAG,函数调用,AI智能体,零基础图解教程"',
           s, count=1)
s = re.sub(r'<meta property="og:title" content="[^"]*"',
           '<meta property="og:title" content="' + SHORT + '"', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*"',
           '<meta property="og:description" content="14 节中文图解课，把 fast.ai 深度学习实战课讲成零基础也能懂的入门指南。"', s, count=1)

# ---------- 2. JSON-LD ----------
ld_start = s.index('<script type="application/ld+json">')
ld_end = s.index('</script>', ld_start) + len('</script>')
chapters = []
for i, lv in enumerate(LESSONS):
    m = re.search(r'<h2>(.*?)<span class="lesson-tag"', lv)
    name = re.sub('<[^>]+>', '', m.group(1)).strip() if m else '第 %d 课' % i
    chapters.append({'@type': 'Chapter', 'name': '第 %d 课 %s' % (i, name), 'position': i + 1})
chapters.append({'@type': 'Chapter', 'name': '术语速查表', 'position': 15})
ld = {
    '@context': 'https://schema.org', '@type': 'LearningResource',
    'name': TITLE, 'description': DESC, 'inLanguage': 'zh-CN',
    'learningResourceType': 'tutorial', 'educationalLevel': 'beginner',
    'teaches': ['生成式AI', '大语言模型', '提示工程', '文本与图像生成', '语义搜索',
                '函数调用', 'RAG检索增强', '负责任AI', 'AI智能体'],
    'license': 'https://creativecommons.org/licenses/by/4.0/', 'isAccessibleForFree': True,
    'author': [
        {'@type': 'Organization', 'name': 'Microsoft（课程原名《Generative AI for Beginners》）'},
        {'@type': 'Person', 'name': '老王AI瞎bb（中文图解版）', 'url': 'https://github.com/laowang-ai-xbb'}
    ],
    'citation': SRC_URL, 'hasPart': chapters
}
s = s[:ld_start] + '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>' + s[ld_end:]

# ---------- 3. 侧边栏目录 ----------
nav_groups = [
    ('起步 · 看懂概念', [(0, '课程导览'), (1, '大模型怎么说话'), (2, '怎么选模型'), (3, '负责任使用')]),
    ('提示 · 核心技能', [(4, '提示工程基础'), (5, '高级提示技巧'), (6, '文本生成应用')]),
    ('动手 · 各类应用', [(7, '聊天应用'), (8, '语义搜索'), (9, '图像生成'), (10, 'RAG检索增强'), (11, '函数调用'), (12, '低代码应用')]),
    ('收尾 · 落地与进阶', [(13, '安全运营与进阶')]),
]
nav = '<aside class="sidebar" aria-label="课程目录">\n'
nav += ('  <div class="brand">\n    <div class="brand-top">\n      <div class="logo"><span class="dot">✦</span><span class="logo-text">' + SHORT + '</span></div>\n'
        '      <button class="drawer-close" data-act="close" aria-label="关闭目录">×</button>\n    </div>\n'
        '    <p>微软生成式 AI 中文图解版<br>官方 22 课重组为 14 课 + 1 张术语表</p>\n  </div>\n  <nav>\n')
for gt, items in nav_groups:
    nav += '    <div class="nav-group">\n      <div class="gt">' + gt + '</div>\n'
    for n, label in items:
        nav += '      <a href="#c%d"><span class="n">%d</span><span class="lbl">%s</span></a>\n' % (n, n, label)
    nav += '    </div>\n'
nav += ('    <div class="nav-group">\n      <div class="gt">附录 · 查与练</div>\n'
        '      <a href="#gloss"><span class="n">★</span><span class="lbl">术语速查表</span></a>\n'
        '      <a href="#exams"><span class="n">✎</span><span class="lbl">章节测试</span></a>\n'
        '      <a href="#finalexam"><span class="n">🏁</span><span class="lbl">全书测试</span></a>\n'
        '    </div>\n  </nav>\n</aside>')
a = s.index('<aside class="sidebar"')
b = s.index('</aside>', a) + len('</aside>')
s = s[:a] + nav + s[b:]

# ---------- 4. hero 区 ----------
s = re.sub(r'<b>\d+</b><span>节课程</span>', '<b>14</b><span>节课程</span>', s, count=1)
s = re.sub(r'<b>\d+</b><span>张原创图解</span>', '<b>14</b><span>张原创图解</span>', s, count=1)
s = re.sub(r'<b>\d+</b><span>张术语卡</span>', '<b>52</b><span>张术语卡</span>', s, count=1)
s = re.sub(r'<p class="lead">把微软《Generative AI for Beginners》官方 22 课按零基础学习逻辑重组为 14 课：从大模型原理、提示工程，到文本/图像/聊天/搜索应用、函数调用、RAG 与智能体，全程基于官方中文课程内容改编，不需要编程基础。</p>',
           '<p class="lead">把 fast.ai 创始人 Jeremy Howard 的深度学习实战经验拆成一条零基础学习路线：'
           '五分钟造出第一个模型、看懂梯度下降、玩转迁移学习。全球 600 万+ 播放的免费课程，'
           '从「是什么」讲到「怎么用」，不需要编程基础。</p>',
           s, count=1, flags=re.S)
s = re.sub(r'目标 · 从 0 到看懂生成式 AI 应用怎么落地<]*', '目标 · 从 0 到看懂深度学习怎么落地', s, count=1)
s = re.sub(r'(<h1[^>]*>).*?(</h1>)', r'\1' + SHORT + r'\2', s, count=1, flags=re.S)
# hero 签名/reads
s = s.replace('微软教你玩转生成式 AI', SHORT)
s = s.replace('微软教你玩转生成式 AI', SHORT)

# ---------- 5. 课程正文 ----------
a = s.index('<section class="lesson" id="c0">')
b = s.index('<section class="lesson" id="exams">')
body = '\n<!-- ==================== 正文：fast.ai 深度学习 ==================== -->\n'
body += '\n\n'.join(LESSONS) + '\n\n'
s = s[:a] + body + s[b:]
# 课内自测的权威答案随 DOM 输出
if len(LESSONS) != len(ANSWERS):
    raise RuntimeError('LESSONS 与 ANSWERS 数量不一致')
for _qi, _answer in enumerate(ANSWERS):
    _old = '<div class="quiz" data-quiz="%d">' % _qi
    _new = '<div class="quiz" data-quiz="%d" data-correct="%d">' % (_qi, _answer)
    if s.count(_old) != 1:
        raise RuntimeError('课内自测序号异常: %d' % _qi)
    s = s.replace(_old, _new, 1)

# ---------- 6. 术语表 ----------
GLOSS = [
 ('生成式 AI','Generative AI','能生成文本、图像等内容的人工智能。'),
 ('大语言模型','LLM','处理和生成文字的大模型，如 GPT。'),
 ('Transformer','Transformer','用注意力机制处理语言的主流架构。'),
 ('词元','Token','模型处理文字的最小单位。'),
 ('分词器','Tokenizer','把文字切成 token 的工具。'),
 ('提示','Prompt','你输入给 AI 的任务指令。'),
 ('补全','Completion','模型针对提示生成的内容。'),
 ('温度','Temperature','控制生成随机性的参数，0 稳定 1 多样。'),
 ('上下文窗口','Context Window','模型一次能处理的文字量上限。'),
 ('提示工程','Prompt Engineering','设计优化提示以获得更好输出的技术。'),
 ('零样本','Zero-shot','不给示例、直接下指令。'),
 ('少样本','Few-shot','在提示里给几个示例让模型照着学。'),
 ('思维链','Chain of Thought','让模型写出推理步骤再给答案的技巧。'),
 ('自我精炼','Self-refine','让模型先回答、再评议、再改进。'),
 ('涌现特性','Emergent','模型规模上来后才出现的能力。'),
 ('幻觉','Hallucination','生成看似真实实则虚假内容的现象。'),
 ('虚构','Fabrication','课程建议替代"幻觉"的说法，更符合负责任 AI。'),
 ('负责任 AI','Responsible AI','公平、可靠、透明、可信的 AI 实践。'),
 ('内容安全','Content Safety','检测过滤有害内容的机制。'),
 ('基础模型','Foundation Model','海量数据训练、可作其他模型基础的大模型。'),
 ('多模态','Multimodal','能处理文字外图像/音频/视频输入的模型。'),
 ('专有模型','Proprietary Model','厂商托管、不开放权重的模型。'),
 ('开放权重','Open Weights','可下载检查、可自部署的模型。'),
 ('嵌入','Embedding','把文本表示成能反映语义的数字向量。'),
 ('语义搜索','Semantic Search','按意思而非字面关键词搜索。'),
 ('余弦相似度','Cosine Similarity','衡量两个向量方向接近程度的算法。'),
 ('向量数据库','Vector Database','专门存向量、快速找相似内容的数据库。'),
 ('扩散模型','Diffusion','通过逐步去噪生成图像的模型。'),
 ('元提示','Meta Prompt','前置的、给输出设边界的提示。'),
 ('RAG','Retrieval-Augmented Generation','先检索资料再让模型基于资料回答。'),
 ('切块','Chunking','把长文档切成便于检索的小段。'),
 ('混合搜索','Hybrid Search','关键词搜索与向量搜索结合。'),
 ('函数调用','Function Calling','让模型按结构输出、由程序执行外部功能。'),
 ('结构化输出','Structured Output','格式统一、便于程序处理的输出。'),
 ('低代码','Low-code','以拖拽和少量代码为主的开发方式。'),
 ('AI Builder','AI Builder','Power Platform 里的低代码 AI 模型工具。'),
 ('MCP','Model Context Protocol','连接 AI 与外部工具的标准协议。'),
 ('用户体验','UX','产品好不好用、顺不顺手的体验设计。'),
 ('可解释性','Explainability','让用户理解 AI 为何这样输出。'),
 ('数据投毒','Data Poisoning','往训练数据里掺脏数据破坏模型。'),
 ('提示注入','Prompt Injection','用恶意提示诱导 AI 越过规则。'),
 ('LLMOps','LLMOps','大模型应用的持续运营与评估方法。'),
 ('依据充分性','Groundedness','回答是否有可靠依据支撑。'),
 ('黄金测试集','Golden Test Set','一组代表性提示及预期行为，用来反复评估。'),
 ('智能体','AI Agent','课程定义：LLM + 状态 + 工具。'),
 ('人在环路','Human-in-the-loop','关键决策由人审批把关。'),
 ('微调','Fine-tuning','用额外数据重新训练模型本身。'),
 ('开源模型','Open Source Model','可公开检查权重与代码的模型。'),
 ('小型语言模型','SLM','小而快、能在本地跑的语言模型。'),
 ('红队测试','Red Teaming','主动攻击系统以发现漏洞的安全测试。'),
 ('近因效应','Recency Bias','模型更看重提示中靠后的内容。'),
 ('系统消息','System Message','给 AI 设定角色、边界和输出格式的指令。'),
]
rows = '\n'.join('        <tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in GLOSS)
gloss_new = ('<section class="lesson" id="gloss">\n  <div class="lesson-head">\n'
             '    <span class="lesson-num">附录</span>\n'
             '    <div><h2>术语速查表：一张表看懂所有黑话<span class="lesson-tag">收藏</span></h2>'
             '<p class="lesson-sub">忘了哪个词，回来查。</p></div>\n  </div>\n\n'
             '  <div class="tbl-wrap">\n    <table>\n      <thead><tr><th>中文</th><th>英文</th><th>大白话</th></tr></thead>\n'
             '      <tbody>\n' + rows + '\n      </tbody>\n    </table>\n  </div>\n'
             '</section>')
a = s.index('<section class="lesson" id="gloss">')
b = s.index('</section>', a) + len('</section>')
s = s[:a] + gloss_new + s[b:]

# ---------- 7. 题库 ----------
quiz_items = []
for i, lv in enumerate(LESSONS):
    m = re.search(r'<div class="quiz" data-quiz="\d+">(.*?)</div><!-- src:', lv, re.S)
    if not m:
        continue
    chunk = m.group(1)
    qm = re.search(r'<div class="quiz-q"><span class="quiz-n">[^<]*</span>(.*?)</div>', chunk, re.S)
    opts = re.findall(r'data-i="\d+">[A-D]\. ([^<]*)</button>', chunk)
    exp = re.search(r'<div class="quiz-exp"[^>]*>(.*?)</div>', chunk, re.S)
    srcm = re.search(r'<!-- src:([^ ]+) -->', lv)
    if not (qm and len(opts) == 4 and exp):
        print('WARN quiz parse fail at', i)
        continue
    qq = re.sub('<[^>]+>', '', qm.group(1)).strip()
    e = re.sub('<[^>]+>', '', exp.group(1)).strip()
    quiz_items.append({'q': qq, 'o': opts, 'a': ANSWERS[i % len(ANSWERS)],
                       'e': e, 's': (srcm.group(1) if srcm else '课程自测')})

boards2 = {}
for i, item in enumerate(quiz_items):
    key = 'board%d' % (i // 5 + 1)
    boards2.setdefault(key, {'chapters': [], 'items': []})
    boards2[key]['chapters'].append(i)
    boards2[key]['items'].append(item)
boards = {}
for bname, items in [('board1', CH1), ('board2', CH2), ('board3', CH3)]:
    boards.setdefault(bname, {'chapters': [], 'items': []})
    boards[bname]['items'].extend(items)
extra_mix = CH1[:5] + CH2[:6] + CH3[:6]
boards.setdefault('board4', {'chapters': [], 'items': []})['items'].extend(extra_mix)
for k, v in boards2.items():
    v['chapters'] = sorted(set(v['chapters']))
    if k in boards:
        boards[k]['chapters'] = v['chapters'] + boards[k]['chapters']
        boards[k]['items'] = v['items'] + boards[k]['items']
    else:
        boards[k] = v

# 重排补充题选项，让整体答案分布均匀
_target = [1, 2, 0, 3, 2, 0, 3, 1, 0, 3, 1, 2, 3, 1, 2, 0]
for _bi, (_bk, _bv) in enumerate(sorted(boards.items())):
    for _ii, _q in enumerate(_bv['items']):
        if _ii < 5:
            continue
        _want = _target[(_bi * 5 + _ii) % len(_target)]
        if _q['a'] == _want:
            continue
        _corr = _q['o'][_q['a']]
        _rest = [o for j, o in enumerate(_q['o']) if j != _q['a']]
        _new, _ri = [], 0
        for _j in range(4):
            if _j == _want: _new.append(_corr)
            else: _new.append(_rest[_ri]); _ri += 1
        _q['o'] = _new
        _q['a'] = _want

bank = 'var QUIZ_BANK=' + json.dumps(boards, ensure_ascii=False, separators=(',', ':')) + ';'
s = re.sub(r'var QUIZ_BANK=\{.*?\};\n', lambda m: bank + '\n', s, count=1, flags=re.S)

# ---------- 8. 品牌口径（清理共享骨架里前作的所有品牌痕迹）----------
brand_repl = {
 'Anthropic 教你造 AI Agent': SHORT,
 'Anthropic FDE教你在大厂落地 AI 智能体': SHORT,
 'Anthropic 工程师教你落地 AI Agent': SHORT,
 'Anthropic FDE 团队实战手册中文图解版': '微软生成式 AI 中文图解版',
 'Anthropic 教你<br>': '微软教你<br>',
 '造 AI Agent': '学生成式 AI',
 '看懂大厂落地 AI': '看懂生成式 AI',
 '大厂怎么落地 AI': '生成式 AI 怎么落地',
 'FDE 预备役': '生成式 AI 入门',
 'Agent 架构师预备役': '生成式 AI 入门',
 '满分！你已经摸到 FDE 的门了': '满分！你已经摸到生成式 AI 的门了',
 '满分！你已经摸到 Agent 架构师的门了': '满分！你已经摸到生成式 AI 的门了',
 '段位：FDE 预备役': '段位：生成式 AI 入门',
 '段位：Agent 架构师预备役': '段位：生成式 AI 入门',
 '我看到你在读《Anthropic FDE教你在大厂落地 AI 智能体》': '我看到你在读《微软教你玩转生成式 AI》',
 '我看到你在读《Anthropic 教你造 AI Agent》': '我看到你在读《微软教你玩转生成式 AI》',
 '我看到你在读《Anthropic大企业AI落地指南》': '我看到你在读《微软教你玩转生成式 AI》',
 '我看到你在读《硅谷大牛教你做 AI Evals》': '我看到你在读《微软教你玩转生成式 AI》',
 '我看到你在读《fast.ai 创始人教你深度学习》': '我看到你在读《微软教你玩转生成式 AI》',
 "'Anthropic FDE 团队'": "'微软'",
 "'Anthropic'": "'微软'",
 "'fast.ai'": "'微软'",
 '你距离Anthropic团队更近了': '你离生成式 AI 入门更近了',
 '你离 Agent 架构师更近了': '你离生成式 AI 入门更近了',
 '你离 Evals 内行更近了': '你离生成式 AI 入门更近了',
 '你离深度学习入门更近了': '你离生成式 AI 入门更近了',
 'class="wm" aria-hidden="true">Anthropic FDE · 大厂落地 AI 智能体': 'class="wm" aria-hidden="true">微软 · 生成式 AI 入门',
 'class="wm" aria-hidden="true">Anthropic · Building Effective Agents': 'class="wm" aria-hidden="true">微软 · 生成式 AI 入门',
 'class="wm" aria-hidden="true">Hamel · AI Evals FAQ': 'class="wm" aria-hidden="true">微软 · 生成式 AI 入门',
 '内容原作：fast.ai《Practical Deep Learning for Coders》': '内容原作：微软《Generative AI for Beginners》',
 '内容原作：Google Gemini 团队《Building Reliable AI Agents with Gemini Neon 4》。本页为中文零基础图解改写版，按学习逻辑重新编排、补充白话解释与原创示意图，非逐字翻译。':
   '内容原作：微软《Generative AI for Beginners》（Microsoft Cloud Advocates）。本页基于官方中文课程内容改编，按零基础学习逻辑重组为 14 课，补充白话解释与原创示意图，非逐字翻译。',
 'https://github.com/laowang-ai-xbb/anthropic-fde-agent-field-guide': 'https://github.com/laowang-ai-xbb/ms-genai-illustrated-zh',
 'https://github.com/laowang-ai-xbb/effective-agents-illustrated': 'https://github.com/laowang-ai-xbb/ms-genai-illustrated-zh',
 'https://github.com/laowang-ai-xbb/evals-illustrated': 'https://github.com/laowang-ai-xbb/ms-genai-illustrated-zh',
 'https://github.com/laowang-ai-xbb/fastai-illustrated-zh': 'https://github.com/laowang-ai-xbb/ms-genai-illustrated-zh',
 'AI Agent,Building Effective Agents,Anthropic,工作流,提示词链,路由,并行,调度者,评估循环,ACI,工具设计,零基础图解教程':
     '微软,生成式AI,大模型,LLM,提示工程,RAG,函数调用,AI智能体,零基础图解教程',
 'fast.ai,深度学习,Practical Deep Learning,Jeremy Howard,迁移学习,梯度下降,CNN,零基础图解教程':
     '微软,生成式AI,大模型,LLM,提示工程,RAG,函数调用,AI智能体,零基础图解教程',
 'AI Evals FAQ 中文图解版': '微软生成式 AI 中文图解版',
 'fast.ai 深度学习中文图解版': '微软生成式 AI 中文图解版',
 'AI Evals 图解课': '生成式 AI 图解课',
 'fast.ai 图解课': '生成式 AI 图解课',
 'Evals 内行': '生成式 AI 入门',
 '看懂 AI Evals': '看懂生成式 AI',
 '我看懂了 AI Evals': '我看懂了生成式 AI',
 '· AI Evals 图解课': '· 生成式 AI 图解课',
 '· Anthropic 造 Agent 图解课': '· 生成式 AI 图解课',
 '· fast.ai 图解课': '· 生成式 AI 图解课',
}
for _old, _new in brand_repl.items():
    s = s.replace(_old, _new)

# ---------- 8a. 共享骨架里的 Google/Gemini/Agent 残留：全量清洗 ----------
# BASE 是最早的 Google 版教程，交互 JS / 证书 / 分享文案里仍有大量旧品牌字符串。
# 之前四套教程是逐级继承（Google→Anthropic→Agents→Evals），各自只清洗上一层；
# fast.ai 直接继承 Google 版，必须在这里一次性清干净。
s = re.sub(r'\s*<details><summary>原作参考资料（8 个视频来源）</summary>.*?</details>',
           '', s, count=1, flags=re.S)
s = s.replace('内容原作：Google Gemini 团队《Building Reliable AI Agents with Gemini Neon 4》。本页为中文零基础图解改写版，按学习逻辑重新编排、补充白话解释与原创示意图，非逐字翻译。',
              '内容原作：fast.ai《Practical Deep Learning for Coders》（Jeremy Howard & Rachel Thomas）。本页为中文零基础图解改写版，按学习逻辑重新编排、补充白话解释与原创示意图，非逐字翻译。')
# h1 innerHTML 彩蛋（注意：这里原字符串是普通双引号 class="grad"，旧正则多转义了一层导致从未命中）
s = re.sub(r"h1\.innerHTML='[^']*<br><span class=\"grad\">[^']*</span>';",
           "h1.innerHTML='fast.ai 创始人教你<br><span class=\"grad\">零基础深度学习</span>';", s, count=1)
_google_copy = [
 ('Google Gemini 团队教你造AI智能体', SHORT),
 ('教你造AI智能体', '学生成式 AI'),
 ('造AI智能体', '学生成式 AI'),
 ('🎯 目标：从 0 到能设计可靠智能体', '🎯 目标：从 0 到看懂生成式 AI 落地'),
 ('🏆 优秀！你已经掌握了可靠智能体的核心框架。', '🏆 优秀！你已经掌握了生成式 AI 的核心框架。'),
 ("title:'我的 AI 智能体学习笔记'", "title:'我的生成式 AI 学习笔记'"),
 ("title:'教你造AI智能体 · '+courseName(id)", "title:'学生成式 AI · '+courseName(id)"),
 ('/* ===== 段位证书：Canvas 绘制（Google 设计语言）+ 三出口 ===== */',
  '/* ===== 段位证书：Canvas 绘制（微软风格）+ 三出口 ===== */'),
 ('/* 顶部 Google 四色条 */', '/* 顶部微软科技蓝条 */'),
 ("ctx.fillText('Google Gemini 团队',W/2,235);", "ctx.fillText('微软生成式 AI',W/2,235);"),
 ("ctx.fillText('fast.ai 图解课',W/2,235);", "ctx.fillText('微软生成式 AI',W/2,235);"),
 ("ctx.fillText('教你造AI智能体',W/2,305);", "ctx.fillText('玩转生成式 AI',W/2,305);"),
 ("ctx.fillText('零基础深度学习',W/2,305);", "ctx.fillText('玩转生成式 AI',W/2,305);"),
 ("ctx.fillText('AI 智能体',W/2,580);", "ctx.fillText('生成式 AI',W/2,580);"),
 ("ctx.fillText('深度学习',W/2,580);", "ctx.fillText('生成式 AI',W/2,580);"),
 ("title:'我学会造了 AI 智能体'", "title:'我学会了生成式 AI'"),
 ('学会造 AI 智能体', '学会生成式 AI'),
 ('满分 19/19！', '满分 14/14！'),
 ('满分！可以去应聘 Google 了 😎', '满分！你已经摸到生成式 AI 的门了 🎓'),
 ('/* Google 品牌四色 + Gemini 渐变（产品身份色） */', '/* 微软科技蓝（品牌色） */'),
 ('（中性 Google 蓝）', '（中性科技蓝）'),
 ('/* 认证卡（Google 风） */', '/* 认证卡（微软风） */'),
 ("{min:0, name:'入门学徒', sub:'Agent Novice'}", "{min:0, name:'生成式 AI 入门', sub:'GenAI Beginner'}"),
 ("{min:0, name:'深度学习入门', sub:'DL Beginner'}", "{min:0, name:'生成式 AI 入门', sub:'GenAI Beginner'}"),
 ("{min:12, name:'架构学徒', sub:'Agent Apprentice'}", "{min:8, name:'应用能手', sub:'App Builder'}"),
 ("{min:8, name:'模型调参手', sub:'Model Tuner'}", "{min:8, name:'应用能手', sub:'App Builder'}"),
 ("{min:16, name:'可靠智能体工程师', sub:'Reliable Agent Engineer'}", "{min:11, name:'生成式 AI 实践者', sub:'GenAI Practitioner'}"),
 ("{min:11, name:'深度学习实践者', sub:'DL Practitioner'}", "{min:11, name:'生成式 AI 实践者', sub:'GenAI Practitioner'}"),
 ("{min:19, name:'Google 预备役', sub:'Google Ready'}", "{min:14, name:'微软 GenAI 毕业生', sub:'GenAI Graduate'}"),
 ("{min:14, name:'fast.ai 毕业生', sub:'fast.ai Graduate'}", "{min:14, name:'微软 GenAI 毕业生', sub:'GenAI Graduate'}"),
]
for _og, _ng in _google_copy:
    s = s.replace(_og, _ng)

# var TERMS：换成 fast.ai 专用术语词典（与正文术语表同源）
_fast_terms = {}
for _zh, _en, _df in GLOSS:
    _fast_terms[_zh] = {'en': _en, 'df': _df}
_terms_js = 'var TERMS=' + json.dumps(_fast_terms, ensure_ascii=False, separators=(',', ':')) + ';'
s = re.sub(r'var TERMS=\{.*?\};\n', lambda m: _terms_js + '\n', s, count=1, flags=re.S)
# 证书署名与画布署名
s = s.replace("ctx.fillText('Anthropic 工程师',W/2,235);", "ctx.fillText('微软生成式 AI',W/2,235);")
s = s.replace("ctx.fillText('AI Evals 图解课',W/2,235);", "ctx.fillText('fast.ai 图解课',W/2,235);")
s = s.replace("ctx.fillText('Gemini 团队实战手册中文图解版 · 已在 GitHub 开源',W/2+25,", "ctx.fillText('微软生成式 AI 中文图解版 · 已在 GitHub 开源',W/2+25,")
s = s.replace('造 AI Agent', '学生成式 AI').replace('大厂怎么落地 AI', '生成式 AI 怎么落地')
s = s.replace('做 AI Evals', '学生成式 AI')
# 品牌标记 svg：换成一个「闪电学习」标记
_FAST_MARK = '<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true" focusable="false"><rect x="2" y="2" width="9" height="9" rx="2" fill="currentColor"/><rect x="13" y="2" width="9" height="9" rx="2" fill="#6CB6F3"/><rect x="2" y="13" width="9" height="9" rx="2" fill="#7A5AF8"/><rect x="13" y="13" width="9" height="9" rx="2" fill="#0CA5A0"/></svg>'
s = s.replace('<span class="dot">✦</span>', '<span class="dot">' + _FAST_MARK + '</span>')
s = s.replace('<a href="#gloss"><span class="n">★</span>', '<a href="#gloss"><span class="n">Aa</span>')
s = s.replace('<a href="#exams"><span class="n">✎</span>', '<a href="#exams"><span class="n">?</span>')
s = s.replace('<div class="cert-star" aria-hidden="true">✦</div>', '<div class="cert-star" aria-hidden="true">M</div>')
s = s.replace('<div class="cert-star" aria-hidden="true">A</div>', '<div class="cert-star" aria-hidden="true">M</div>')
s = s.replace('<div class="cert-star" aria-hidden="true">E</div>', '<div class="cert-star" aria-hidden="true">M</div>')
s = s.replace('✦ 满分 · 金卡 ✦', '满分 · 金卡')
s = s.replace('段位：我学会玩转了生成式 AI', '段位：生成式 AI 入门')

# ---------- 8b. 配色：科技蓝 + 深墨蓝，与科技蓝/科技蓝彻底分离 ----------
_THEME_COLORS = {
    '#D97757': '#2F6FED', '#B85C3C': '#1B4FBF', '#C8643F': '#2F6FED',
    '#E08A6B': '#7FA8F7', '#A8556B': '#E5484D', '#B9382E': '#93222A',
    '#D9A441': '#0EA5A4', '#5E8C6A': '#22A06B', '#F0EEE6': '#F7F9FC',
    '#191919': '#101828', '#5C5A55': '#475467', '#8A8780': '#667085',
    '#E3DFD5': '#D6E0EE', '#F7EDE6': '#E8F0FF', '#FBEDE6': '#E8F0FF',
    '#8B3E20': '#123A94', '#B9B2A4': '#98A2B3', '#6B675F': '#56607F',
    '#4A4841': '#33415C', '#DCD7CB': '#E6E9F0', '#F7F5F0': '#F7F9FC',
    '#F2EFE7': '#EDF3FC', '#1F1E1B': '#0B1220', '#282622': '#131B2E',
    '#B8B4AA': '#B5C0D4', '#3A3731': '#2A3750', '#3A2B24': '#16294A',
    '#F0D9CC': '#D6E6FF', '#174ea6': '#0B7D70', '#f5f9ff': '#F5F9FF',
    '#FAF8F3': '#F7F9FC', '#FBF2DE': '#EAF6FF', '#FAF2DE': '#EAF6FF',
    '#EEF3EC': '#E8F8EF', '#A04335': '#93222A', '#C25B4B': '#E5484D',
    '#F9EAE6': '#FDECEC', '#7C3227': '#123A94', '#A97A22': '#0B7C7B',
    '#C99A3C': '#0EA5A4', '#77591A': '#93370D', '#6F8F79': '#12B76A',
    '#4E6E58': '#027A48', '#3C5944': '#05603A', '#B08A5A': '#0FB5A0',
    '#8A6A3F': '#0E7490', '#6B4F2E': '#155E75', '#F5F0E6': '#ECFEFF',
    '#B07C6E': '#7A5AF8', '#8F5C50': '#6941C6', '#F7EBE7': '#F4F3FF',
    '#704237': '#5925DC', '#A9A297': '#98A2B3', '#777169': '#667085',
    '#F2F0EA': '#F2F4F7',
    # Evals 科技蓝系（若 BASE 含残留）
    '#155EEF': '#2F6FED', '#0E7490': '#1B4FBF', '#84ADFF': '#7FA8F7',
    '#06B6D4': '#0FB5A0', '#D92D20': '#E5484D', '#0EA5A4': '#0EA5A4',
    '#039855': '#22A06B', '#ECFEFF': '#E8F8EF', '#EAF1FF': '#E8F0FF',
    '#101828': '#101828', '#0B4A6F': '#123A94',
    # Google 证书/按钮遗留色（大写十六进制、四色条、网格线）——证书 Canvas 不受 CSS 覆盖
    '#174EA6': '#1B4FBF', '#4285F4': '#2F6FED', '#9B72CB': '#0EA5A4',
    '#EA4335': '#E5484D', '#FBBC04': '#0EA5A4', '#34A853': '#22A06B',
    '#202124': '#101828', '#5f6368': '#475467', '#dadce0': '#D6E0EE',
    '#1e8e3e': '#22A06B', '#81c995': '#0FB5A0',
}
for _old_color, _new_color in _THEME_COLORS.items():
    s = s.replace(_old_color, _new_color)

_FLUENT_OVERRIDE = {"#2F6FED": "#0F6CBD", "#1B4FBF": "#084A8C", "#7FA8F7": "#6CB6F3", "#0EA5A4": "#7A5AF8", "#0B7C7B": "#5638B0", "#E3FAF9": "#F1EDFF", "#0A5E5D": "#3D2785", "#22A06B": "#0CA5A0", "#0E7048": "#087A76", "#E8F8EF": "#E4F8F7", "#0B5C3A": "#075C59", "#7C5CD6": "#B14BC8", "#5638B0": "#5638B0", "#F1EDFF": "#F1EDFF", "#3D2785": "#3D2785", "#E5484D": "#D9466A", "#93222A": "#7E1743", "#FDECEC": "#FDECF2", "#F5B301": "#F2A93B", "#B07D00": "#B47400", "#FFF8E1": "#FFF6E4", "#123A94": "#073B73", "#E8F0FF": "#EAF3FC", "#0FB5A0": "#0CA5A0", "#ECFEFF": "#E4F8F7", "#0B4A6F": "#084A8C", "#039855": "#0CA5A0", "#155EEF": "#0F6CBD", "#0E7490": "#5638B0", "#84ADFF": "#6CB6F3", "#06B6D4": "#0CA5A0", "#D92D20": "#D9466A", "#EAF1FF": "#EAF3FC", "#174EA6": "#084A8C", "#4285F4": "#0F6CBD", "#9B72CB": "#7A5AF8", "#EA4335": "#D9466A", "#FBBC04": "#F2A93B", "#34A853": "#0CA5A0", "#1e8e3e": "#0CA5A0", "#81c995": "#0CA5A0", "#101828": "#0B1420", "#33415C": "#334155", "#475467": "#5B697F", "#56607F": "#607086", "#D6E0EE": "#D8E6F2", "#F7F9FC": "#F5F8FC", "#98A2B3": "#A9B7C9", "#FF2442": "#D9466A"}
for _old_color, _new_color in _FLUENT_OVERRIDE.items():
    s = s.replace(_old_color, _new_color)
s = s.replace('47,111,237', '15,108,205')
s = s.replace('47,111,237', '15,108,205')
s = s.replace('47,111,237', '15,108,205')
s = s.replace('rgba(240,238,230,.96)', 'rgba(247,249,252,.96)')
s = s.replace('rgba(243,246,251,.96)', 'rgba(247,249,252,.96)')
s = s.replace('rgba(31,30,27,.96)', 'rgba(11,18,32,.96)')
s = s.replace('科技蓝', '科技蓝').replace('科技蓝', '科技蓝').replace('AI 质量实验室', '微软课堂')
s = s.replace('质量实验室色系', '微软课堂色系')

_FAST_CSS = '''
/* ---------- 微软课堂：暖金点缀、深墨蓝墨迹、课堂笔记本质感 ---------- */
body{
  background-image:radial-gradient(rgba(15,108,205,.07) 1px,transparent 1px);
  background-size:26px 26px;
}
html[data-theme="dark"] body{
  background-image:radial-gradient(rgba(108,182,243,.08) 1px,transparent 1px);
}
.brand .logo .dot{border-radius:9px;background:var(--gemini)}
.hero .tag,.hero .meta span{border-radius:9px;letter-spacing:.02em}
.hero-stats b{font-family:ui-monospace,"Cascadia Mono","SFMono-Regular",Consolas,monospace!important}
.hero-stats>*,.readme .card,.oneline{border-radius:13px}
.hero-sign{border-radius:14px}
html[data-theme="dark"] .cert-card h3{color:var(--ink)}
'''
_FLUENT_CSS = '''
/* ---------- 微软 Fluent 视觉统一：磁贴标记、亚克力卡片、Segoe UI ---------- */
body{font-family:"Segoe UI","Microsoft YaHei","PingFang SC",system-ui,sans-serif!important}
.brand .logo .dot{border-radius:9px!important}
.hero,.readme .card,.oneline,.cert-card,.lesson{
  border-radius:18px!important;
  box-shadow:0 8px 28px rgba(15,108,205,.07)!important;
}
.hero .tag,.hero .meta span,.lesson-num{border-radius:999px!important}
.lesson-num{background:var(--brandgrad)!important;color:#fff!important}
.hero h1 .grad{background:var(--brandgrad)!important;-webkit-background-clip:text!important;background-clip:text!important}
.cert-card{background-image:linear-gradient(135deg,rgba(15,108,205,.06),rgba(122,90,248,.05))!important}
html[data-theme="dark"] .lesson{background:rgba(13,32,58,.66)!important}
'''
_labs = s.rindex('</style>')
s = s[:_labs] + '\n' + _FLUENT_CSS + '\n' + s[_labs:]
s = s[:_labs] + '\n' + _FAST_CSS + '\n' + s[_labs:]

# ---------- 8c. 移动端竖版图解 ----------
import re as _re2
s = _re2.sub(r'\n?<figure class="mobile-only".*?</figure>', '', s, flags=_re2.S)
_figs = _re2.findall(r'<figure aria-label=.*?</figure>', s, _re2.S)
print('mobile figures generated:', len(_figs))
for _i, _fig in enumerate(_figs, 1):
    _mf = make_mobile_figure(_fig, _i)
    if _mf:
        s = s.replace(_fig, _fig + '\n' + _mf, 1)

_MOBILE_CSS = '''
/* ---------- 图解双版本：PC 横版 / 手机竖版 ---------- */
figure.mobile-only{display:none}
@media (max-width:640px){
  figure:not(.mobile-only){display:none}
  figure.mobile-only{display:block}
  .diagram{overflow:visible!important}
  .diagram .wm+svg{min-width:0!important;width:100%!important;height:auto!important}
  .diagram svg{width:100%!important;height:auto!important;max-width:100%!important}
}
'''
_l2 = s.rindex('</style>')
s = s[:_l2] + '\n' + _MOBILE_CSS + '\n' + s[_l2:]

# ---------- 9. 无障碍课程地图 ----------
s = re.sub(r'(<nav data-a11y-map[^>]*>).*?(</nav>)',
           lambda m: m.group(1) + ''.join('<a href="#c%d">第%d课</a>' % (i, i) for i in range(14)) +
           '<a href="#gloss">术语表</a><a href="#exams">章节测试</a><a href="#finalexam">全书测试</a>' + m.group(2),
           s, count=1, flags=re.S)

# ---------- 10. 证书画布口径 ----------
s = s.replace("ctx.fillText('玩转生成式 AI',W/2,305)", "ctx.fillText('深度学习',W/2,305)")
s = s.replace("ctx.fillText('玩转生成式 AI',W/2,305)", "ctx.fillText('深度学习',W/2,305)")

# ---------- 11. 头像内嵌 + 遗留符号 / 旧仓库链接 ----------
import base64
_av = os.path.join(os.path.dirname(ROOT), 'avatar.png')
with open(_av, 'rb') as _f:
    _avb64 = 'data:image/png;base64,' + base64.b64encode(_f.read()).decode('ascii')
s = s.replace('src="./avatar.png"', 'src="' + _avb64 + '"')
s = s.replace('https://github.com/laowang-ai-xbb/ai-agent-visual-playbook',
              'https://github.com/laowang-ai-xbb/ms-genai-illustrated-zh')
s = s.replace('✦', '◆').replace('★', '♥').replace('☆', '♡')

# ---------- 12. 最终残留清理（前作 og/comment/h1 彩蛋）----------
s = s.replace('14 节中文图解课，把 fast.ai 深度学习实战课讲成零基础也能懂的入门指南。',
              '14 节中文图解课，把微软生成式 AI 入门课讲成零基础也能懂的指南。')
s = s.replace('Gemini 团队的一本 20 章的英文实战手册，拆', '微软官方的一本生成式 AI 实战手册，拆')

s = s.replace('==================== 正文：fast.ai 深度学习 ====================',
              '==================== 正文：微软生成式 AI ====================')
s = s.replace("h1.innerHTML='fast.ai 创始人教你<br><span class=\"grad\">零基础深度学习</span>';",
              "h1.innerHTML='微软教你玩转<br><span class=\"grad\">生成式 AI</span>';")

# ---------- 13. 共享骨架旧品牌清理 ----------
s = s.replace('--gemini', '--brandgrad')
s = s.replace('基于Google 微软官方', '基于微软官方')
s = s.replace('距离谷歌AI团队更近了', '距离生成式 AI 入门更近了')

s = s.replace('原文', '课程')

io.open(OUT, 'w', encoding='utf-8').write(s)
print('OUT:', OUT)
print('size:', len(s), 'bytes (was', orig, ')')
print('lessons:', len(LESSONS), 'quiz items:', len(quiz_items), 'gloss:', len(GLOSS))
print('boards:', {k: len(v['items']) for k, v in boards.items()})
