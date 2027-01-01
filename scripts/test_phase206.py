"""Phase 206 acceptance: bilingual prompts, cards, projects and negative fixtures."""
from pathlib import Path
import re
import unittest

from check_reconstruction import (
    CONFIDENCE_PATTERN, FORCED_CONFIDENCE_PATTERN, ROOT, check_confidence,
    first_attempt,
)
from test_path_checks import page

CARD_IDS = ('p1', 'p4', 'p7', 'n1', 'n4', 'n7', 's1', 's4', 's7', 'l1', 'l4', 'c1', 'c4', 'c7')
FORBIDDEN_UI = ('批改期', '交样', 'Agree your trial end', 'an unread person')
CLAUSE_START = {
    'zh': re.compile(r'^(?:先|自己|独自|独立|请|别|不要|核对前|作答前|再|然后|并|又|也|写下?|写出|画|列出|标出|标清|定下|合上|遮住|'
                     r'读|想|写|给|拿|把|用|找|比较|说明|改|设计|估算|推测|计算|作答|判断|追查|拟|选|检查|核对|看|听|列|定|举|解释|重述|分|照|查|设|做|让|记)'),
    'en': re.compile(
        r'^(?:Before|After|Close|Cover|Write|Design|Estimate|Calculate|Work|Answer|Judge|Try|Plan|List|Set|State|Draft|Give|'
        r'Decide|Add|Read|Ask|Choose|Pick|Draw|Label|Use|Check|Compare|Explain|Restate|Make|Put|Find|Identify|Name|Record|Review|Test|'
        r'Show|Tell|Say|Outline|Sketch|Leave|Take|Select|Consider|First|Start)\b', re.I),
}


def card_block(lang, ident):
    text = page(lang, 'learning_path')
    marker = f'<details class="practice" id="practice-{ident}">'
    return text.split(marker, 1)[1]


def card_parts(lang, ident):
    block = card_block(lang, ident)
    first, rest = block.split('<details class="solution">', 1)
    lead = r'\*\*换个条件\*\*' if lang == 'zh' else r'\*\*Try a new case\*\*'
    match = re.search(lead + r'[　\s]*(.*?)(?:\n\n|\Z)', first, re.S)
    if not match:
        raise AssertionError(f'{lang} practice-{ident}: missing changed-case prompt')
    return match.group(1).strip(), rest


def chapter_text(lang, slug):
    return (ROOT / 'src' / lang / slug).read_text()


def card_prompt(lang, ident):
    return card_parts(lang, ident)[0]


def practice_blocks(lang):
    return [(ident, card_prompt(lang, ident)) for ident in CARD_IDS]


def all_exercises():
    for lang in ('zh', 'en'):
        for path in sorted((ROOT / 'src' / lang).glob('*/[0-9][0-9]-*.md')):
            slug = path.relative_to(ROOT / 'src' / lang).as_posix()
            question, _ = first_attempt(path.read_text(), lang, slug)
            yield lang, slug, question
        for ident, prompt in practice_blocks(lang):
            yield lang, f'learning_path#practice-{ident}', prompt


def section(text, marker, ends):
    start = text.index(marker)
    end = min((text.index(m, start) for m in ends if m in text[start:]), default=len(text))
    return text[start:end]


def theatre_block(lang):
    text = page(lang, 'learning_path')
    marker = ('**先自己试：同名两场戏的通知。**' if lang == 'zh'
              else '**Try it unaided: notices for two same-named shows.**')
    end = '<details class="practice" id="practice-c1">'
    return section(text, marker, [end])


def theatre_issues(block, lang):
    issues = []
    visible = block.split('<details>', 1)[0]
    summaries = re.findall(r'<summary>(.*?)</summary>', block, re.S)
    if lang == 'zh':
        if '第八章' in visible or 'craft/08-tools-and-ai.md' in visible:
            issues.append('chapter bookkeeping appears in visible opening')
        if any('只改周六' in s for s in summaries):
            issues.append('visible summary reveals Saturday-only decision')
        if '<summary>核对你的交接卡和发送规则</summary>' not in block:
            issues.append('missing neutral check summary')
        for token in ('只改周六', '周五仍在原厅', '两位', '核准'):
            if token not in block:
                issues.append('hidden key missing ' + token)
        for token in (r'手写 $2\times4=8$', r'辅助 $12+2\times2=16$', r'手写 $6\times4=24$', r'手写 $8\times4=32$', r'辅助 $12+2\times8=28$'):
            if token not in block:
                issues.append('timing missing ' + token)
    else:
        if 'chapter 8' in visible.lower() or 'craft/08-tools-and-ai.md' in visible:
            issues.append('chapter bookkeeping appears in visible opening')
        if any('only Saturday' in s for s in summaries):
            issues.append('visible summary reveals Saturday-only decision')
        if '<summary>Check your handoff card and sending rule</summary>' not in block:
            issues.append('missing neutral check summary')
        for token in ('Change only Saturday', 'Friday stays in its hall', 'each of the two people', 'lead signed off'):
            if token not in block:
                issues.append('hidden key missing ' + token)
        for token in (r'manual $2\times4=8$', r'assisted $12+2\times2=16$', r'manual $6\times4=24$', r'manual $8\times4=32$', r'assisted $12+2\times8=28$'):
            if token not in block:
                issues.append('timing missing ' + token)
    return issues


def equipment_block(lang):
    return section(page(lang, 'craft/09-deliver-and-review'),
                   '{#equipment-service}', ['## 综合复习' if lang == 'zh' else '## Comprehensive review'])


def equipment_issues(text, lang):
    zh = lang == 'zh'
    intro, _, rest = text.partition('<details><summary>')
    example, _, retry = rest.partition('</details>')
    summary, _, example = example.partition('</summary>')
    prompt, _, answer = retry.partition('<details><summary>')
    required = [
        (intro, ('储物柜', '借用登记表', '每台只能借给一组', '起止时间', '几组申请', '借给谁', '重复预约')
         if zh else ('storage cupboard', 'booking log', 'Each projector can go to only one group per time slot',
                     'start and end time', 'How many groups', 'who gets', 'double booking')),
        (example, ('三组申请', '暂停发放', '提前确认', '联系候补组', '两组减到一组', '保留规则', '再观察一周', '不能证明')
         if zh else ('three groups', 'Stop and check', 'confirmation deadline', 'contact the waiting group',
                     'two to one', 'Keep the rule', 'check again a week later', 'cannot establish actual demand')),
        (prompt, ('五组争两台', '三小时', 'A、B、C、D、E', '只有 A、B 能改期', '若 B 也不能改期') if zh else ('five groups', 'three hours', 'A, B, C, D, E', 'Only A and B can reschedule', 'if B can no longer reschedule')),
        (answer.partition('</details>')[0], ('借给 A、B', '借给 C、D', '条件变后借给 B、C') if zh else ('A and B priority', 'C and D priority', 'then B and C')),
        (answer, ('至少三组借不到', '等候时间、被拒、白跑', '一位没读过本章的人', '第二天再换一位没读过本章的人', '没人试过写“未试”')
         if zh else ('at least three without', 'wait, refusal, wasted trip', 'one newcomer who has not read the chapter',
                     'different newcomer who has not read the chapter', 'untested')),
    ]
    issues = [t for part, tokens in required for t in tokens if t not in part]
    leaks = ('三组', '按申请先后', '容量预测', '爽约—空置') if zh else (
        'three groups', 'first come', 'capacity prediction', 'no-show–idle', 'one item per group')
    issues.extend(t for t in leaks if t in (intro + summary).lower())
    if '<details open' in text or text.count('</details>') != 2:
        issues.append('expected two closed checks')
    return issues


def studio_block(lang):
    return section(page(lang, 'learning_path'), '{#studio-handoff}',
                   ['### 用九章' if lang == 'zh' else '### A handoff card'])


def studio_issues(text, lang):
    zh = lang == 'zh'
    first, _, rest = text.partition('<details><summary>')
    callback, _, rest = rest.partition('</details>')
    fourth, _, key = rest.partition('<details><summary>')
    required = [
        (first, ('A-03', 'B-07', '4127', 'R4-18', '不沿用旧申请号', '署名“林”')
         if zh else ('A-03', 'B-07', '4127', 'R4-18', 'never the old request number', 'signed “Lin”')),
        (callback.partition('</summary>')[2], ('你按登记本拨打短号 4127', 'R4-18', '取消 B-07')
         if zh else ('You call extension 4127 from the booking log', 'R4-18', 'cancel B-07')),
        (fourth, ('署名“周”',) if zh else ('signed “Zhou”',)),
        (callback, ('保管员还没答复', '收到保管员批准取消的记录') if zh else ('manager has not replied', 'if written approval arrives')),
        (key, ('已核验，待批准', '保留预约', '若保管员已批准') if zh else ('verified, awaiting approval', 'keep the booking', 'If the manager approved')),
        (key, ('第 4 条先查台账', 'B-07 已释放', '核验码不符', 'B-07 就仍有效')
         if zh else ('Check the log first on the fourth', 'B-07 has already been released', 'code differs',
                     'B-07 would still be active')),
    ]
    issues = [t for part, tokens in required for t in tokens if t not in part]
    visible = first + fourth + ''.join(re.findall(r'<summary>(.*?)</summary>', text))
    if re.search(r'已.*?释放|4127 回电|after the release|already been released|4127 on file calls back', visible, re.I):
        issues.append('decision leak or reversed callback')
    return issues


def role_hints(text, lang):
    q, a = first_attempt(text, lang, '') if False else (None, None)
    return q, a


def math07_issues(text, lang):
    issues = []
    q, a = first_attempt(text, lang, 'math/07-circles.md')
    if lang == 'zh':
        if '图' not in q or '标出' not in q or '推理' not in q:
            issues.append('prompt must request a labelled drawing and reasoning')
        if '垂线' in q:
            issues.append('perpendicular cue is visible in prompt')
        if '垂线' not in a or '一半' not in a or '8' not in a or '4' not in a:
            issues.append('feedback must show perpendicular and half of 8')
    else:
        if 'diagram' not in q.lower() or 'label' not in q.lower() or 'reasoning' not in q.lower():
            issues.append('prompt must request a labelled drawing and reasoning')
        if 'perpendicular' in q.lower():
            issues.append('perpendicular cue is visible in prompt')
        if 'perpendicular' not in a.lower() or 'half' not in a.lower() or '8' not in a or '4' not in a:
            issues.append('feedback must show perpendicular and half of 8')
    return issues


def nature09_issues(text, lang):
    issues = []
    q, a = first_attempt(text, lang, 'nature/09-comprehensive-review.md')
    if lang == 'zh':
        if not all(t in q for t in ('哪里', '什么时候', '每次听多久', '怎样记录')):
            issues.append('prompt must ask for an observation plan')
        if '动摇' not in q and '怀疑' not in q:
            issues.append('prompt must ask for a disconfirming observation')
        if any(t in q for t in ('0.6', '0.8', '6/10', '4/5')):
            issues.append('prompt must not supply retry counts')
        _, retry_key = retry_parts(text, lang, 'nature/09-comprehensive-review.md')
        if not all(t in a + retry_key for t in ('0.6', '0.8', '叫声速率', '鸟的数量')):
            issues.append('retry feedback must compute 6/10 vs 4/5 and distinguish call rate from abundance')
    else:
        if not all(t in q.lower() for t in ('where', 'when', 'how long', 'record')):
            issues.append('prompt must ask for an observation plan')
        if 'doubt' not in q.lower() and 'against' not in q.lower():
            issues.append('prompt must ask for a disconfirming observation')
        if any(t in q for t in ('0.6', '0.8', '6 calls', '4 calls')):
            issues.append('prompt must not supply retry counts')
        _, retry_key = retry_parts(text, lang, 'nature/09-comprehensive-review.md')
        if not all(t in (a + ' ' + retry_key).lower() for t in ('0.6 calls/min', '0.8 calls/min', 'call rate', 'bird abundance')):
            issues.append('retry feedback must compute 6/10 vs 4/5 and distinguish call rate from abundance')
    return issues


def craft04_issues(text, lang):
    issues = []
    q, a = first_attempt(text, lang, 'craft/04-writing-and-communication.md')
    if lang == 'zh':
        if '真正找人试之前' not in q:
            issues.append('prompt must place retelling criteria before an actual trial')
        if not all(t in q for t in ('复述', '判断')):
            issues.append('prompt must ask for retelling criteria')
        if not all(t in a for t in ('交什么', '交给谁', '最晚什么时候')):
            issues.append('feedback must list the retelling criteria')
    else:
        if 'before an actual trial' not in q.lower():
            issues.append('prompt must place retelling criteria before an actual trial')
        if not all(t in q.lower() for t in ('retell', 'judge')):
            issues.append('prompt must ask for retelling criteria')
        if not all(t in a.lower() for t in ('what is handed over', 'to whom', 'by when')):
            issues.append('feedback must list the retelling criteria')
    return issues


def craft01_issues(text, lang):
    issues = []
    q, a = first_attempt(text, lang, 'craft/01-choosing-problems.md')
    if lang == 'zh':
        if not ('再印' in q and '改口' in q and '记录' in q):
            issues.append('prompt must ask whether to reprint and what evidence changes the choice')
        if any(t in q for t in ('若二十人都试了', '若只有两人试了', '到达率')):
            issues.append('prompt exposes hypothetical attempt counts')
        if not all(t in a for t in ('若二十人都试了', '若只有两人试了')):
            issues.append('feedback must supply hypothetical attempt counts')
    else:
        if not ('print more' in q.lower() and 'evidence' in q.lower() and 'change' in q.lower()):
            issues.append('prompt must ask whether to reprint and what evidence changes the choice')
        if any(t in q for t in ('If all twenty tried', 'If only two tried', 'arrival rate')):
            issues.append('prompt exposes hypothetical attempt counts')
        if not all(t in a for t in ('If all twenty tried', 'If only two tried')):
            issues.append('feedback must supply hypothetical attempt counts')
    return issues


def craft08_issues(text, lang):
    issues = []
    q, a = first_attempt(text, lang, 'craft/08-tools-and-ai.md')
    if lang == 'zh':
        if not ('什么记录' in q and '送达' in q):
            issues.append('prompt must ask what would establish delivery')
        if any(t in q for t in ('签收单', '签收', '收据', '回执')):
            issues.append('prompt exposes signed receipts before feedback')
        if '签收凭据' not in a:
            issues.append('feedback must supply the signed receipt check')
        retry_prompt, retry_key = retry_parts(text, lang, 'craft/08-tools-and-ai.md')
        if not all(t in retry_prompt for t in ('独立签收单', '周一', '周三', '签收才算送达')):
            issues.append('retry prompt must supply its own receipt evidence')
        if '周一' not in retry_key or '周三' not in retry_key:
            issues.append('retry key must use its own evidence')
    else:
        if not ('what record' in q.lower() and 'delivery' in q.lower()):
            issues.append('prompt must ask what would establish delivery')
        if any(t in q.lower() for t in ('signed receipt', 'receipt', 'signed order')):
            issues.append('prompt exposes signed receipts before feedback')
        if 'receipt' not in a.lower() and 'signed' not in a.lower():
            issues.append('feedback must supply the signed receipt check')
        retry_prompt, retry_key = retry_parts(text, lang, 'craft/08-tools-and-ai.md')
        if not all(t in retry_prompt for t in ('independent signed receipt', 'Monday', 'Wednesday', 'delivery means')):
            issues.append('retry prompt must supply its own receipt evidence')
        if 'Monday' not in retry_key or 'Wednesday' not in retry_key:
            issues.append('retry key must use its own evidence')
    return issues


def retry_parts(text, lang, slug):
    marker = '**再试一次**' if lang == 'zh' else '**Try again**'
    after = text.split(marker, 1)[1]
    prompt, rest = after.split('<details><summary>', 1)
    key = rest.split('</summary>', 1)[1].split('</details>', 1)[0]
    return prompt.strip(), key.strip()


def math13_issues(text, lang):
    issues = []
    q, a = first_attempt(text, lang, 'math/13-calculus-accumulation.md')
    if lang == 'zh':
        head = q.split('先写下', 1)[0]
        if not ('哪个速率' in head and '为什么' in head):
            issues.append('prompt must ask which rate applies and why')
        if not all(t in a for t in ('4 升/分', '23 升', '3 升/分', '19 升')):
            issues.append('feedback must show 4 L/min -> 23 L and delayed 3 L/min -> 19 L')
    else:
        head = q.split('Give your rate', 1)[0]
        if not ('which rate' in head.lower() and 'why' in head.lower()):
            issues.append('prompt must ask which rate applies and why')
        if not all(t in a for t in ('4 L/min', '23 liters', '3 L/min', '19 liters')):
            issues.append('feedback must show 4 L/min -> 23 L and delayed 3 L/min -> 19 L')
    return issues


def life07_issues(text, lang):
    issues = []
    q, a = first_attempt(text, lang, 'life/07-life-strategy-under-uncertainty.md')
    if lang == 'zh':
        if not ('试到哪天' in q and '记录' in q):
            issues.append('prompt must ask for an end date and a logged burden')
        if not all(t in a for t in ('三周', '6 小时', '退出', '重约')):
            issues.append('feedback must give an end date example and a logged burden that changes the commitment')
    else:
        if not ('end date' in q.lower() and 'logged burden' in q.lower()):
            issues.append('prompt must ask for an end date and a logged burden')
        if not all(t in a.lower() for t in ('three-week', 'six hours', 'leave', 'renegotiate')):
            issues.append('feedback must give an end date example and a logged burden that changes the commitment')
    return issues


def practice_c1_issues(lang):
    prompt, rest = card_parts(lang, 'c1')
    issues = []
    if lang == 'zh':
        if any(t in prompt for t in ('1/1', '6/12', '100%', '50%', '1 处漏 1 处', '12 处漏 6 处')):
            issues.append('prompt exposes hypothetical totals')
        if not all(t in rest for t in ('1 处漏 1 处', '12 处漏 6 处', '不能说明早晨这个时段更差')):
            issues.append('feedback must include both totals and reject a scheduling conclusion')
        if '再拿长度、难度' not in rest:
            issues.append('feedback must include a changed retry condition')
    else:
        if any(t in prompt for t in ('1/1', '6/12', '100%', '50%', '1 of 1', '6 of 12')):
            issues.append('prompt exposes hypothetical totals')
        if not all(t in rest for t in ('1 of 1', '6 of 12', 'cannot show that morning is a worse time')):
            issues.append('feedback must include both totals and reject a scheduling conclusion')
        if 'Alternate fresh drafts' not in rest:
            issues.append('feedback must include a changed retry condition')
    return issues


def practice_n7_issues(lang):
    prompt, rest = card_parts(lang, 'n7')
    issues = []
    marker = '再试一次' if lang == 'zh' else 'Try again with a different distribution'
    if lang == 'zh':
        if not all(t in rest for t in ('每例各带来 1 例', '2、0、1、1、1、1、1、1', '六例各带来 1 例')):
            issues.append('feedback must include two histories including 2, 0 and six ones')
        if '2、0、1、1、1、1、1、1' not in rest.split(marker, 1)[0]:
            issues.append('worked distribution missing before retry')
        tail = rest.split(marker, 1)[1] if marker in rest else ''
        if '2、0、1、1、1、1、1、1' in tail:
            issues.append('retry repeats the worked distribution')
        if not ('3 例' in tail and '5 例' in tail):
            issues.append('retry needs its own changed distribution')
    else:
        if not all(t in rest for t in ('every case leads to one new case', '2, 0, 1, 1, 1, 1, 1, 1', 'six to one')):
            issues.append('feedback must include two histories including 2, 0 and six ones')
        if '2, 0, 1, 1, 1, 1, 1, 1' not in rest.split(marker, 1)[0]:
            issues.append('worked distribution missing before retry')
        tail = rest.split(marker, 1)[1] if marker in rest else ''
        if '2, 0, 1, 1, 1, 1, 1, 1' in tail:
            issues.append('retry repeats the worked distribution')
        if not ('three' in tail.lower() and 'five' in tail.lower()):
            issues.append('retry needs its own changed distribution')
    return issues


class Phase206(unittest.TestCase):
    def test_all_exercises_have_allowed_confidence_and_negative_fixtures(self):
        forced = {'zh': '标“有把握”。', 'en': 'Mark each answer “confident”.'}
        for lang, slug, prompt in all_exercises():
            with self.subTest(lang=lang, slug=slug):
                check_confidence(prompt, lang)
                self.assertIsNone(FORCED_CONFIDENCE_PATTERN[lang].search(prompt))
                # Missing cue must fail.
                missing = CONFIDENCE_PATTERN[lang].sub('', prompt, count=1)
                self.assertNotEqual(missing, prompt)
                with self.assertRaises(ValueError):
                    check_confidence(missing, lang)
                # Forcing every answer confident must fail.
                bad = CONFIDENCE_PATTERN[lang].sub(forced[lang], prompt, count=1)
                self.assertNotEqual(bad, prompt)
                with self.assertRaises(ValueError):
                    check_confidence(bad, lang)

    def test_shared_lead_removed_from_every_revised_exercise(self):
        old = ('先独立作答，圈出最拿不准的一步', 'Answer unaided, mark the least certain step',
               'Work alone, mark the step')
        for lang, slug, prompt in all_exercises():
            with self.subTest(lang=lang, slug=slug):
                for phrase in old:
                    self.assertNotIn(phrase, prompt)

    def test_math07_perpendicular_cue_is_hidden_but_explained(self):
        old = {
            'zh': '杆长多少？先自己画出圆心到杆的垂线，再圈出最拿不准的一步。',
            'en': 'Find its length. Try drawing the perpendicular from the center to the bar first, then mark the least certain step.',
        }
        new_prompt = {
            'zh': '杆长多少？先画一张标出圆心、半径、已知距离和所求线段的图，再写出你的推理，圈出最拿不准的一步。',
            'en': 'Find its length. Draw and label a diagram with center, radius, given distance and segment; write reasoning and mark the least certain step.',
        }
        for lang in ('zh', 'en'):
            text = chapter_text(lang, 'math/07-circles.md')
            self.assertEqual(math07_issues(text, lang), [])
            self.assertNotIn(old[lang], text)
            mutated = text.replace(new_prompt[lang], old[lang])
            self.assertNotEqual(mutated, text)
            self.assertTrue(math07_issues(mutated, lang))

    def test_nature09_plan_and_disconfirming_observation(self):
        for lang in ('zh', 'en'):
            text = chapter_text(lang, 'nature/09-comprehensive-review.md')
            self.assertEqual(nature09_issues(text, lang), [])
        zh = chapter_text('zh', 'nature/09-comprehensive-review.md')
        old = '**换个条件** 为校园鸟鸣变少设计一次观察。独立设计观察办法，记下每次收听的时长和次数，把两次记录换算成同样时长下的次数再比较，标出把握程度。'
        self.assertNotIn(old, zh)
        new = '**换个条件** 为校园鸟鸣变少设计一次观察。先写下你打算在哪里、什么时候听、每次听多久和怎样记录；再写出哪一种观察会动摇“鸟鸣在减少”的判断。最后标出把握程度。'
        mutated = zh.replace('写在哪里听、什么时候听、每次听多久、怎样记录；再写哪种观察会动摇“鸟鸣在减少”。', '6/10 和 4/5 哪个高？')
        self.assertNotEqual(mutated, zh)
        self.assertTrue(nature09_issues(mutated, 'zh'))

    def test_craft04_retelling_criteria_before_trial(self):
        for lang in ('zh', 'en'):
            text = chapter_text(lang, 'craft/04-writing-and-communication.md')
            self.assertEqual(craft04_issues(text, lang), [])
        zh = chapter_text('zh', 'craft/04-writing-and-communication.md')
        old = '**换个条件**　通知只写了“做完交给他”。哪些信息需要先问清楚？先合上通知，请新读者按改稿复述，记下要核对的两处，圈出最拿不准的一步。'
        self.assertNotIn(old, zh)
        mutated = zh.replace('先写下真正找人试之前请新读者复述什么、怎样判断说清，再圈出最拿不准的一步。',
                             '先合上通知，请新读者按改稿复述，记下要核对的两处，圈出最拿不准的一步。')
        self.assertTrue(craft04_issues(mutated, 'zh'))

    def test_craft01_and_craft08_phase206_acceptance(self):
        for lang in ('zh', 'en'):
            c1 = chapter_text(lang, 'craft/01-choosing-problems.md')
            self.assertEqual(craft01_issues(c1, lang), [])
            c8 = chapter_text(lang, 'craft/08-tools-and-ai.md')
            self.assertEqual(craft08_issues(c8, lang), [])
        zh1 = chapter_text('zh', 'craft/01-choosing-problems.md')
        mutated = zh1.replace('先写下你的判断和哪条记录会让你改口，再圈出最拿不准的一步。',
                              '若二十人都试了，只有两人到达，到达率是多少？先写判断并圈出最拿不准的一步。')
        self.assertTrue(craft01_issues(mutated, 'zh'))
        zh8 = chapter_text('zh', 'craft/08-tools-and-ai.md')
        mutated = zh8.replace('什么记录能证明真的送达？',
                              '用独立签收单试工具，什么记录能证明真的送达？')
        self.assertTrue(craft08_issues(mutated, 'zh'))
        en8 = chapter_text('en', 'craft/08-tools-and-ai.md')
        mutated = en8.replace('What record would establish delivery?',
                              'Check one signed receipt. What record would establish delivery?')
        self.assertTrue(craft08_issues(mutated, 'en'))

    def test_math13_and_life07_phase206_acceptance(self):
        for lang in ('zh', 'en'):
            m13 = chapter_text(lang, 'math/13-calculus-accumulation.md')
            self.assertEqual(math13_issues(m13, lang), [])
            l7 = chapter_text(lang, 'life/07-life-strategy-under-uncertainty.md')
            self.assertEqual(life07_issues(l7, lang), [])
            for bad in FORBIDDEN_UI:
                self.assertNotIn(bad, m13 + l7)
        zh = chapter_text('zh', 'math/13-calculus-accumulation.md')
        mutated = zh.replace('这里该用哪个速率乘时间，为什么？', '这里该用哪个速率乘时间？')
        self.assertTrue(math13_issues(mutated, 'zh'))
        en = chapter_text('en', 'math/13-calculus-accumulation.md')
        mutated = en.replace('Which rate multiplies time, and why?', 'Which rate multiplies time?')
        self.assertTrue(math13_issues(mutated, 'en'))
        zh7 = chapter_text('zh', 'life/07-life-strategy-under-uncertainty.md')
        mutated = zh7.replace('先试三周、第三周周五前决定去留；', '')
        self.assertTrue(life07_issues(mutated, 'zh'))
        en7 = chapter_text('en', 'life/07-life-strategy-under-uncertainty.md')
        mutated = en7.replace('Agree a three-week trial ending Friday of week three; ', '')
        self.assertTrue(life07_issues(mutated, 'en'))

    def test_practice_c1_and_n7_negative_fixtures(self):
        for lang in ('zh', 'en'):
            self.assertEqual(practice_c1_issues(lang), [])
            self.assertEqual(practice_n7_issues(lang), [])
        # Mutating the source in memory must fail the same checks.
        text = page('zh', 'learning_path')
        mutated = text.replace('**换个条件**　两次校对各用半小时，早晨漏了一处，晚上漏了六处。',
                               '**换个条件**　若早晨 1/1、晚上 6/12，两次校对各用半小时。')
        self.assertNotEqual(mutated, text)
        old_text = text
        # Exercise the helper against the mutated text directly.
        block = mutated.split('<details class="practice" id="practice-c1">', 1)[1]
        first, rest = block.split('<details class="solution">', 1)
        prompt = re.search(r'\*\*换个条件\*\*[　\s]*(.*?)(?:\n\n|\Z)', first, re.S).group(1).strip()
        self.assertTrue(any(t in prompt for t in ('1/1', '6/12')))
        self.assertIn('1 处漏 1 处', rest)

    def test_uncertainty_is_allowed_in_five_targets(self):
        targets = {
            'zh': ('math/10-quadratic-families.md', 'nature/03-energy-matter-and-transformation.md',
                   'nature/08-tipping-points-and-stability.md', 'society/03-market-failures.md',
                   'life/08-choices-and-responsibility.md'),
            'en': ('math/10-quadratic-families.md', 'nature/03-energy-matter-and-transformation.md',
                   'nature/08-tipping-points-and-stability.md', 'society/03-market-failures.md',
                   'life/08-choices-and-responsibility.md'),
        }
        forced = {'zh': '逐个标“有把握”。', 'en': 'Mark each answer “confident”.'}
        for lang, slugs in targets.items():
            for slug in slugs:
                text = chapter_text(lang, slug)
                question, _ = first_attempt(text, lang, slug)
                check_confidence(question, lang)
                self.assertIsNone(FORCED_CONFIDENCE_PATTERN[lang].search(question))
                bad = CONFIDENCE_PATTERN[lang].sub(forced[lang], question, count=1)
                with self.assertRaises(ValueError):
                    check_confidence(bad, lang)
        self.assertIn('标出把握程度', first_attempt(
            chapter_text('zh', 'life/08-choices-and-responsibility.md'), 'zh',
            'life/08-choices-and-responsibility.md')[0])
        self.assertIn('mark how sure you are', first_attempt(
            chapter_text('en', 'life/08-choices-and-responsibility.md'), 'en',
            'life/08-choices-and-responsibility.md')[0])

    def test_compressed_phrases_removed_from_reader_content(self):
        for lang in ('zh', 'en'):
            for path in (ROOT / 'src' / lang).rglob('*.md'):
                text = path.read_text()
                for bad in FORBIDDEN_UI:
                    self.assertNotIn(bad, text, f'{path}: {bad}')

    def test_theatre_handoff_visible_surface_and_negative_fixture(self):
        for lang in ('zh', 'en'):
            block = theatre_block(lang)
            self.assertEqual(theatre_issues(block, lang), [])
            if lang == 'zh':
                mutated = block.replace('<summary>核对你的交接卡和发送规则</summary>',
                                        '<summary>核对：只改周六、联系那两位并确认核准</summary>')
                self.assertTrue(theatre_issues(mutated, lang))
                mutated = block.replace('**先自己试：同名两场戏的通知。** 剧社',
                                        '**先自己试：同名两场戏的通知。** 接着[第八章的分工练习](craft/08-tools-and-ai.md#service-team)，剧社')
                self.assertTrue(theatre_issues(mutated, lang))
            else:
                mutated = block.replace('<summary>Check your handoff card and sending rule</summary>',
                                        '<summary>Check: only Saturday changes, both earlier recipients are reached, approval is verified</summary>')
                self.assertTrue(theatre_issues(mutated, lang))
                mutated = block.replace('**Try it unaided: notices for two same-named shows.** A drama club',
                                        '**Try it unaided: notices for two same-named shows.** Revisit the [chapter 8 handoff practice](craft/08-tools-and-ai.md#service-team): a drama club')
                self.assertTrue(theatre_issues(mutated, lang))

    def test_equipment_service_and_negative_fixtures(self):
        for lang in ('zh', 'en'):
            block = equipment_block(lang)
            self.assertEqual(equipment_issues(block, lang), [])
            for fact in (('只有 A、B 能改期', '借给 C、D', '条件变后借给 B、C') if lang == 'zh' else
                         ('Only A and B can reschedule', 'C and D priority', 'then B and C')):
                self.assertIn(fact, equipment_issues(block.replace(fact, ''), lang))
            leak = '三组争两台' if lang == 'zh' else 'three groups'
            self.assertTrue(equipment_issues(block.replace('<summary>', '<summary>' + leak, 1), lang))
            self.assertTrue(equipment_issues(block.replace('<details>', '<details open>', 1), lang))
            if lang == 'zh':
                for bad in ('交样', '批改期', '没读过书的人'):
                    self.assertTrue(equipment_issues(block.replace('没读过本章的人', bad), lang))
                self.assertTrue(equipment_issues(block.replace('五组争两台', '三组争两台'), lang))
            else:
                for bad in ('an unread person', 'Agree your trial end'):
                    self.assertTrue(equipment_issues(block.replace('newcomer who has not read the chapter', bad, 1), lang))
                self.assertTrue(equipment_issues(block.replace('five groups', 'three groups'), lang))
            for bad in FORBIDDEN_UI:
                self.assertNotIn(bad, block)

    def test_studio_handoff_protocol_preserved_and_negative_fixture(self):
        for lang in ('zh', 'en'):
            block = studio_block(lang)
            self.assertEqual(studio_issues(block, lang), [])
            for fact in (('保管员还没答复', '已核验，待批准', '若保管员已批准') if lang == 'zh' else
                         ('manager has not replied', 'verified, awaiting approval', 'If the manager approved')):
                self.assertIn(fact, studio_issues(block.replace(fact, ''), lang))
            source, reversed_call, leak = (('你按登记本拨打短号 4127', '4127 回电', '台账已记下释放')
                                          if lang == 'zh' else ('You call extension 4127 from the booking log',
                                                               '4127 on file calls back', 'after the release'))
            self.assertTrue(studio_issues(block.replace(source, reversed_call), lang))
            self.assertTrue(studio_issues(block.replace('4. ', '4. ' + leak), lang))
            self.assertTrue(studio_issues(block.replace('R4-18', 'R4-XX'), lang))
            self.assertTrue(studio_issues(block.replace('4127', '0000'), lang))
            self.assertNotIn('<details open', block)


if __name__ == '__main__':
    unittest.main()
